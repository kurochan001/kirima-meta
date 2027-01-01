"""共通方針の文書と新規コミットのトレーラーを検査する。"""
from __future__ import annotations

import re
import tempfile
import unittest
from pathlib import Path
from textwrap import dedent

from _helpers import ROOT, run_git
from check_ai_policy import (
    COMMERCIAL_RULES, COMMON, VERSION, commit_problems, document_problems, trailer_problems,
)
from lib.manifest import load_manifest


# 見出し、用語、箇条書き、段落を含め、指定された日本語の原文と照合する。
COMMERCIAL_POLICY_JA = """### 商用シミュレータおよびその他の商用EDAツールの取り扱い

商用製品のライセンス契約では、リバースエンジニアリング、競合製品の開発を目的とした利用、比較・評価結果の公開などが制限されている場合があります。

本プロジェクトでは、ライセンス契約への抵触を防ぎ、開発の独立性と検証の再現性を確保するため、個々の製品のライセンス条件にかかわらず、以下の行為を禁止します。

- 本プロジェクトの開発・調査・比較・検証を目的として、商用シミュレータやその他の商用EDAツールを実行すること
- これらの製品との動作・性能・実行結果の比較
- リバースエンジニアリングや内部動作の調査
- 上記の行為を第三者に依頼すること
- これらの製品の出力や診断情報を利用・投稿すること

第三者が取得した結果や、匿名化した抜粋・要約も禁止の対象です。ファイルの添付や外部リンクによる共有も禁止します。

実装や検証の根拠には、公開された規格・仕様、自作の最小再現例、解析解、独立した参照モデル、プロジェクトが認めたオープンソースツールを使用してください。"""


TOOLS_JA = "プロジェクトが認めたオープンソースツール"
TOOLS_EN = "open-source tools approved by the project"
FORM_ROOT = "https://github.com/kurochan001/kirima-meta/blob/main/docs/"


def japanese_notice(directory):
    return COMMERCIAL_POLICY_JA.replace(
        TOOLS_JA, f"[{TOOLS_JA}]({directory}OPEN_SOURCE_TOOLS.ja.md)"
    )


