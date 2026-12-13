"""claude アダプタの起動コマンドと成否判定（SPEC.md 5.3）。"""
from __future__ import annotations

import json
import unittest

from _helpers import ROOT
from agents.adapters import claude_code
from agents.adapters.base import assert_no_forbidden_flags
from lib import exitcodes as ec
from lib.agentcfg import build_agent_env, load_agent_config
from lib.exitcodes import KirimaError


class BuildCommandTest(unittest.TestCase):
    def test_read_only_flags(self):
        for mode in ("review", "docs-check"):
            with self.subTest(mode=mode):
                argv = claude_code.build_command(mode, "プロンプト", add_dirs=["/ev/a", "/ev/b"])
                self.assertEqual(argv[0], "claude")
                self.assertIn("-p", argv)
                self.assertEqual(argv[argv.index("--output-format") + 1], "stream-json")
                self.assertEqual(argv[argv.index("--permission-mode") + 1], "dontAsk")
                # ユーザー設定・MCP を持ち込まず、セッションも残さない
                for flag in ("--verbose", "--restricted", "--strict-mcp-config",
                             "--no-session-persistence", "--tools=Read,Glob,Grep",
                             "--add-dir=/ev/a", "--add-dir=/ev/b"):
                    self.assertIn(flag, argv)
                self.assertEqual(argv[-1], "プロンプト")

    def test_prompt_is_not_taken_by_variadic_options(self):
        # 値を複数とる --tools / --add-dir は「=」の形で渡し、プロンプトを取り込ませない
        for kw in ({}, {"add_dirs": ["/ev"]}):
            with self.subTest(**kw):
                argv = claude_code.build_command("review", "p", **kw)
                self.assertEqual(argv[-1], "p")
                self.assertNotIn("--tools", argv)
                self.assertNotIn("--add-dir", argv)

    def test_implement_command_unchanged(self):
        argv = claude_code.build_command("implement", "p")
        self.assertEqual(argv[argv.index("--output-format") + 1], "json")
        self.assertEqual(argv[argv.index("--allowedTools") + 1], "Read,Edit,Write,Bash")
        self.assertNotIn("--restricted", argv)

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
        with self.assertRaises(KirimaError):
            assert_no_forbidden_flags(["claude", "--permission-mode=bypassPermissions"])
        with self.assertRaises(KirimaError):
            assert_no_forbidden_flags(["codex", "--sandbox=danger-full-access"])

    def test_real_config_disables_claude_ai_connectors(self):
        cfg = load_agent_config(ROOT / "agents" / "config.toml")
        env = build_agent_env(cfg, "claude", {})
        self.assertEqual(env.get("ENABLE_CLAUDEAI_MCP_SERVERS"), "false")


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


READ_ONLY = set(claude_code.READ_ONLY_TOOLS)


def _init(tools=("Glob", "Grep", "Read"), mcp_servers=()) -> dict:
    return {"type": "system", "subtype": "init", "tools": list(tools),
            "mcp_servers": list(mcp_servers), "permissionMode": "dontAsk"}


def _jsonl(*messages) -> str:
    return "\n".join(m if isinstance(m, str) else json.dumps(m, ensure_ascii=False) for m in messages)


