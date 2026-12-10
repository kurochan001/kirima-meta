"""Codex CLI の起動引数と JSONL の成否判定（SPEC.md 5.3）。"""
from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import _helpers  # noqa: F401

from agents.adapters import codex
from lib import exitcodes as ec


def events(*values: dict) -> str:
    return "\n".join(json.dumps(value, ensure_ascii=False) for value in values) + "\n"


FINAL_MESSAGE = {"type": "item.completed", "item": {"type": "agent_message", "text": "指摘\u2028なし"}}
COMPLETED = {
    "type": "turn.completed",
    "usage": {"input_tokens": 10, "output_tokens": 3, "cached_input_tokens": 5},
}


class CodexAdapterTest(unittest.TestCase):
    def test_read_only_command(self):
        for mode in ("review", "docs-check"):
            with self.subTest(mode=mode):
                argv = codex.build_command(mode, "- レビュー", codex_bin="/opt/codex", model="model")
                self.assertEqual(argv[:4], ["/opt/codex", "--ask-for-approval", "never", "exec"])
                self.assertEqual(argv[argv.index("--sandbox") + 1], "read-only")
                self.assertIn("--json", argv)
                self.assertIn("--ignore-user-config", argv)
                self.assertEqual(argv[-3:], ["--model=model", "--", "- レビュー"])
        with self.assertRaises(ValueError):
            codex.build_command("implement", "レビュー")

    def test_uses_final_message_and_usage(self):
        stdout = events(
            {"type": "thread.started"},
            {"type": "item.completed", "item": {"type": "agent_message", "text": "準備中"}},
            FINAL_MESSAGE, COMPLETED,
        )
        outcome = codex.parse_outcome(0, stdout, "", 1.5)
        self.assertEqual(outcome.outcome, "completed")
        self.assertEqual(outcome.result_text, "指摘\u2028なし")
        self.assertEqual(outcome.usage, {"input_tokens": 10, "output_tokens": 3, "cost_usd": None})
        self.assertEqual(outcome.duration_seconds, 1.5)

    def test_failure_events_override_completion(self):
        for event in (
            {"type": "turn.failed", "error": {"message": "network failed"}},
            {"type": "error", "message": "network failed"},
        ):
            with self.subTest(event=event):
                outcome = codex.parse_outcome(0, events(FINAL_MESSAGE, COMPLETED, event), "")
                self.assertEqual(outcome.outcome, "error")
                self.assertEqual(outcome.raw_status, event["type"])
                self.assertIn("network failed", outcome.denied_details)

    def test_incomplete_or_malformed_output_is_rejected_as_error(self):
        for stdout in (
            events(FINAL_MESSAGE), events(COMPLETED), events(FINAL_MESSAGE, {**COMPLETED, "usage": {}}),
            "not JSON\n" + events(FINAL_MESSAGE, COMPLETED),
        ):
            with self.subTest(stdout=stdout):
                outcome = codex.parse_outcome(0, stdout, "")
                self.assertEqual(outcome.outcome, "error")
                self.assertEqual(outcome.raw_status, "invalid-result")

    def test_exit_codes(self):
        stdout = events(FINAL_MESSAGE, COMPLETED)
        self.assertEqual(codex.parse_outcome(1, stdout, "failure").denied_details, ["failure"])
        self.assertEqual(codex.parse_outcome(143, stdout, "").outcome, "timeout")
        self.assertEqual(codex.parse_outcome(130, stdout, "").outcome, "interrupted")

    def test_file_change_event_is_denied(self):
        change = {"type": "item.completed", "item": {"type": "file_change"}}
        outcome = codex.parse_outcome(0, events(change, FINAL_MESSAGE, COMPLETED), "")
        self.assertEqual(outcome.outcome, "denied")
        self.assertEqual(outcome.denied_count, 1)

    def test_startup_rejects_local_exec_rules_before_starting_codex(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            rules_dir = root / "codex-home" / "rules"
            rules_dir.mkdir(parents=True)
            (rules_dir / "review.rules").touch()
            with patch.object(codex.subprocess, "run") as run:
                with self.assertRaises(ec.KirimaError) as failed:
                    codex.check_startup("codex", root, {"CODEX_HOME": "codex-home"})
                self.assertEqual(failed.exception.code, ec.POLICY_VIOLATION)
                run.assert_not_called()
