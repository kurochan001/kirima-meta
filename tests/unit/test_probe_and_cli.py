from __future__ import annotations

import base64
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from _helpers import META, ROOT, SCRIPTS, load_meta_module, run_git
from lib import probe
from lib.exitcodes import INTERNAL_ERROR, KirimaError


class ProbeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def test_rule_files_in_ancestors(self):
        (self.tmp / "CLAUDE.md").write_text("x", encoding="utf-8")
        ws = self.tmp / "a" / "b"
        result = probe.check_workspace(str(ws))
        self.assertIn(str(self.tmp / "CLAUDE.md"), result["rule_files"])
        self.assertFalse(result["exists"])

    def test_inside_git_repo(self):
        run_git(["init", "-q"], self.tmp)
        result = probe.check_workspace(str(self.tmp / "ws"))
        self.assertEqual(Path(result["git_toplevel"]).resolve(), self.tmp.resolve())

    def test_inside_kirima_meta(self):
        result = probe.check_workspace(str(ROOT / "workspaces"), kirima_meta_root=str(ROOT))
        self.assertTrue(result["inside_kirima_meta"])

    def test_probe_runs_from_stdin(self):
        payload = base64.b64encode(json.dumps({"workspace_root": str(self.tmp)}).encode()).decode()
        source = (SCRIPTS / "lib" / "probe.py").read_text(encoding="utf-8")
        proc = subprocess.run([sys.executable, "-", payload], input=source, text=True,
                              capture_output=True, check=True)
        data = json.loads(proc.stdout)
        self.assertEqual(data["probe_version"], 1)
        self.assertTrue(data["tools"]["git"]["found"])
        self.assertIn("workspace", data)


class CliTest(unittest.TestCase):
    def test_argparse_error_exits_50(self):
        proc = subprocess.run([sys.executable, str(META), "sync"], capture_output=True, text=True)
        self.assertEqual(proc.returncode, INTERNAL_ERROR)

    def test_expand_command_keeps_spaces(self):
        meta = load_meta_module()
        argv = meta.expand_command("cmake -S ${SRC} -B ${BUILD_DIR}", {"SRC": "/a b", "BUILD_DIR": "/c"})
        self.assertEqual(argv, ["cmake", "-S", "/a b", "-B", "/c"])

    def test_expand_command_unknown_placeholder(self):
        meta = load_meta_module()
        with self.assertRaises(KirimaError):
            meta.expand_command("make ${NOPE}", {})


class GitignoreTest(unittest.TestCase):
    def test_local_data_ignored_and_public_docs_trackable(self):
        tmp = Path(tempfile.mkdtemp())
        (tmp / ".gitignore").write_text((ROOT / ".gitignore").read_text(encoding="utf-8"), encoding="utf-8")
        run_git(["init", "-q"], tmp)
        private_files = [
            "runs/r1/summary.md", "runs/r1/contract.md", "runs/r1/tasks/t.toml",
            "runs/doctor/x.json", "runs/unexpected.txt", "nodes.local.toml",
            "HANDOFF.local.md", "reviews/private/2026-12.md",
            ".env", ".env.local", "private.key", ".claude/settings.local.json",
        ]
        public_files = ["nodes.toml", "reviews/logs/2026-12.md", "README.md", ".env.example"]
        files = private_files + public_files
        for f in files:
            (tmp / f).parent.mkdir(parents=True, exist_ok=True)
            (tmp / f).write_text("x", encoding="utf-8")
        proc = subprocess.run(["git", "check-ignore", *files], cwd=tmp, capture_output=True, text=True)
        ignored = set(proc.stdout.split())
        self.assertEqual(ignored, set(private_files))


if __name__ == "__main__":
    unittest.main()
