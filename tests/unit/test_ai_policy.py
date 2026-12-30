"""共通方針の文書と新規コミットのトレーラーを検査する。"""
from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path

from _helpers import ROOT, run_git
from check_ai_policy import (
    COMMON, VERSION, commit_problems, document_problems, trailer_problems,
)
from lib.manifest import load_manifest


class PolicyFilesTest(unittest.TestCase):
    def test_shared_policy_and_instructions(self):
        self.assertEqual(document_problems(ROOT, shared=True), [])
        names = set(load_manifest(ROOT / "manifest.toml").repos)
        for path in ("docs/ai-policy.md", "docs/ai-policy.en.md"):
            text = (ROOT / path).read_text(encoding="utf-8")
            rows = re.findall(r"^\| `([\w-]+)` \|", text, re.M)
            self.assertCountEqual(rows, names, path)

    def test_local_policy_has_both_versions_and_points_to_the_correct_language(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for suffix, version in (("", f"Version {VERSION}"), (".ja", f"第 {VERSION} 版")):
                name = f"AI_POLICY{suffix}.md"
                peer = "AI_POLICY.md" if suffix else "AI_POLICY.ja.md"
                (root / name).write_text(
                    f"**{version} · date**\n[peer]({peer}) [shared]({COMMON}{name})\n"
                    "Assisted-by: Codex:GPT-6\nCo-Authored-By\n", encoding="utf-8",
                )
                (root / f"README{suffix}.md").write_text(f"[AI]({name})", encoding="utf-8")
            self.assertIn("AGENTS.md", document_problems(root, shared=False)[0])
            (root / "AGENTS.md").write_text("[AI](AI_POLICY.md)\n", encoding="utf-8")
            self.assertEqual(document_problems(root, shared=False), [])
            ja = root / "AI_POLICY.ja.md"
            ja.write_text(ja.read_text(encoding="utf-8").replace(VERSION, "0.0")
                          .replace(COMMON + ja.name, COMMON + "AI_POLICY.md"), encoding="utf-8")
            self.assertEqual(len(document_problems(root, shared=False)), 2)
            ja.unlink()
            self.assertIn(ja.name, document_problems(root, shared=False)[0])


class TrailerTest(unittest.TestCase):
    def test_human_and_mixed_work(self):
        for trailers in (
            "",
            "Co-authored-by: Claude Martin <c@example.invalid>",
            "Reviewed-by: A Person <dev@users.noreply.github.com>",
            "Assisted-by: Codex:GPT-6\nAssisted-by: Claude Code:Claude Opus 5.6",
            "Assisted-by: OpenCode:provider/model:variant",
            "Assisted-by: Codex:unknown",
        ):
            with self.subTest(trailers=trailers):
                self.assertEqual(trailer_problems(trailers), [])

    def test_malformed_or_duplicate_declarations(self):
        for bad in (
            "Assisted-by: Codex", "Assisted-by: :model", "Assisted-by: Codex:",
            "Assisted-by: Codex::", "Assisted-by: Codex::model", "Assisted-by: -:---",
            "Assisted-by: Codex:default", "Assisted-by: <tool>:<model>",
            "assisted-by: Codex:GPT-6", "Assisted-by: Codex:GPT-6\nAssisted-by: Codex:GPT-6",
        ):
            with self.subTest(bad=bad):
                self.assertTrue(trailer_problems(bad))

    def test_ai_is_not_a_person(self):
        for bad in (
            "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>",
            "co-authored-by: Codex <bot@example.invalid>",
            "Reviewed-by: Claude Code <bot@example.invalid>",
            "Approved-by: ChatGPT", "Signed-off-by: GitHub Copilot",
        ):
            with self.subTest(bad=bad):
                self.assertTrue(trailer_problems(bad))

    def test_checks_every_new_commit_and_leaves_old_history_untouched(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            run_git(["init", "-q", "-b", "main"], root)

            def commit(message: str) -> str:
                run_git(["commit", "-qm", message, "--allow-empty"], root)
                return run_git(["rev-parse", "HEAD"], root)

            base = commit("old\n\nAssisted-by: legacy")
            human = commit("Discuss Assisted-by: in documentation")
            bad = commit("change\n\nCo-authored-by: Claude <noreply@anthropic.com>")
            head = commit("update\n\nAssisted-by: Codex:GPT-6")
            self.assertEqual(commit_problems(root, base, human), [])
            self.assertEqual(commit_problems(root, human, human), [])
            self.assertEqual(commit_problems(root, "0" * 40, head), [])
            self.assertEqual(commit_problems(root, bad, head), [])
            problems = commit_problems(root, base, head)
            self.assertEqual(len(problems), 1)
            self.assertIn(bad[:12], problems[0])
            with self.assertRaises(ValueError):
                commit_problems(root, "--all", head)