class PolicyFilesTest(unittest.TestCase):
    def test_commercial_policy_preserves_japanese_wording(self):
        for name in ("AI_POLICY.ja.md", "README.ja.md", "AGENTS.md", "docs/ai-policy.md"):
            with self.subTest(document=name):
                text = (ROOT / name).read_text(encoding="utf-8")
                expected = japanese_notice("" if name.startswith("docs/") else "docs/")
                if name == "AI_POLICY.ja.md":
                    expected = expected.replace("### ", "## ", 1)
                self.assertEqual(text.count(expected), 1)

        for path in (ROOT / ".github" / "ISSUE_TEMPLATE").glob("*.yml"):
            if path.name == "config.yml":
                continue
            with self.subTest(form=path.name):
                text = path.read_text(encoding="utf-8")
                notice = text.split("      value: |\n", 1)[1].split("\n  - type: ", 1)[0]
                self.assertEqual(dedent(notice).count(japanese_notice(FORM_ROOT)), 1)

    def test_english_scope_matches_the_policy_in_documents_and_forms(self):
        policy = (ROOT / "AI_POLICY.md").read_text(encoding="utf-8")
        heading = "## Use of commercial simulators and other commercial EDA tools"
        body = policy.split(heading + "\n", 1)[1].split("\n### ", 1)[0].rstrip()
        self.assertIn(
            "- Running commercial simulators or other commercial electronic design automation (EDA) tools "
            "for the purpose of development, investigation, comparison, or verification within this project",
            body.splitlines(),
        )
        shared = "#" + heading + "\n" + body
        tool_link = f"[{TOOLS_EN}](docs/OPEN_SOURCE_TOOLS.md)"
        self.assertEqual(shared.count(tool_link), 1)
        for name in ("README.md", "docs/ai-policy.en.md"):
            expected = shared if name == "README.md" else shared.replace(
                tool_link, f"[{TOOLS_EN}](OPEN_SOURCE_TOOLS.md)"
            )
            with self.subTest(document=name):
                self.assertEqual((ROOT / name).read_text(encoding="utf-8").count(expected), 1)
        for path in (ROOT / ".github" / "ISSUE_TEMPLATE").glob("*.yml"):
            if path.name == "config.yml":
                continue
            with self.subTest(form=path.name):
                notice = path.read_text(encoding="utf-8").split("      value: |\n", 1)[1]
                text = dedent(notice.split("\n  - type: ", 1)[0])
                expected = shared.replace(tool_link, f"[{TOOLS_EN}]({FORM_ROOT}OPEN_SOURCE_TOOLS.md)")
                self.assertEqual(text.count(expected), 1)
                self.assertLess(text.index(expected), text.index(japanese_notice(FORM_ROOT)))

    def test_readme_navigation_precedes_policy_and_overview(self):
        for suffix, language, guide, overview in (
            ("", "[日本語](README.ja.md)", "docs/usage.en.md", "## Project overview"),
            (".ja", "[English](README.md)", "docs/usage.md", "## プロジェクトの概要"),
        ):
            with self.subTest(language=language):
                text = (ROOT / f"README{suffix}.md").read_text(encoding="utf-8")
                markers = (
                    "# kirima-meta", f"](AI_POLICY{suffix}.md)", language, guide, "[![",
                    "#" + COMMERCIAL_RULES[suffix][0], f"](docs/OPEN_SOURCE_TOOLS{suffix}.md)",
                    overview,
                )
                positions = [text.index(marker) for marker in markers]
                self.assertEqual(positions, sorted(positions))
                self.assertEqual(text.count(overview), 1)

    def test_tool_guides_link_to_managed_branches_in_both_languages(self):
        manifest = load_manifest(ROOT / "manifest.toml")
        for suffix, other in (("", ".ja"), (".ja", "")):
            path = ROOT / "docs" / f"OPEN_SOURCE_TOOLS{suffix}.md"
            text = path.read_text(encoding="utf-8")
            self.assertIn(f"](OPEN_SOURCE_TOOLS{other}.md)", text)
            for name, repo in manifest.repos.items():
                with self.subTest(language=suffix, repository=name):
                    url = f"{repo.url.removesuffix('.git')}/blob/{repo.branch}/docs/{path.name}"
                    self.assertEqual(text.count(f"[{name}]({url})"), 1)

    def test_commercial_policy_explains_why_in_both_languages(self):
        reasons = {
            "": ("avoid license violations", "keep development independent", "make verification reproducible"),
            ".ja": ("ライセンス契約への抵触を防ぎ", "開発の独立性", "検証の再現性"),
        }
        for suffix, terms in reasons.items():
            policy = (ROOT / f"AI_POLICY{suffix}.md").read_text(encoding="utf-8")
            section = policy.split(COMMERCIAL_RULES[suffix][0], 1)[1].split("\n## ", 1)[0]
            readme = (ROOT / f"README{suffix}.md").read_text(encoding="utf-8")
            for term in terms:
                with self.subTest(suffix=suffix, term=term):
                    self.assertIn(term, section)
                    self.assertIn(term, readme)
            for form in (ROOT / ".github" / "ISSUE_TEMPLATE").glob("*.yml"):
                if form.name == "config.yml":
                    continue
                notice = form.read_text(encoding="utf-8").split("\n  - type: ")[1]
                with self.subTest(suffix=suffix, form=form.name):
                    for term in terms:
                        self.assertIn(term, notice)

    def test_bilingual_issue_forms_and_contact_links_put_english_first(self):
        forms = ROOT / ".github" / "ISSUE_TEMPLATE"
        japanese = r"[ぁ-ヿ一-龥]"
        for path in forms.glob("*.yml"):
            with self.subTest(filename=path.name):
                text = path.read_text(encoding="utf-8")
                # 短い項目はスラッシュ、投稿方針へのリンクは中点で区切る。
                for line in text.splitlines():
                    pair = re.split(r" / | · ", line, maxsplit=1)
                    if len(pair) == 2 and re.search(japanese, line):
                        self.assertNotRegex(pair[0], japanese, line)
                        self.assertRegex(pair[1], japanese, line)
                # 注意書きと各フォーム固有の説明は英語の段落から始める。
                for block in text.split("      value: |\n")[1:]:
                    body = block.partition("\n  - type: ")[0]
                    self.assertRegex(body, r"^\s*(?:\*\*)?[A-Za-z]")
                    self.assertRegex(body, japanese)

    def test_issue_forms_share_the_posting_notice_and_mandatory_confirmation(self):
        forms = ROOT / ".github" / "ISSUE_TEMPLATE"
        config = (forms / "config.yml").read_text(encoding="utf-8")
        self.assertIn("blank_issues_enabled: false", config.splitlines())
        topics = {
            "bug_report": ["what-happened", "expected", "environment"],
            "feature_request": ["feature", "reason", "example"],
            "spec_proposal": ["document", "related-sections", "proposal", "rationale", "example"],
            "expected_value_change": ["expectation", "values", "reason", "evidence"],
        }
        notices = set()
        for topic, fields in topics.items():
            with self.subTest(topic=topic):
                text = (forms / f"{topic}.yml").read_text(encoding="utf-8")
                self.assertEqual(re.findall(r"^    id: (.+)$", text, re.M), ["posting-policy", *fields])
                notice, checkbox, *_ = text.split("\n  - type: ")[1:]
                self.assertTrue(notice.startswith("markdown\n"))
                self.assertTrue(checkbox.startswith("checkboxes\n    id: posting-policy\n"))
                self.assertIn("          required: true", checkbox.splitlines())
                self.assertIn("コメント・添付", checkbox)
                self.assertIn("comments and attachments", checkbox)
                notices.add((notice, checkbox))
                for term in ("商用シミュレータ", "商用EDAツール", "リバースエンジニアリング",
                             "第三者の結果", "匿名化した抜粋", "自作の最小例", "third-party results",
                             "reverse engineer", "ask others", "minimal example",
                             COMMON + "AI_POLICY.md#", COMMON + "AI_POLICY.ja.md#"):
                    self.assertIn(term, notice)
        self.assertEqual(len(notices), 1)

    def test_shared_policy_and_instructions(self):
        self.assertEqual(document_problems(ROOT, shared=True), [])
        names = set(load_manifest(ROOT / "manifest.toml").repos)
        inventories = []
        for path in ("docs/ai-policy.md", "docs/ai-policy.en.md"):
            text = (ROOT / path).read_text(encoding="utf-8")
            rows = re.findall(r"^\| `([\w-]+)` \|", text, re.M)
            self.assertCountEqual(rows, names, path)
            inventory = {}
            for name in rows:
                row = next(line for line in text.splitlines() if line.startswith(f"| `{name}` |"))
                urls = re.findall(r"\]\((https://github\.com/[^)]+)\)", row)
                project = f"https://github.com/kurochan001/{name}"
                self.assertGreaterEqual(len(urls), 3, name)
                self.assertRegex(urls[0], rf"^{re.escape(project)}/commit/[0-9a-f]{{40}}$")
                self.assertRegex(urls[1], rf"^{re.escape(project)}/actions/runs/[0-9]+$")
                if name == "slang":
                    sha = urls[0].rsplit("/", 1)[1]
                    self.assertEqual(urls[2], f"{project}/tree/{sha}/.github/ISSUE_TEMPLATE")
                else:
                    self.assertEqual(urls[2], f"{project}/issues/new/choose")
                inventory[name] = urls[:3]
            inventories.append(inventory)
        self.assertEqual(*inventories)

    def test_local_policy_has_both_versions_and_points_to_the_correct_language(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for suffix, version in (("", f"Version {VERSION}"), (".ja", f"第 {VERSION} 版")):
                name = f"AI_POLICY{suffix}.md"
                peer = "AI_POLICY.md" if suffix else "AI_POLICY.ja.md"
                (root / name).write_text(
                    f"**{version} · date**\n[peer]({peer}) [shared]({COMMON}{name})\n"
                    "Assisted-by: Codex:GPT-6\nCo-Authored-By\n\n"
                    + "\n".join(COMMERCIAL_RULES[suffix]) + "\n", encoding="utf-8",
                )
                (root / f"README{suffix}.md").write_text(f"[AI]({name})", encoding="utf-8")
            self.assertIn("AGENTS.md", document_problems(root, shared=False)[0])
            (root / "AGENTS.md").write_text("[AI](AI_POLICY.md)\n", encoding="utf-8")
            self.assertEqual(document_problems(root, shared=False), [])
            for name in ("AI_POLICY.md", "AI_POLICY.ja.md"):
                path = root / name
                path.write_text(path.read_text(encoding="utf-8").replace("**", ""), encoding="utf-8")
            self.assertEqual(document_problems(root, shared=False), [])
            ja = root / "AI_POLICY.ja.md"
            plain = ja.read_text(encoding="utf-8")
            ja.write_text("以前の版 " + plain, encoding="utf-8")
            self.assertEqual(len(document_problems(root, shared=False)), 1)
            ja.write_text(plain, encoding="utf-8")
            ja.write_text(ja.read_text(encoding="utf-8").replace(VERSION, "0.0")
                          .replace(COMMON + ja.name, COMMON + "AI_POLICY.md"), encoding="utf-8")
            self.assertEqual(len(document_problems(root, shared=False)), 2)
            ja.unlink()
            self.assertIn(ja.name, document_problems(root, shared=False)[0])

    def test_commercial_rules_are_required_in_each_language_and_in_the_right_section(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("AGENTS.md", "README.md", "README.ja.md", "AI_POLICY.md", "AI_POLICY.ja.md"):
                (root / name).write_bytes((ROOT / name).read_bytes())
            for suffix, clauses in COMMERCIAL_RULES.items():
                path = root / f"AI_POLICY{suffix}.md"
                original = path.read_text(encoding="utf-8")
                for clause in clauses:
                    with self.subTest(filename=path.name, clause=clause):
                        edited = original.replace(clause, "", 1)
                        if not clause.startswith("## "):
                            edited += f"\n## Appendix\n\n{clause}\n"
                        path.write_text(edited, encoding="utf-8")
                        problems = document_problems(root, shared=True)
                        self.assertEqual(len(problems), 1)
                        self.assertIn(path.name, problems[0])
                        self.assertIn(clause, problems[0])
                path.write_text(original, encoding="utf-8")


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
