"""Task Packet の読み込み・検証と Result Report の書き出し（SPEC.md 9.6、9.8）。"""
from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from _helpers import ROOT
from lib import exitcodes as ec
from lib.exitcodes import KirimaError
from lib.packet import (
    expand_placeholders,
    load_packet,
    worktree_path,
    write_report,
    load_report,
)

VALID_PACKET = """
[task]
run_id = "r1"
task_id = "T01-demo"
target_repo = "demo"
base_ref = "main"

[placement]
node = "auto"

[executor]
backend = "claude"
mode = "review"
permission = "read-only"

[objective]
summary = "レビューする"

[constraints]
allowed_paths = []
forbidden_paths = []

[guidance]
notes = ["読み取り専用"]
"""


class PacketTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def write(self, text: str, name: str = "t.toml") -> Path:
        path = self.tmp / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_valid_packet(self):
        task = load_packet(self.write(VALID_PACKET))
        self.assertEqual(task.run_id, "r1")
        self.assertEqual(task.task_id, "T01-demo")
        self.assertEqual(task.work_branch, "agent/r1/T01-demo")
        self.assertTrue(task.read_only)
        self.assertEqual(task.notes, ["読み取り専用"])

    def test_task_id_path_traversal_rejected(self):
        bad = VALID_PACKET.replace('task_id = "T01-demo"', 'task_id = "../../evil"')
        with self.assertRaises(KirimaError) as ctx:
            load_packet(self.write(bad))
        self.assertEqual(ctx.exception.code, ec.INTERNAL_ERROR)

    def test_run_id_injection_rejected(self):
        bad = VALID_PACKET.replace('run_id = "r1"', 'run_id = "r1; rm -rf /"')
        with self.assertRaises(KirimaError):
            load_packet(self.write(bad))

    def test_work_branch_must_match_pattern(self):
        bad = VALID_PACKET.replace(
            'task_id = "T01-demo"',
            'task_id = "T01-demo"\nwork_branch = "agent/r1/other"',
        )
        with self.assertRaises(KirimaError):
            load_packet(self.write(bad))

    def test_review_must_be_read_only(self):
        bad = VALID_PACKET.replace('permission = "read-only"', 'permission = "edit-worktree"')
        with self.assertRaises(KirimaError):
            load_packet(self.write(bad))

    def test_backend_none_only_for_verify(self):
        bad = VALID_PACKET.replace('backend = "claude"', 'backend = "none"')
        with self.assertRaises(KirimaError):
            load_packet(self.write(bad))

    def test_verify_requires_commands(self):
        bad = VALID_PACKET.replace('mode = "review"', 'mode = "verify"').replace(
            'permission = "read-only"', 'permission = "edit-worktree"'
        )
        with self.assertRaises(KirimaError):
            load_packet(self.write(bad))

    def test_contract_sha256_validation(self):
        bad = VALID_PACKET.replace("[objective]", '[objective]\ncontract_sha256 = "short"')
        with self.assertRaises(KirimaError):
            load_packet(self.write(bad))
        bad2 = VALID_PACKET.replace(
            "[objective]",
            '[objective]\ncontract_sha256 = "' + "a" * 64 + '"',
        )
        with self.assertRaises(KirimaError):  # contract_doc がない
            load_packet(self.write(bad2))

    def test_worktree_path(self):
        task = load_packet(self.write(VALID_PACKET))
        ws = Path("/ws")
        self.assertEqual(
            worktree_path(ws, task), Path("/ws/worktrees/demo/r1/T01-demo")
        )

    def test_expand_placeholders(self):
        task = load_packet(self.write(VALID_PACKET))
        out = expand_placeholders(
            "${WORKTREE} ${BUILD_DIR} ${DEPS_PREFIX} ${PLATFORM} ${RUN_ID} ${TASK_ID}",
            task,
            worktree=Path("/ws/wt"),
            platform="darwin-arm64",
            deps_prefix=Path("/ws/pre"),
        )
        self.assertEqual(
            out,
            "/ws/wt build/darwin-arm64 /ws/pre darwin-arm64 r1 T01-demo",
        )
        with self.assertRaises(KirimaError):
            expand_placeholders("${NOPE}", task, worktree=Path("/"), platform="p", deps_prefix=Path("/"))

    def test_report_roundtrip(self):
        path = self.tmp / "reports" / "T01.json"
        write_report(path, {"schema_version": 2, "status": "succeeded"})
        data = load_report(path)
        self.assertEqual(data["status"], "succeeded")
        self.assertIsNone(load_report(self.tmp / "nope.json"))


if __name__ == "__main__":
    unittest.main()
