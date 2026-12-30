"""固定版の抽出と実際の Git オブジェクトによる照合。"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from _helpers import META, run_git
from lib import exitcodes as ec
from lib.manifest import write_lock
from lib.nodes import local_platform
from lib.pins import CI, SOURCES, compare, extract

SHA = "abcd" * 10
OTHER = "0123" * 10


class ExtractTest(unittest.TestCase):
    def test_cmake(self):
        for repo, key in (("kirimasim", "KIRIMASIM_SLANG_PIN"),
                          ("kirimasim-formal-native", "SLANG_REV")):
            source = SOURCES[repo][0]
            text = f'# set({key} {OTHER})\nset(UNRELATED {OTHER})\nset({key} "{SHA}") # tag\n'
            self.assertEqual(extract(repo, source, text, {"slang"}), {"slang": SHA})
            with self.assertRaises(ValueError):
                extract(repo, source, text * 2, {"slang"})

    def test_workflow_values(self):
        text = f"  # kirimasim-ref: {OTHER}\n  kirimasim-ref: '{SHA}'\n  kirimaspice-ref: main # nightly\n"
        targets = {"kirimasim", "kirimaspice"}
        self.assertEqual(extract("kirimasim-ams", CI, text, targets),
                         {"kirimasim": SHA, "kirimaspice": "main"})
        for bad in ("", "$" + "{{ inputs.ref }}", "abcdef", "main~1"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                extract("kirimasim-ams", CI, text.replace(SHA, bad), targets)
        with self.assertRaises(ValueError):
            extract("kirimasim-ams", CI, text.replace(f"'{SHA}'", f"'{SHA}"), targets)

    def test_checkout_does_not_use_another_step(self):
        repo = "kirimasim-formal-native"
        target = "kirimasim-formal-tests"
        text = f"  repository: kurochan001/{target}\n  path: tests\n- uses: other\n  ref: {OTHER}\n"
        with self.assertRaises(ValueError):
            extract(repo, SOURCES[repo][1], text, {target})
        text = f"  repository: kurochan001/{target}\n  # tests\n  ref: {SHA}\n"
        self.assertEqual(extract(repo, SOURCES[repo][1], text, {target}), {target: SHA})
        with self.assertRaises(ValueError):
            extract(repo, SOURCES[repo][1], text.replace("  ref:", "    ref:"), {target})

    def test_structured_sources(self):
        versions = json.dumps({"slang": SHA, "z3": "5.3.3"})
        self.assertEqual(extract("kirimasim-formal-tests", "versions.json", versions, {"slang"}),
                         {"slang": SHA})
        bench = f'[tools.kirimasim]\ntag_object = "{OTHER}"\ncommit = "{SHA}"'
        self.assertEqual(extract("kirimasim-bench", "simulators/lock.toml", bench, {"kirimasim"}),
                         {"kirimasim": SHA})
        tools = json.dumps({"tools": {"kirimasim": {"commit": SHA, "tag": "v1.2.3"},
                                     "kirimasim-unr": {"commit": OTHER}, "uvm": {"version": "1"}}})
        for repo in ("kirimasim-uvm-template", "kirimasim-uvm-ddr"):
            self.assertEqual(extract(repo, "tools.lock.json", tools, {"kirimasim", "kirimasim-unr"}),
                             {"kirimasim": SHA, "kirimasim-unr": OTHER})

    def test_unreadable_pins(self):
        for text in ('{', '[]', '{}', '{"tools": []}', '{"tools": {"external": {}}}',
                     '{"tools": {"kirimasim": {}}}', '{"tools": {"kirimasim": {"commit": 0}}}'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                extract("kirimasim-uvm-ddr", "tools.lock.json", text, {"kirimasim"})

    def test_comparison_states(self):
        path = Path("unused")
        self.assertEqual(compare(path, SHA, SHA), (SHA, "match"))
        self.assertEqual(compare(path, SHA, OTHER), (SHA, "different"))
        self.assertEqual(compare(path, SHA, None), (SHA, "no-lock"))
        self.assertEqual(compare(path, "main", SHA), (None, "floating"))


class PinsCliTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repos = self.root / "ws" / "repos"
        platform, arch = local_platform()
        (self.root / "nodes.toml").write_text(f"""
