"""期間差分の収集とリンクチェック（SPEC.md 4.3）。"""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from _helpers import run_git
from lib import collectdiff
from lib import exitcodes as ec
from lib.exitcodes import KirimaError


def make_repo(base: Path) -> Path:
    repo = base / "repos" / "demo"
    repo.mkdir(parents=True)
    run_git(["init", "-q", "-b", "main"], repo)
    (repo / "a.txt").write_text("TODO 1件\n", encoding="utf-8")
    (repo / "README.md").write_text("# demo\n", encoding="utf-8")
    run_git(["add", "."], repo)
    run_git(["commit", "-q", "-m", "base"], repo)
    run_git(["tag", "v0"], repo)
    return repo


class CollectDiffTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = make_repo(self.tmp)

    def add_commit(self):
        (self.repo / "b.txt").write_text("TODO\nFIXME\n", encoding="utf-8")
        (self.repo / "README.md").write_text(
            "# demo\n\n[リンク](missing.md) [正常](a.txt)\n",
            encoding="utf-8",
        )
        run_git(["add", "."], self.repo)
        run_git(["commit", "-q", "-m", "second"], self.repo)

    def test_collect_since_tag(self):
        self.add_commit()
        info = collectdiff.collect(self.repo, "v0")
        self.assertEqual(len(info["commits"]), 1)
        self.assertIn("second", info["commits"][0])
        self.assertEqual(info["todo_base"], 1)
        self.assertEqual(info["todo_head"], 3)
        changed = "\n".join(info["changed"])
        self.assertIn("b.txt", changed)

    def test_collect_since_date(self):
        self.add_commit()
        info = collectdiff.collect(self.repo, "2000-01-01")
        self.assertIsNone(info["base"])
        self.assertEqual(len(info["commits"]), 2)

    def test_since_must_resolve_to_a_ref_or_date(self):
        with self.assertRaises(KirimaError) as ctx:
            collectdiff.collect(self.repo, "missing-review-ref")
        self.assertEqual(ctx.exception.code, ec.CHECK_FAILED)
        self.assertIn("--since", str(ctx.exception))

    def test_collection_uses_the_recorded_head_for_all_git_queries(self):
        original_head = run_git(["rev-parse", "HEAD"], self.repo)
        self.add_commit()
        with patch.object(collectdiff.gitutil, "head", return_value=original_head):
            info = collectdiff.collect(self.repo, "v0")
        self.assertEqual(info["head"], original_head)
        self.assertEqual(info["commits"], [])
        self.assertEqual(info["changed"], [])
        self.assertEqual(info["diffstat"], "")
        self.assertEqual(info["todo_head"], 1)

    def test_render_markdown(self):
        info = collectdiff.collect(self.repo, "v0")
        text = collectdiff.render_markdown(info)
        self.assertIn("コミット数: 0", text)
        self.assertIn("TODO / FIXME", text)

    def test_check_links(self):
        self.add_commit()
        problems = collectdiff.check_links(self.repo)
        self.assertEqual(len(problems), 1)
        self.assertIn("missing.md", problems[0])
        info = collectdiff.collect(self.repo, "v0")
        info["broken_links"] = problems
        self.assertIn(problems[0], collectdiff.render_markdown(info))

    def test_check_links_ignores_code(self):
        # コードフェンスとインラインコード内、エスケープ付き括弧はリンクではない
        (self.repo / "code.md").write_text(
            "# code\n\n`new[n](e)` と new\\[n\\](d) の書式\n\n```\n[存在しない](nowhere.md)\n```\n",
            encoding="utf-8",
        )
        run_git(["add", "."], self.repo)
        run_git(["commit", "-q", "-m", "code doc"], self.repo)
        self.assertEqual(collectdiff.check_links(self.repo), [])

    def test_missing_repo(self):
        with self.assertRaises(KirimaError) as ctx:
            collectdiff.collect(self.tmp / "repos" / "nope", "v0")
        self.assertEqual(ctx.exception.code, ec.CHECK_FAILED)


if __name__ == "__main__":
    unittest.main()
