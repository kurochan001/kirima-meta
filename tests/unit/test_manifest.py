from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from _helpers import ROOT  # noqa: F401  （scripts/ を sys.path に入れる）
from lib.exitcodes import INTERNAL_ERROR, KirimaError
from lib.manifest import load_lock, load_manifest, write_lock

BASE = """
[meta]
schema_version = 2
suite = "t"
"""


def write(tmp: Path, text: str) -> Path:
    path = tmp / "manifest.toml"
    path.write_text(BASE + text, encoding="utf-8")
    return path


class RealManifestTest(unittest.TestCase):
    def test_real_manifest_loads_and_orders(self):
        m = load_manifest(ROOT / "manifest.toml")
        order = m.build_order()
        self.assertEqual(len(order), 23)
        pos = {name: i for i, name in enumerate(order)}
        for name, repo in m.repos.items():
            for dep in repo.depends_on:
                self.assertLess(pos[dep], pos[name], f"{dep} は {name} より前")
        self.assertEqual(m.interface_problems(), [])

    def test_kirima_lint_tracks_the_design_without_build_dependencies(self):
        lint = load_manifest(ROOT / "manifest.toml").repos["kirima-lint"]
        self.assertEqual(lint.url, "https://github.com/kurochan001/kirima-lint.git")
        self.assertEqual((lint.branch, lint.pin), ("main", "commit"))
        self.assertEqual((lint.role, lint.extra["status"]), ("linter", "P0"))
        self.assertEqual(lint.depends_on, [])
        self.assertEqual(lint.build, "none")
        self.assertIs(lint.extra["smoke_enabled"], False)

    def test_kirima_db_tracks_run_and_regression_outputs(self):
        m = load_manifest(ROOT / "manifest.toml")
        db = m.repos["kirima-db"]
        self.assertEqual(db.url, "https://github.com/kurochan001/kirima-db.git")
        self.assertEqual((db.branch, db.pin), ("main", "commit"))
        self.assertEqual(db.role, "run-database")
        self.assertEqual(db.build, "python")
        self.assertCountEqual(db.depends_on, ["kirimasim", "kirimasim-regress"])

    def test_ddr_example_uses_verification_tools_directly(self):
        m = load_manifest(ROOT / "manifest.toml")
        ddr = m.repos["kirimasim-uvm-ddr"]
        self.assertEqual(ddr.role, "example")
        self.assertEqual(ddr.build, "python")
        self.assertCountEqual(ddr.depends_on, [
            "kirimasim", "kirimasim-regress", "kirimasim-unr",
            "kirimasim-formal", "kirimasim-formal-native",
        ])

    def test_riscv_soc_example_runs_on_kirimasim_only(self):
        soc = load_manifest(ROOT / "manifest.toml").repos["kirimasim-riscv-soc"]
        self.assertEqual(soc.url, "https://github.com/kurochan001/kirimasim-riscv-soc.git")
        self.assertEqual((soc.branch, soc.pin), ("main", "commit"))
        self.assertEqual(soc.role, "example")
        self.assertEqual(soc.build, "python")
        # kirimasim-bench の W2 は Ibex RTL 一覧の出典で、ビルドや実行には使わない。
        self.assertEqual(soc.depends_on, ["kirimasim"])

    def test_kirimasim_lec_is_tracked_but_not_built(self):
        m = load_manifest(ROOT / "manifest.toml")
        lec = m.repos["kirimasim-lec"]
        self.assertEqual(lec.url, "https://github.com/kurochan001/kirimasim-lec.git")
        self.assertEqual((lec.branch, lec.pin), ("main", "commit"))
        self.assertEqual(lec.role, "formal-checker")
        # RTL の読み込みに slang を使うかは未決定なので、依存先はまだない。
        self.assertEqual(lec.depends_on, [])
        # C++26 に必要な CMake とコンパイラが標準のビルド環境にない。
        self.assertEqual(lec.build, "none")

    def test_ties_are_sorted_by_name(self):
        m = load_manifest(ROOT / "manifest.toml")
        order = m.build_order()
        self.assertEqual(order[:5], [
            "kirima-lint", "kirimasim-formal", "kirimasim-lec", "kirimaspice", "slang",
        ])


class ValidationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def assert_invalid(self, text: str, fragment: str):
        with self.assertRaises(KirimaError) as cm:
            load_manifest(write(self.tmp, text))
        self.assertEqual(cm.exception.code, INTERNAL_ERROR)
        self.assertIn(fragment, str(cm.exception))

    def test_cycle(self):
        self.assert_invalid("""
[repos.a]
url = "u"
branch = "main"
pin = "commit"
depends_on = ["b"]
[repos.b]
url = "u"
branch = "main"
pin = "commit"
depends_on = ["a"]
""", "循環")

    def test_unknown_key(self):
        self.assert_invalid("""
[repos.a]
url = "u"
branch = "main"
pin = "commit"
depend_on = ["x"]
""", "未知のキー")

    def test_tag_pin_needs_pattern(self):
        self.assert_invalid("""
[repos.a]
url = "u"
branch = "main"
pin = "tag"
""", "tag_pattern")

    def test_requires_key_format(self):
        self.assert_invalid("""
[repos.a]
url = "u"
branch = "main"
pin = "commit"
requires = { capi = "1" }
""", "リポジトリ名.I/F 名")

    def test_interface_mismatch_is_reported(self):
        m = load_manifest(write(self.tmp, """
[repos.lib]
url = "u"
branch = "main"
pin = "commit"
provides = { capi = 2 }
[repos.app]
url = "u"
branch = "main"
pin = "commit"
depends_on = ["lib"]
requires = { "lib.capi" = "1" }
"""))
        problems = m.interface_problems()
        self.assertEqual(len(problems), 1)
        self.assertIn("lib.capi = 1", problems[0])


class LockTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.path = self.tmp / "manifest.lock.json"

    def test_roundtrip(self):
        data = {"schema_version": 1, "suite_version": "x", "repos": {"a": {"commit": "a" * 40, "tag": "v1"}}}
        write_lock(self.path, data)
        self.assertEqual(load_lock(self.path), data)
        self.assertEqual(list(self.tmp.glob(".manifest.lock.*")), [])  # 一時ファイルが残らない

    def test_missing_is_none(self):
        self.assertIsNone(load_lock(self.path))

    def test_bad_sha(self):
        self.path.write_text(json.dumps({"schema_version": 1, "repos": {"a": {"commit": "main"}}}), encoding="utf-8")
        with self.assertRaises(KirimaError):
            load_lock(self.path)


if __name__ == "__main__":
    unittest.main()