[meta]
schema_version = 2
[nodes.here]
os = "{platform}"
arch = "{arch}"
transport = "local"
workspace_root = "{self.root}/ws"
""", encoding="utf-8")
        names = ["kirimasim", "kirimasim-uvm-builder", "kirimasim-uvm-template", "slang"]
        manifest = '[meta]\nschema_version = 2\nsuite = "test"\n'
        for name in names:
            manifest += f'[repos.{name}]\nurl = "local/{name}"\nbranch = "main"\npin = "commit"\n'
        (self.root / "manifest.toml").write_text(manifest, encoding="utf-8")

    def repo(self, name, source, text):
        path = self.repos / name
        (path / source).parent.mkdir(parents=True, exist_ok=True)
        (path / source).write_text(text, encoding="utf-8")
        run_git(["init", "-q", "-b", "main"], path)
        run_git(["add", "."], path)
        run_git(["commit", "-qm", "init"], path)
        return run_git(["rev-parse", "HEAD"], path)

    def pins(self, *args, code=ec.OK):
        proc = subprocess.run([sys.executable, str(META), "--root", str(self.root), "pins", *args],
                              capture_output=True, text=True, stdin=subprocess.DEVNULL)
        self.assertEqual(proc.returncode, code, proc.stdout + proc.stderr)
        return proc.stdout

    def test_dirty_clone_and_missing_lock(self):
        source = SOURCES["kirimasim"][0]
        head = self.repo("kirimasim", source, f"set(KIRIMASIM_SLANG_PIN {SHA})")
        dirty = self.repos / "kirimasim" / source
        dirty.write_text("uncommitted", encoding="utf-8")
        result = json.loads(self.pins("--repo", "kirimasim", "--json"))
        self.assertIsNone(result["suite_version"])
        self.assertEqual(result["errors"], [])
        self.assertEqual(result["pins"], [{"repo": "kirimasim", "source": source, "head": head,
                                           "target": "slang", "ref": SHA, "commit": SHA,
                                           "lock": None, "status": "no-lock"}])
        self.assertEqual(dirty.read_text(), "uncommitted")
        self.assertFalse((self.root / "manifest.lock.json").exists())

    def test_annotated_tag_and_warning(self):
        head = self.repo("kirimasim", "README.md", "test")
        path = self.repos / "kirimasim"
        run_git(["tag", "-a", "v0.7.1", "-m", "release"], path)
        self.repo("kirimasim-uvm-builder", CI, f"""  repository: kurochan001/kirimasim-uvm-template
  ref: {SHA}
  "https://github.com/kurochan001/kirimasim/releases/download/v0.7.1/$archive"
""")
        write_lock(self.root / "manifest.lock.json",
                   {"schema_version": 1, "suite_version": "test",
                    "repos": {"kirimasim": {"commit": head}, "kirimasim-uvm-template": {"commit": OTHER}}})
        args = ("--node", "here", "--repo", "kirimasim-uvm-builder")
        self.assertIn("警告", self.pins(*args))
        result = json.loads(self.pins(*args, "--json"))
        self.assertEqual(result["suite_version"], "test")
        self.assertEqual([(p["commit"], p["status"]) for p in result["pins"]],
                         [(SHA, "different"), (head, "match")])
        self.assertEqual(compare(path, "v0.8.0", head), (None, "unresolved"))

    def test_errors_are_reported_alongside_results(self):
        self.repo("kirimasim", "missing", "")
        self.repo("kirimasim-uvm-template", "tools.lock.json",
                  json.dumps({"tools": {"kirimasim": {"commit": SHA}}}))
        result = json.loads(self.pins("--json", code=ec.CHECK_FAILED))
        self.assertEqual(len(result["errors"]), 2)  # ファイルなしと clone なし
        self.assertEqual(result["pins"][0]["commit"], SHA)
        self.assertEqual(json.loads(self.pins("--repo", "slang", "--json"))["pins"], [])
        self.pins("--repo", "unknown", code=ec.INTERNAL_ERROR)
