"""ダミーの Git リポジトリで sync / status / build / lock / doctor を通しで確かめる。"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from _helpers import META, ROOT, load_meta_module, run_git
from lib import exitcodes as ec
from lib.manifest import load_lock
from lib.nodes import local_platform


def make_origin(base: Path, name: str, files: dict[str, str], tag: str | None = None) -> Path:
    path = base / "origins" / name
    path.mkdir(parents=True)
    run_git(["init", "-q", "-b", "main"], path)
    for rel, text in files.items():
        (path / rel).write_text(text, encoding="utf-8")
    run_git(["add", "."], path)
    run_git(["commit", "-q", "-m", "init"], path)
    if tag:
        run_git(["tag", tag], path)
    return path


class E2ETest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.front = make_origin(self.tmp, "front", {"front.py": "X = 1\n"}, tag="v1.0-k.1")
        self.core = make_origin(self.tmp, "core", {
            "CMakeLists.txt": "cmake_minimum_required(VERSION 3.16)\nproject(core NONE)\n"})
        self.bridge = make_origin(self.tmp, "bridge", {"README.md": "bridge\n"})

        self.root = self.tmp / "meta"
        (self.root / "agents").mkdir(parents=True)
        shutil.copy(ROOT / "agents" / "config.toml", self.root / "agents" / "config.toml")
        (self.root / "manifest.toml").write_text(f"""
[meta]
schema_version = 2
suite = "test"

[repos.front]
url = "{self.front}"
branch = "main"
pin = "tag"
tag_pattern = "v*-k.*"
build = "python"

[repos.core]
url = "{self.core}"
branch = "main"
pin = "commit"
depends_on = ["front"]
build = "cmake"
provides = {{ capi = "1" }}

[repos.bridge]
url = "{self.bridge}"
branch = "main"
pin = "commit"
depends_on = ["core"]
requires = {{ "core.capi" = "1" }}
""", encoding="utf-8")
        los, larch = local_platform()
        self.ws = self.tmp / "ws"
        (self.root / "nodes.toml").write_text(f"""
[meta]
schema_version = 2

[nodes.here]
os = "{los}"
arch = "{larch}"
transport = "local"
workspace_root = "{self.ws}"
available_backends = []
capabilities = ["python"]
""", encoding="utf-8")

    def meta(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run([sys.executable, str(META), "--root", str(self.root), *args],
                              capture_output=True, text=True, stdin=subprocess.DEVNULL)

    def status(self) -> dict:
        proc = self.meta("status", "--json")
        return json.loads(proc.stdout)

    def test_full_flow(self):
        # 初回は lock がないので --locked は失敗する
        self.assertEqual(self.meta("sync", "--locked").returncode, ec.CHECK_FAILED)

        proc = self.meta("sync", "--latest")
        self.assertEqual(proc.returncode, ec.OK, proc.stdout + proc.stderr)
        st = self.status()
        self.assertEqual([r["state"] for r in st["repos"]], ["latest"] * 3)
        self.assertIsNone(st["lock"])
        self.assertEqual(st["interface_problems"], [])

        # 端末がないと lock は人間の承認ゲートで止まる
        proc = self.meta("lock", "--baseline", "--suite-version", "t.1")
        self.assertEqual(proc.returncode, ec.POLICY_VIOLATION, proc.stdout + proc.stderr)
        self.assertIn("対話端末", proc.stderr)

        # 承認を通した場合の書き込み内容を確かめる
        meta = load_meta_module()
        meta.require_human_confirmation = lambda expected, action: None
        rc = meta.main(["--root", str(self.root), "lock", "--baseline", "--suite-version", "t.1"])
        self.assertEqual(rc, ec.OK)
        lock = load_lock(self.root / "manifest.lock.json")
        self.assertTrue(lock["baseline"])
        self.assertEqual(lock["repos"]["front"]["tag"], "v1.0-k.1")

        # origin が進むと、未検証コミット数が増える
        (self.core / "a.txt").write_text("a\n", encoding="utf-8")
        run_git(["add", "."], self.core)
        run_git(["commit", "-q", "-m", "more"], self.core)
        self.assertEqual(self.meta("sync", "--locked").returncode, ec.OK)
        self.assertEqual(self.meta("status", "--fetch").returncode, ec.OK)
        core = next(r for r in self.status()["repos"] if r["repo"] == "core")
        self.assertEqual(core["state"], "locked")
        self.assertEqual(core["unverified"], 1)

        # 基準 clone を手で変えると sync は拒否する
        (self.ws / "repos" / "bridge" / "README.md").write_text("edited\n", encoding="utf-8")
        proc = self.meta("sync", "--latest")
        self.assertEqual(proc.returncode, ec.POLICY_VIOLATION)
        run_git(["checkout", "--", "README.md"], self.ws / "repos" / "bridge")

        # ビルド（dry-run と実行）
        proc = self.meta("build", "--dry-run")
        self.assertEqual(proc.returncode, ec.OK)
        self.assertIn("compileall", proc.stdout)
        if shutil.which("cmake"):
            proc = self.meta("build")
            self.assertEqual(proc.returncode, ec.OK, proc.stdout + proc.stderr)
            self.assertTrue((self.ws / "build").is_dir())

        # 点検（backend なしのノード）
        proc = self.meta("doctor")
        self.assertIn(proc.returncode, (ec.OK,), proc.stdout + proc.stderr)
        self.assertTrue(any((self.root / "runs" / "doctor").glob("*.json")))

    def test_interface_mismatch_fails_status(self):
        path = self.root / "manifest.toml"
        path.write_text(path.read_text(encoding="utf-8").replace('"core.capi" = "1"', '"core.capi" = "2"'),
                        encoding="utf-8")
        self.assertEqual(self.meta("status").returncode, ec.CHECK_FAILED)

    def test_workspace_inside_git_repo_is_rejected(self):
        run_git(["init", "-q"], self.tmp)
        proc = self.meta("sync", "--latest")
        self.assertEqual(proc.returncode, ec.POLICY_VIOLATION)
        self.assertIn("Git リポジトリ", proc.stderr)


if __name__ == "__main__":
    unittest.main()
