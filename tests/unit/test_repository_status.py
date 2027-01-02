"""README 状況表の集計、表示、失敗時の動作をネットワークなしで検査する。"""
from __future__ import annotations

import contextlib
import io
import re
import subprocess
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path
from unittest.mock import patch

from _helpers import ROOT
import update_repository_status as status
from lib import exitcodes
from lib.manifest import Repo, load_manifest

REPO = Repo("demo", "https://github.com/owner/demo.git", "fork/release", "commit")
SHA = "a" * 40
BASE = "b" * 40
SAMPLE = status.Status(SHA, "2026-12-30", "v1.2.3", 7, 2, "+3", ("success", 4), ("pending", 5))
TEMPLATE = f"before\n{status.START}\n{status.END}\nafter\n"
NO_WORKFLOWS = {"total_count": 0, "workflows": []}


def run(run_id, conclusion, path="build.yml"):
    return dict(id=run_id, conclusion=conclusion, status="queued" if not conclusion else "completed",
                path=f".github/workflows/{path}")


class StatusTest(unittest.TestCase):
    def setUp(self):
        self.info = {
            "isPrivate": False, "hasIssuesEnabled": True, "latestRelease": {"tagName": "v1.2.3"},
            "issues": {"totalCount": 7}, "bugs": {"totalCount": 2},
            "ref": {"target": {"oid": SHA, "committedDate": "2026-12-30T00:21:00Z"}},
        }
        self.metadata = {"data": {"repository": self.info}}
        self.workflows = {"total_count": 2, "workflow_runs": [run(4, "success"), run(5, None, "ai-policy.yml")]}

    def test_open_issues_and_bug_subset_on_manifest_branch(self):
        with patch.object(status, "api", side_effect=[
            self.metadata, self.workflows, NO_WORKFLOWS, {"ahead_by": 3, "behind_by": 0},
        ]) as api:
            self.assertEqual(status.collect(REPO, BASE), SAMPLE)
        graphql, runs, _, compare = [c.args for c in api.call_args_list]
        self.assertIn("ref=refs/heads/fork/release", graphql)
        self.assertIn("issues(states:OPEN) { totalCount }", graphql[2])
        self.assertIn('bugs:issues(states:OPEN, labels:["bug"])', graphql[2])
        self.assertIn("branch=fork%2Frelease", runs[0])
        self.assertIn(f"head_sha={SHA}", runs[0])
        self.assertIn("event=push", runs[0])
        self.assertIn(f"compare/{BASE}...{SHA}", compare[0])

    def test_disabled_issues_do_not_count_as_zero_and_no_workflows(self):
        self.info.update(hasIssuesEnabled=False, latestRelease=None)
        with patch.object(status, "api", side_effect=[self.metadata, {"total_count": 0, "workflow_runs": []},
                                                       NO_WORKFLOWS]):
            value = status.collect(REPO, None)
        self.assertIsNone(value.issues)
        self.assertIsNone(value.bugs)
        self.assertIn("| 無効 | 無効 |", status.row(REPO, value, True, ""))
        self.assertNotIn("/issues?", status.row(REPO, value, False, ""))
        self.assertIn("Unpinned", status.row(REPO, value, False, ""))
        self.assertIn("[0](", status.row(REPO, replace(SAMPLE, issues=0, bugs=0), False, ""))

    def test_bad_data_and_private_repositories_fail_closed(self):
        for change in ({"isPrivate": True}, {"bugs": {"totalCount": 8}}, {"ref": None}):
            with self.subTest(change=change), patch.object(status, "api", return_value={
                "data": {"repository": self.info | change}
            }):
                with self.assertRaises((TypeError, ValueError)):
                    status.collect(REPO, BASE)
        with self.assertRaises(ValueError):
            status.project(replace(REPO, url="https://example.com/owner/demo.git"))

    def test_ci_outcome_uses_latest_run_per_workflow_and_separates_policy(self):
        runs = [run(6, "success"), run(2, "failure"), run(8, "in_progress", "docs.yml"),
                run(7, "failure", "ai-policy.yml")]
        self.assertEqual(status.workflow_status("owner/demo", runs, False), ("in_progress", 8))
        with patch.object(status, "api", return_value={"total_count": 2, "jobs": [
            {"conclusion": "failure"}, {"conclusion": "cancelled"},
        ]}):
            self.assertEqual(status.workflow_status("owner/demo", runs, True), ("failure", 7))
        with patch.object(status, "api", return_value={"total_count": 2, "jobs": [
            {"conclusion": "success"}, {"conclusion": "cancelled"},
        ]}):
            self.assertEqual(status.workflow_status("owner/demo", runs, True), ("cancelled", 7))

    def test_baseline_equal_and_diverged(self):
        with patch.object(status, "api", return_value={"ahead_by": 3, "behind_by": 2}) as api:
            self.assertEqual(status.distance("owner/demo", SHA, SHA), "0")
            api.assert_not_called()
            self.assertEqual(status.distance("owner/demo", BASE, SHA), "+3 / −2")

    def test_unchanged_output_and_escaped_tag(self):
        bad = replace(SAMPLE, release="v1](https://example.org) |\n<!-- repository-status:end -->")
        data = {REPO.name: bad}
        for ja in (True, False):
            text = status.render(TEMPLATE, [REPO], data, ja, "now")
            self.assertIn("[7](https://github.com/owner/demo/issues?q=is%3Aissue+is%3Aopen)", text)
            self.assertIn("[2](https://github.com/owner/demo/issues?q=is%3Aissue+is%3Aopen+label%3Abug)", text)
            self.assertNotIn("https://example.org", text)
            self.assertTrue(text.startswith("before\n"))
            self.assertTrue(text.endswith("\nafter\n"))
            self.assertEqual(status.render(text, [REPO], data, ja, "later"), text)

    def test_failure_retains_row_but_excludes_stale_counts(self):
        old = status.render(TEMPLATE, [REPO], {"demo": SAMPLE}, True, "now")
        other = replace(REPO, name="new", url="https://github.com/owner/new.git")
        repos = [REPO, other]
        data = {"demo": None, "new": replace(SAMPLE, issues=12, bugs=4)}
        text = status.render(old, repos, data, True, "later")
        self.assertIn("| ⚠️ [demo]", text)
        self.assertIn("[7](https://github.com/owner/demo/issues?", text)
        self.assertIn("**12 件**（うち Bug **4 件**）", text)
        self.assertEqual(text, status.render(text, repos, data, True, "next"))
        self.assertEqual(status.row(REPO, None, True, "").count("|"), 10)

    def test_policy_summary_lists_only_non_passing(self):
        def repo(name):
            return replace(REPO, name=name, url=f"https://github.com/owner/{name}.git")

        good = replace(SAMPLE, policy=("success", 9))
        text = status.render(TEMPLATE, [REPO, repo("ok")], {"demo": good, "ok": good}, True, "now")
        self.assertIn("\nAI 方針の検査：2 リポジトリすべて 🟢 合格\n", text)
        self.assertNotIn("/actions/runs/9", text)
        self.assertNotIn("AI 方針 |", text)
        repos = [REPO, repo("bad"), repo("none"), repo("ok"), repo("gone")]
        data = {"demo": SAMPLE, "bad": replace(SAMPLE, policy=("failure", 6)),
                "none": replace(SAMPLE, policy=None), "ok": good, "gone": None}
        expected = {
            True: "AI 方針の検査：4 リポジトリ中 1 件が 🟢 合格。合格以外："
                  "[demo](https://github.com/owner/demo/actions/runs/5) 🟡 待機中、"
                  "[bad](https://github.com/owner/bad/actions/runs/6) 🔴 失敗、"
                  "[none](https://github.com/owner/none/actions) — 検査なし",
            False: "AI policy check: 1 of 4 repositories 🟢 Passed. Others: "
                   "[demo](https://github.com/owner/demo/actions/runs/5) 🟡 Pending, "
                   "[bad](https://github.com/owner/bad/actions/runs/6) 🔴 Failed, "
                   "[none](https://github.com/owner/none/actions) — No check",
        }
        for ja, line in expected.items():
            text = status.render(TEMPLATE, repos, data, ja, "now")
            self.assertIn(f"\n{line}\n", text)
            self.assertNotIn("| AI policy |", text)
            rows = [row for row in text.splitlines() if row.startswith(("| [", "| ⚠️ ["))]
            self.assertEqual([row.count("|") for row in rows], [10] * len(repos))
        self.assertIsNone(status.policy_summary([REPO], {"demo": None}, True))

    def test_stale_row_with_old_column_count_is_replaced(self):
        link = "[demo](https://github.com/owner/demo)"
        old = f"| {link} | 1 | 0 | sha | day | — | ci | +1 |"
        self.assertEqual(status.row(REPO, None, True, old), f"| ⚠️ {link} |" + " ? |" * 8)
        current = f"| {link} | 1 | 0 | sha | day | — | ci | nightly | +1 |"
        self.assertEqual(status.row(REPO, None, True, current), f"| ⚠️ {link} | 1 | 0 | sha | day | — | ci | nightly | +1 |")

    def test_no_partial_write_on_bad_markers_or_total_outage(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "manifest.toml").write_text(
                '[meta]\nschema_version=2\n[repos.demo]\nurl="https://github.com/owner/demo.git"\n'
                'branch="main"\npin="commit"\n', encoding="utf-8")
            first, second = root / "README.md", root / "README.ja.md"
            first.write_text(TEMPLATE, encoding="utf-8")
            for broken in ("", TEMPLATE + status.START, status.END + status.START):
                second.write_text(broken, encoding="utf-8")
                with patch.object(status, "collect", return_value=SAMPLE), self.assertRaises(ValueError):
                    status.update(root)
                self.assertEqual(first.read_text(encoding="utf-8"), TEMPLATE)
            with (patch.object(status, "collect", side_effect=subprocess.TimeoutExpired("gh", 40)),
                  contextlib.redirect_stderr(io.StringIO())):
                self.assertEqual(status.update(root), exitcodes.NODE_ERROR)
            self.assertEqual(first.read_text(encoding="utf-8"), TEMPLATE)

    def test_checked_in_tables_match_manifest_and_each_other(self):
        names = list(load_manifest(ROOT / "manifest.toml").repos)
        snapshots = []
        for filename in ("README.md", "README.ja.md"):
            raw = (ROOT / filename).read_text(encoding="utf-8")
            self.assertEqual(raw.count(status.START), 1)
            self.assertEqual(raw.count(status.END), 1)
            table = raw.split(status.START)[1].split(status.END)[0]
            rows = [line for line in table.splitlines() if line.startswith(("| [", "| ⚠️ ["))]
            self.assertEqual([line.split("[")[1].split("]")[0] for line in rows], names)
            self.assertTrue(all(line.count("|") == 10 for line in rows))
            snapshots.append([re.findall(r"\[(\d+)\]\(([^)]+/issues\?[^)]+)\)", r) for r in rows])
        self.assertEqual(*snapshots)
        for counts in snapshots[0]:
            if counts:
                self.assertEqual(len(counts), 2)
                self.assertIn("+label%3Abug", counts[1][1])
                self.assertLessEqual(int(counts[1][0]), int(counts[0][0]))

    def test_checked_in_readmes_have_policy_summary(self):
        for filename, prefix in (("README.md", "AI policy check: "), ("README.ja.md", "AI 方針の検査：")):
            raw = (ROOT / filename).read_text(encoding="utf-8")
            table = raw.split(status.START)[1].split(status.END)[0]
            self.assertEqual(sum(line.startswith(prefix) for line in table.splitlines()), 1, filename)

    def test_nightly_uses_latest_scheduled_run_of_nightly_workflow(self):
        workflows = {"total_count": 2, "workflows": [
            {"id": 11, "path": ".github/workflows/ci.yml"}, {"id": 42, "path": ".github/workflows/nightly.yml"},
        ]}
        latest = dict(run(77, "success", "nightly.yml"), created_at="2027-01-01T18:17:05Z")
        with patch.object(status, "api", side_effect=[workflows, {"total_count": 9, "workflow_runs": [latest]}]) as api:
            self.assertEqual(status.nightly_status("owner/demo", "fork/release"), ("success", 77, "2027-01-01"))
        endpoint = api.call_args_list[1].args[0]
        self.assertTrue(endpoint.startswith("repos/owner/demo/actions/workflows/42/runs?"))
        for part in ("branch=fork%2Frelease", "event=schedule", "per_page=1"):
            self.assertIn(part, endpoint)
        cell = "[🟢 合格](https://github.com/owner/demo/actions/runs/77) 01-01"
        row = status.row(REPO, replace(SAMPLE, nightly=("success", 77, "2027-01-01")), True, "")
        self.assertIn(f"| [🟢 合格](https://github.com/owner/demo/actions/runs/4) | {cell} | +3 |", row)
        queued = dict(latest, conclusion=None, status="queued")
        with patch.object(status, "api", side_effect=[workflows, {"total_count": 1, "workflow_runs": [queued]}]):
            self.assertEqual(status.nightly_status("owner/demo", "main")[0], "pending")
        self.assertIn("| [🟡 待機中](https://github.com/owner/demo/actions/runs/77) 01-01 |", status.row(
            REPO, replace(SAMPLE, nightly=("pending", 77, "2027-01-01")), True, ""))
        with patch.object(status, "api", return_value={"total_count": 1, "workflows": workflows["workflows"][:1]}) as api:
            self.assertIsNone(status.nightly_status("owner/demo", "main"))
        api.assert_called_once()
        self.assertIn("| [🟢 Passed](https://github.com/owner/demo/actions/runs/4) | — | +3 |",
                      status.row(REPO, SAMPLE, False, ""))
        with patch.object(status, "api", return_value={"total_count": 101, "workflows": workflows["workflows"]}):
            with self.assertRaises(ValueError):
                status.nightly_status("owner/demo", "main")

    def test_checked_in_readmes_have_nightly_column(self):
        for filename in ("README.md", "README.ja.md"):
            raw = (ROOT / filename).read_text(encoding="utf-8")
            table = raw.split(status.START)[1].split(status.END)[0]
            self.assertIn("| CI | Nightly |", table, filename)
