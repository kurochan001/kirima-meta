"""ダミーの Git リポジトリで sync / status / build / lock / doctor を通しで確かめる。"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from _helpers import META, ROOT, SCRIPTS, load_meta_module, run_git
from lib import exitcodes as ec
from lib.manifest import load_lock, write_lock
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

    def test_sync_after_adding_two_repositories_to_the_manifest(self):
        # 既存の 2 件だけを記録した基準に、bridge と lint が後から加わった場合。
        lint = make_origin(self.tmp, "lint", {"README.md": "lint\n"})
        with (self.root / "manifest.toml").open("a", encoding="utf-8") as f:
            f.write(f"""
[repos.lint]
url = "{lint}"
branch = "main"
pin = "commit"
build = "none"
""")
        path = self.root / "manifest.lock.json"
        pins = {p.name: {"commit": run_git(["rev-parse", "HEAD"], p)} for p in (self.front, self.core)}
        write_lock(path, {"schema_version": 1, "suite_version": "t.1", "baseline": True, "repos": pins})
        before = path.read_bytes()
        run_git(["commit", "--allow-empty", "-qm", "advance core"], self.core)

        self.assertEqual(self.meta("sync", "--locked").returncode, ec.CHECK_FAILED)
        proc = self.meta("sync", "--locked", "--ref", "bridge=origin/main")
        self.assertEqual(proc.returncode, ec.CHECK_FAILED)
        proc = self.meta("sync", "--locked", "--ref", "bridge=origin/main", "--ref", "lint=origin/main")
        self.assertEqual(proc.returncode, ec.OK, proc.stdout + proc.stderr)
        repos = {r["repo"]: r for r in self.status()["repos"]}
        self.assertEqual(repos["core"]["head"], pins["core"]["commit"])
        self.assertEqual(repos["bridge"]["head"], run_git(["rev-parse", "HEAD"], self.bridge))
        self.assertIsNone(repos["bridge"]["lock"])
        self.assertEqual(repos["lint"]["head"], run_git(["rev-parse", "HEAD"], lint))
        self.assertIsNone(repos["lint"]["lock"])
        self.assertEqual(path.read_bytes(), before)

    def test_interface_mismatch_fails_status(self):
        path = self.root / "manifest.toml"
        path.write_text(path.read_text(encoding="utf-8").replace('"core.capi" = "1"', '"core.capi" = "2"'),
                        encoding="utf-8")
        self.assertEqual(self.meta("status").returncode, ec.CHECK_FAILED)

    def test_status_fetch_failure_preserves_local_information(self):
        self.assertEqual(self.meta("sync", "--latest").returncode, ec.OK)
        clone = self.ws / "repos" / "bridge"
        run_git(["remote", "set-url", "origin", str(self.tmp / "missing-origin")], clone)
        result = self.meta("status", "--fetch", "--json")
        self.assertEqual(result.returncode, ec.NODE_ERROR)
        bridge = next(repo for repo in json.loads(result.stdout)["repos"] if repo["repo"] == "bridge")
        self.assertIn("fetch_error", bridge)
        self.assertEqual(bridge["head"], run_git(["rev-parse", "HEAD"], clone))
        self.assertEqual(bridge["tip"], bridge["head"])

    def test_collect_diff_json_with_broken_links(self):
        (self.bridge / "README.md").write_text("[リンク](missing.md)\n", encoding="utf-8")
        run_git(["add", "README.md"], self.bridge)
        run_git(["commit", "-q", "-m", "README を更新"], self.bridge)
        self.assertEqual(self.meta("sync", "--latest").returncode, ec.OK)
        argv = [sys.executable, str(SCRIPTS / "collect-diff.py"), "--root", str(self.root),
                "--since", "main", "--json"]

        single = subprocess.run([*argv, "--repo", "bridge"], capture_output=True, text=True)
        self.assertEqual(single.returncode, ec.OK, single.stderr)
        expected = json.loads(single.stdout)
        self.assertEqual(expected["broken_links"], ["README.md:1: missing.md"])

        multiple = subprocess.run(argv, capture_output=True, text=True)
        self.assertEqual(multiple.returncode, ec.OK, multiple.stderr)
        reports = json.loads(multiple.stdout)
        self.assertEqual([report["repo"] for report in reports], ["front", "core", "bridge"])
        self.assertEqual(reports[-1], expected)

        output = self.root / "runs" / "collect"
        saved = subprocess.run([*argv, "--repo", "bridge", "--out", str(output)],
                               capture_output=True, text=True)
        self.assertEqual(saved.returncode, ec.OK, saved.stderr)
        path, = (output / "bridge").glob("*/diff.json")
        self.assertEqual(json.loads(path.read_text(encoding="utf-8")), expected)

    def test_workspace_inside_git_repo_is_rejected(self):
        run_git(["init", "-q"], self.tmp)
        proc = self.meta("sync", "--latest")
        self.assertEqual(proc.returncode, ec.POLICY_VIOLATION)
        self.assertIn("Git リポジトリ", proc.stderr)


if __name__ == "__main__":
    unittest.main()
