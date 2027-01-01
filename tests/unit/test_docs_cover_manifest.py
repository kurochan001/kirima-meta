"""manifest.toml のリポジトリが、日英の一覧と図に抜けなく載っていることを確かめる。"""
from __future__ import annotations

import re
import tomllib
import unittest
import xml.etree.ElementTree as ET

from _helpers import ROOT  # （scripts/ を sys.path に入れる）
from lib.manifest import load_lock, load_manifest

LISTS = [
    "AGENTS.md",
    "README.md", "README.ja.md",
    "SPEC.md", "SPEC.en.md",
    "docs/repositories.md", "docs/repositories.en.md",
]
FULL_DIAGRAMS = ["related-repositories", "build-order"]
DIAGRAMS = ROOT / "docs" / "diagrams"


def mentions(text: str, name: str) -> bool:
    """名前が単独で出てくるか（kirimasim は kirimasim-ams に一致させない）。"""
    return re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text) is not None


class DocsCoverManifestTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.names = list(load_manifest(ROOT / "manifest.toml").repos)

    def assert_covers(self, label: str, text: str):
        missing = [name for name in self.names if not mentions(text, name)]
        self.assertEqual(missing, [], f"{label} に載っていないリポジトリがあります")

    def test_lists(self):
        for path in LISTS:
            with self.subTest(path=path):
                self.assert_covers(path, (ROOT / path).read_text(encoding="utf-8"))

    def test_diagrams(self):
        for stem in FULL_DIAGRAMS:
            for suffix in (".svg", ".en.svg"):
                with self.subTest(diagram=stem + suffix):
                    root = ET.parse(DIAGRAMS / (stem + suffix)).getroot()
                    labels = "\n".join(e.text or "" for e in root.iter("{http://www.w3.org/2000/svg}text"))
                    self.assert_covers(stem + suffix, labels)

    def test_every_diagram_has_both_languages(self):
        english = {p.name.removesuffix(".en.svg") for p in DIAGRAMS.glob("*.en.svg")}
        japanese = {p.name.removesuffix(".svg") for p in DIAGRAMS.glob("*.svg") if not p.name.endswith(".en.svg")}
        self.assertEqual(japanese, english)

    def test_readmes_embed_the_matching_overview(self):
        for readme, suffix in (("README.ja.md", ".svg"), ("README.md", ".en.svg")):
            with self.subTest(readme=readme):
                text = (ROOT / readme).read_text(encoding="utf-8")
                images = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", text)
                self.assertIn(f"docs/diagrams/related-repositories{suffix}", images)

    def test_readme_badge_count(self):
        for path in ("README.md", "README.ja.md"):
            with self.subTest(path=path):
                self.assertIn(f"badge/repositories-{len(self.names)}-", (ROOT / path).read_text(encoding="utf-8"))

    def test_readmes_link_to_both_versions_of_ai_review(self):
        for readme, review, translation in (
            ("README.ja.md", "ai-verification-review.md", "ai-verification-review.en.md"),
            ("README.md", "ai-verification-review.en.md", "ai-verification-review.md"),
        ):
            with self.subTest(readme=readme):
                self.assertIn(f"](docs/{review})", (ROOT / readme).read_text(encoding="utf-8"))
                text = (ROOT / "docs" / review).read_text(encoding="utf-8")
                self.assertIn(f"]({translation})", text)


class SlangPatchesTest(unittest.TestCase):
    def test_register_reaches_the_locked_slang_commit_without_gaps(self):
        lock = load_lock(ROOT / "manifest.lock.json")
        self.assertIsNotNone(lock)
        pin = lock["repos"]["slang"]
        text = (ROOT / "tracking" / "slang-patches.toml").read_text(encoding="utf-8")
        patches = tomllib.loads(text)["patch"]
        header = text.split("[[patch]]", 1)[0]
        self.assertIn(pin["tag"], header)
        self.assertIn(pin["commit"], header)
        # 基底を切り替えたときに外したパッチは現行の通し番号に含めない。
        base = pin["tag"].removeprefix("kirimasim-").rsplit("-", 1)[0]
        prefix = f"SLANG-{base}-"
        current = [p for p in patches if p["id"].startswith(prefix)]
        self.assertTrue(current)
        expected = [f"{prefix}{i:02d}" for i in range(1, len(current) + 1)]
        self.assertEqual([p["id"] for p in current], expected)
        self.assertEqual(len({p["commit"] for p in current}), len(current))
        self.assertEqual(current[-1]["commit"], pin["commit"])
        for patch in current:
            with self.subTest(id=patch["id"]):
                self.assertTrue(patch["files"])
                self.assertFalse(any(path.startswith("tests/") for path in patch["files"]))

    def test_register_matches_tracked_branch(self):
        with open(ROOT / "tracking" / "slang-patches.toml", "rb") as f:
            patches = tomllib.load(f)["patch"]
        ids = [p["id"] for p in patches]
        self.assertEqual(len(ids), len(set(ids)))
        base = load_manifest(ROOT / "manifest.toml").repos["slang"].branch.removeprefix("kirimasim/")
        for p in patches:
            with self.subTest(id=p["id"]):
                self.assertIn(p["status"], ("local-only", "pr-open", "merged-upstream", "dropped"))
                self.assertRegex(p["commit"], r"^[0-9a-f]{40}$")
                if p["status"] in ("local-only", "pr-open"):
                    self.assertTrue(p["id"].startswith(f"SLANG-{base}-"), "今の基底のパッチではありません")


if __name__ == "__main__":
    unittest.main()
