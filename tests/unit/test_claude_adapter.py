"""claude アダプタの起動コマンドと成否判定（SPEC.md 5.3）。"""
from __future__ import annotations

import json
import unittest

from agents.adapters import claude_code
from agents.adapters.base import assert_no_forbidden_flags
from lib import exitcodes as ec
from lib.exitcodes import KirimaError


class BuildCommandTest(unittest.TestCase):
    def test_read_only_flags(self):
        argv = claude_code.build_command("review", "プロンプト")
        self.assertEqual(argv[0], "claude")
        self.assertIn("-p", argv)
        self.assertIn("--output-format", argv)
        self.assertEqual(argv[argv.index("--output-format") + 1], "json")
        self.assertEqual(argv[argv.index("--permission-mode") + 1], "dontAsk")
        self.assertEqual(argv[argv.index("--tools") + 1], "Read,Glob,Grep")
        self.assertEqual(argv[-1], "プロンプト")

    def test_no_forbidden_flags(self):
        for mode in ("review", "docs-check", "implement"):
            argv = claude_code.build_command(mode, "p")
            self.assertNotIn("--dangerously-skip-permissions", argv)
            self.assertNotIn("bypassPermissions", argv)

    def test_edit_mode_disallows_commit_push(self):
        argv = claude_code.build_command("implement", "p")
        self.assertIn("--disallowedTools", argv)
        i = argv.index("--disallowedTools")
        self.assertEqual(argv[i + 1], "Bash(git commit *)")
        self.assertEqual(argv[i + 2], "Bash(git push *)")

    def test_budget_and_model(self):
        argv = claude_code.build_command(
            "review", "p", max_budget_usd=5.0, model="sonnet"
        )
        self.assertEqual(argv[argv.index("--max-budget-usd") + 1], "5.00")
        self.assertEqual(argv[argv.index("--model") + 1], "sonnet")

    def test_custom_binary(self):
        argv = claude_code.build_command("review", "p", claude_bin="/opt/claude")
        self.assertEqual(argv[0], "/opt/claude")

    def test_assert_no_forbidden_flags(self):
        assert_no_forbidden_flags(["claude", "-p"])  # 例外なし
        with self.assertRaises(KirimaError):
            assert_no_forbidden_flags(["claude", "--dangerously-skip-permissions"])
        with self.assertRaises(KirimaError):
            assert_no_forbidden_flags(["claude", "--permission-mode", "bypassPermissions"])


def _result_json(**over) -> str:
    data = {
        "type": "result",
        "subtype": "success",
        "is_error": False,
        "result": "指摘はありません",
        "permission_denials": [],
        "total_cost_usd": 0.0123,
        "usage": {"input_tokens": 100, "output_tokens": 50},
    }
    data.update(over)
    return json.dumps(data)


class ParseOutcomeTest(unittest.TestCase):
    def test_completed(self):
        o = claude_code.parse_outcome(0, _result_json(), "", 12.5)
        self.assertEqual(o.outcome, "completed")
        self.assertEqual(o.usage["input_tokens"], 100)
        self.assertAlmostEqual(o.usage["cost_usd"], 0.0123)
        self.assertEqual(o.result_text, "指摘はありません")
        self.assertAlmostEqual(o.duration_seconds, 12.5)

    def test_is_error(self):
        o = claude_code.parse_outcome(0, _result_json(is_error=True, subtype="error_during_execution"), "")
        self.assertEqual(o.outcome, "error")

    def test_permission_denials(self):
        o = claude_code.parse_outcome(
            0,
            _result_json(
                permission_denials=[{"tool_name": "Bash", "tool_args": {"command": "rm -rf /"}}]
            ),
            "",
        )
        self.assertEqual(o.outcome, "denied")
        self.assertEqual(o.denied_count, 1)
        self.assertIn("Bash", o.denied_details[0])

    def test_invalid_json(self):
        o = claude_code.parse_outcome(0, "not json", "")
        self.assertEqual(o.outcome, "error")
        self.assertEqual(o.raw_status, "invalid-json")

    def test_non_result_json_is_not_success(self):
        for stdout in ("{}", _result_json(result=""), _result_json(usage=[]),
                       _result_json(subtype="unexpected")):
            with self.subTest(stdout=stdout):
                self.assertEqual(claude_code.parse_outcome(0, stdout, "").outcome, "error")

    def test_nonzero_exit(self):
        o = claude_code.parse_outcome(1, "", "boom", 1.0)
        self.assertEqual(o.outcome, "error")
        self.assertEqual(o.raw_status, 1)

    def test_sigterm_is_timeout(self):
        o = claude_code.parse_outcome(143, "", "")
        self.assertEqual(o.outcome, "timeout")


if __name__ == "__main__":
    unittest.main()