class StreamOutputTest(unittest.TestCase):
    """stream-json（JSONL）と、json + verbose（配列）の出力（2026-12-13 の実機の形を縮めたもの）。"""

    def test_jsonl_completed(self):
        stdout = _jsonl(_init(), {"type": "system", "subtype": "thinking_tokens", "estimated_tokens": 50},
                        {"type": "assistant", "message": {"content": [{"type": "text", "text": "…"}]}},
                        _result_json())
        o = claude_code.parse_outcome(0, stdout, "", 3.0, expected_tools=READ_ONLY)
        self.assertEqual(o.outcome, "completed")
        self.assertEqual(o.result_text, "指摘はありません")
        self.assertEqual(o.usage["input_tokens"], 100)

    def test_array_completed(self):
        # ~/.claude/settings.json の verbose で json 出力が配列になった形
        stdout = json.dumps([_init(), {"type": "rate_limit_event", "rate_limit_info": {}},
                             json.loads(_result_json())])
        o = claude_code.parse_outcome(0, stdout, "", expected_tools=READ_ONLY)
        self.assertEqual(o.outcome, "completed")

    def test_last_result_wins(self):
        stdout = _jsonl(_init(), _result_json(result="途中"), _result_json(result="最終"))
        self.assertEqual(claude_code.parse_outcome(0, stdout, "").result_text, "最終")

    def test_mcp_tools_from_user_settings_are_unexpected(self):
        init = _init(
            tools=("Glob", "Grep", "Read", "mcp__claude_ai_Gmail__search_threads",
                   "mcp__claude_ai_Gmail__send_message", "mcp__formal-oracle__formal_check"),
            mcp_servers=({"name": "formal-oracle", "status": "connected", "source": "user"},
                         {"name": "claude.ai Gmail", "status": "connected", "source": "claudeai"}),
        )
        o = claude_code.parse_outcome(0, _jsonl(init, _result_json()), "", expected_tools=READ_ONLY)
        self.assertEqual(o.outcome, "error")
        self.assertEqual(o.raw_status, "unexpected-tools")
        text = "\n".join(o.denied_details)
        self.assertIn("MCP ツール 3 個", text)
        self.assertIn("claude_ai_Gmail", text)
        self.assertIn("claude.ai Gmail", text)
        self.assertEqual(o.result_text, "指摘はありません")  # 本文は記録用に残す

    def test_unexpected_builtin_tool(self):
        o = claude_code.parse_outcome(0, _jsonl(_init(tools=("Read", "Bash")), _result_json()), "",
                                      expected_tools=READ_ONLY)
        self.assertEqual(o.raw_status, "unexpected-tools")
        self.assertIn("Bash", o.denied_details[0])

    def test_mcp_server_without_tools_is_unexpected(self):
        init = _init(mcp_servers=({"name": "claude.ai Drive", "status": "failed"},))
        o = claude_code.parse_outcome(0, _jsonl(init, _result_json()), "", expected_tools=READ_ONLY)
        self.assertEqual(o.raw_status, "unexpected-tools")

    def test_missing_init_cannot_be_verified(self):
        o = claude_code.parse_outcome(0, _result_json(), "", expected_tools=READ_ONLY)
        self.assertEqual(o.raw_status, "unexpected-tools")
        # expected_tools を渡さなければ、以前の 1 オブジェクトの形も受け付ける
        self.assertEqual(claude_code.parse_outcome(0, _result_json(), "").outcome, "completed")

    def test_read_denial_keeps_result_and_tool_names(self):
        denials = [{"tool_name": "Read", "tool_use_id": "t1",
                    "tool_input": {"file_path": "/meta/reviews/code-checklist.md"}},
                   {"tool_name": "Glob", "tool_use_id": "t2", "tool_input": {"pattern": "**/*"}}]
        o = claude_code.parse_outcome(0, _jsonl(_init(), _result_json(permission_denials=denials)), "",
                                      expected_tools=READ_ONLY)
        self.assertEqual(o.outcome, "denied")
        self.assertEqual(o.denied_count, 2)
        self.assertEqual(o.denied_tools, ["Read", "Glob"])
        self.assertIn("/meta/reviews/code-checklist.md", o.denied_details[0])
        self.assertEqual(o.result_text, "指摘はありません")
        self.assertEqual(o.usage["output_tokens"], 50)

    def test_denial_with_broken_result_is_error(self):
        denials = [{"tool_name": "Read", "tool_input": {}}]
        o = claude_code.parse_outcome(0, _jsonl(_init(), _result_json(result="", permission_denials=denials)), "")
        self.assertEqual(o.outcome, "error")
        self.assertEqual(o.raw_status, "invalid-result")

    def test_no_result_message(self):
        o = claude_code.parse_outcome(0, _jsonl(_init()), "", expected_tools=READ_ONLY)
        self.assertEqual(o.outcome, "error")
        self.assertEqual(o.raw_status, "invalid-result")

    def test_broken_jsonl_line(self):
        o = claude_code.parse_outcome(0, _jsonl(_init(), "{broken", _result_json()), "")
        self.assertEqual(o.raw_status, "invalid-json")

    def test_non_object_messages(self):
        for stdout in ("[1, 2]", '"text"', ""):
            with self.subTest(stdout=stdout):
                self.assertEqual(claude_code.parse_outcome(0, stdout, "").raw_status, "invalid-json")


if __name__ == "__main__":
    unittest.main()
