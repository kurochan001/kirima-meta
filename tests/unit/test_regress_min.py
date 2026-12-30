"""regress_min が実行漏れ、重複、不合格、壊れた Excel 報告書を通さないこと。"""
import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from _helpers import ROOT

spec = importlib.util.spec_from_file_location("regress_min", ROOT / "tests/smoke/regress_min/run.py")
smoke = importlib.util.module_from_spec(spec)
spec.loader.exec_module(smoke)


class RegressMinTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.out = Path(folder.name)
        self.trial = {"schema": "kirimasim-regress.results/1", "kind": "test", "test": "a", "class": "pass"}
        self.rows(self.trial)
        self.report = self.out / "report.xlsx"
        with zipfile.ZipFile(self.report, "w") as book:
            book.writestr("xl/workbook.xml", "<workbook/>")
            book.writestr("xl/worksheets/sheet1.xml", "<worksheet/>")

    def rows(self, *entries):
        text = "".join(json.dumps(row) + "\n" for row in entries)
        (self.out / "results.jsonl").write_text(text, encoding="utf-8")

    def test_all_selected_tests_pass(self):
        self.rows(dict(self.trial, kind="build"), dict(self.trial, test="b"), self.trial)
        smoke.check_results(self.out, {"a", "b"})

    def test_test_set_and_verdict(self):
        for rows in ([], [self.trial, self.trial], [dict(self.trial, test="b")],
                     [dict(self.trial, schema="unknown")], [dict(self.trial, **{"class": "fail"})]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.rows(*rows)
                smoke.check_results(self.out, {"a"})
        self.rows()
        with self.assertRaises(ValueError):
            smoke.check_results(self.out, set())

    def test_incomplete_report(self):
        with zipfile.ZipFile(self.report, "w") as book:
            book.writestr("xl/workbook.xml", "<workbook/>")
        with self.assertRaises(ValueError):
            smoke.check_results(self.out, {"a"})
        self.report.write_bytes(b"")
        with self.assertRaises(zipfile.BadZipFile):
            smoke.check_results(self.out, {"a"})

    def test_missing_source(self):
        with self.assertRaisesRegex(ValueError, "make_plan.py"):
            smoke.smoke(self.out / "missing", self.out, self.out, False)
