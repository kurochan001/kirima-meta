"""worker_exec と dispatch の通しテスト（ダミーのリポジトリと偽のエージェント CLI）。

本物のエージェントは起動しない。偽の claude は JSON を出力するだけのスクリプト。
"""
from __future__ import annotations

import json
import os
import threading
import time
from unittest.mock import patch
import stat
import tempfile
import unittest
from datetime import datetime
from pathlib import Path

from _helpers import ROOT, load_script_module, run_git
from lib import exitcodes as ec
from lib.nodes import local_platform

MANIFEST = """
[meta]
schema_version = 2
suite = "kirima-test"

[repos.demo]
url = "https://example.invalid/demo.git"
role = "simulator"
branch = "main"
pin = "commit"
build = "none"
"""

NODES = """
[meta]
schema_version = 2
default_git_exchange_remote = "origin"

[nodes.test-local]
os = "{os}"
arch = "{arch}"
transport = "local"
workspace_root = "{ws}"
available_backends = ["claude", "codex"]
capabilities = ["macos"]
max_concurrency = 2
"""

AGENT_CONFIG = """
[defaults]
review_backend = "claude"
docs_review_backend = "claude"

[limits]
review_agent_timeout_sec = 60
implement_agent_timeout_sec = 60
acceptance_timeout_sec = 60
max_attempts = 2
run_token_budget = 1000000
claude_max_budget_usd = 5.0

[security]
strip_env = ["GH_TOKEN"]

[backends.claude]
api_key_vars = ["ANTHROPIC_API_KEY"]
"""

PACKET = """
[task]
run_id = "{run_id}"
task_id = "{task_id}"
target_repo = "demo"
base_ref = "main"

[placement]
node = "auto"

[executor]
backend = "claude"
mode = "{mode}"
permission = "read-only"
agent_timeout_sec = {timeout}
max_attempts = 1

[objective]
summary = "テストレビュー"
"""

def fake_claude(result: dict | None = None, *, tools=("Glob", "Grep", "Read"),
                mcp_servers=(), before: str = "", init: bool = True) -> str:
    """claude -p --output-format stream-json --verbose の形（JSONL）を出す偽の CLI。"""
    data = {"type": "result", "subtype": "success", "is_error": False, "result": "x",
            "permission_denials": [], "total_cost_usd": 0.0,
            "usage": {"input_tokens": 1, "output_tokens": 1}}
    data.update(result or {})
    lines = []
    if init:
        lines.append({"type": "system", "subtype": "init", "tools": list(tools),
                      "mcp_servers": list(mcp_servers), "permissionMode": "dontAsk"})
    lines.append({"type": "system", "subtype": "thinking_tokens", "estimated_tokens": 5})
    lines.append(data)
    body = "\n".join(json.dumps(line, ensure_ascii=False) for line in lines)
    return (
        "#!/bin/sh\n"
        'if [ "$1" = "--version" ]; then\n  echo "fake-claude 1.2.3"\n  exit 0\nfi\n'
        f"{before}\n"
        f"cat <<'JSONL'\n{body}\nJSONL\n"
    )


FAKE_CLAUDE_OK = fake_claude({
    "result": "# demo レビュー\n\n## 概要\n\n指摘なし",
    "total_cost_usd": 0.01,
    "usage": {"input_tokens": 10, "output_tokens": 5},
})

FAKE_CLAUDE_DIRTY = fake_claude(before='echo "編集してしまった" > leaked.txt')

FAKE_CLAUDE_DENIED = fake_claude({
    "permission_denials": [{"tool_name": "Bash", "tool_input": {"command": "rm -rf /"}}],
})

FAKE_CLAUDE_READ_DENIED = fake_claude({
    "result": "# demo レビュー\n\n指摘なし",
    "permission_denials": [{"tool_name": "Read", "tool_input": {"file_path": "/outside/secret.md"}}],
})

FAKE_CLAUDE_MCP = fake_claude(
    tools=("Glob", "Grep", "Read", "mcp__claude_ai_Gmail__search_threads"),
    mcp_servers=({"name": "claude.ai Gmail", "status": "connected", "source": "claudeai"},),
)

# init を出さない（ツールを確認できない）。以前の 1 オブジェクトの形
FAKE_CLAUDE_NO_INIT = fake_claude(init=False)

# 受け取った引数を NUL 区切りで $KIRIMA_TEST_ARGS に書き出す
FAKE_CLAUDE_ARGS = fake_claude(before='printf \'%s\\0\' "$@" > "$KIRIMA_TEST_ARGS"')

FAKE_CLAUDE_HANG = """#!/bin/sh
if [ "$1" = "--version" ]; then
  echo "fake-claude 1.2.3"
  exit 0
fi
sleep 30
"""

FAKE_CODEX_OK = """#!/bin/sh
if [ "$1" = "--version" ]; then
  echo "fake-codex 0.1.0"
  exit 0
fi
if [ "${OPENAI_API_KEY+x}${CODEX_API_KEY+x}" != "" ]; then
  exit 1
fi
if [ "$1" = "login" ] && [ "$2" = "status" ]; then
  echo "Logged in using ChatGPT" >&2
  exit 0
fi
if [ "$1 $2 $3 $4 $5 $6" != "--ask-for-approval never exec --sandbox read-only --json" ]; then
  exit 1
fi
case "$*" in
  *"シェルではファイルの探索・検索・閲覧に必要な読み取り専用コマンド"*) ;;
  *) exit 1 ;;
esac
cat <<'JSONL'
{"type":"thread.started","thread_id":"demo"}
{"type":"item.completed","item":{"type":"agent_message","text":"Codex レビュー"}}
{"type":"turn.completed","usage":{"input_tokens":11,"output_tokens":4}}
JSONL
"""


def make_script(path: Path, body: str) -> Path:
    path.write_text(body, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)
    return path


class Sandbox:
    """偽の kirima-meta と基準 clone を作る。"""

    def __init__(self, tmp: Path):
        self.tmp = tmp
        self.root = tmp / "meta"
        self.ws = tmp / "ws"
        os, arch = local_platform()
        (self.root / "agents").mkdir(parents=True)
        (self.root / "manifest.toml").write_text(MANIFEST, encoding="utf-8")
        (self.root / "nodes.toml").write_text(
            NODES.format(os=os, arch=arch, ws=self.ws), encoding="utf-8"
        )
        (self.root / "agents" / "config.toml").write_text(AGENT_CONFIG, encoding="utf-8")
        # プロンプトとチェックリストは実物を使う（プレースホルダの漏れを検出するため）
        (self.root / "agents" / "prompts").mkdir()
        (self.root / "agents" / "prompts" / "worker-review.md").write_text(
            (ROOT / "agents" / "prompts" / "worker-review.md").read_text(encoding="utf-8"),
            encoding="utf-8",
        )
        (self.root / "reviews").mkdir()
        for name in ("code-checklist.md", "docs-checklist.md"):
            (self.root / "reviews" / name).write_text(
                (ROOT / "reviews" / name).read_text(encoding="utf-8"), encoding="utf-8"
            )
        self.repo = self.ws / "repos" / "demo"
        self.repo.mkdir(parents=True)
        run_git(["init", "-q", "-b", "main"], self.repo)
        (self.repo / "a.txt").write_text("本体\n", encoding="utf-8")
        run_git(["add", "."], self.repo)
        run_git(["commit", "-q", "-m", "base"], self.repo)

    def packet(self, run_id: str = "run1", task_id: str = "T01", mode: str = "review",
               timeout: int = 60) -> Path:
        d = self.root / "runs" / run_id / "tasks"
        d.mkdir(parents=True, exist_ok=True)
        path = d / f"{task_id}.toml"
        path.write_text(
            PACKET.format(run_id=run_id, task_id=task_id, mode=mode, timeout=timeout),
            encoding="utf-8",
        )
        return path

    def report_path(self, run_id: str = "run1", task_id: str = "T01") -> Path:
        return self.root / "runs" / run_id / "reports" / f"{task_id}.json"


class WorkerExecTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.worker = load_script_module("worker_exec")

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.box = Sandbox(self.tmp)
        self.bin_dir = self.tmp / "bin"
        self.bin_dir.mkdir()

    def run_worker(self, packet: Path, report: Path, claude_body: str, **kw) -> int:
        claude = make_script(self.bin_dir / "claude", claude_body)
        argv = ["--root", str(self.box.root), "--packet", str(packet),
                "--report", str(report), "--claude-bin", str(claude)]
        return self.worker.main(argv)

    def test_succeeded(self):
        packet = self.box.packet()
        report = self.box.report_path()
        code = self.run_worker(packet, report, FAKE_CLAUDE_OK)
        self.assertEqual(code, ec.OK)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "succeeded")
        self.assertTrue(data["guardrails"]["read_only_ok"])
        self.assertIn("指摘なし", data["findings"])
        self.assertEqual(data["agent"]["backend"], "claude")
        self.assertEqual(data["agent"]["usage"]["input_tokens"], 10)
        # worktree は後片付けされる
        wt = self.box.ws / "worktrees" / "demo" / "run1" / "T01"
        self.assertFalse(wt.exists())

    def test_read_only_violation_rejected(self):
        packet = self.box.packet()
        report = self.box.report_path()
        code = self.run_worker(packet, report, FAKE_CLAUDE_DIRTY)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "rejected")
        self.assertFalse(data["guardrails"]["read_only_ok"])
        self.assertIn("leaked.txt", data["changed_files"])

    def test_existing_worktree_preserved(self):
        packet = self.box.packet()
        wt = self.box.ws / "worktrees" / "demo" / "run1" / "T01"
        wt.mkdir(parents=True)
        saved = wt / "keep.txt"
        saved.write_text("調査用", encoding="utf-8")
        code = self.run_worker(packet, self.box.report_path(), FAKE_CLAUDE_OK)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        self.assertEqual(saved.read_text(encoding="utf-8"), "調査用")

    def test_tracked_change_detected_with_exact_path(self):
        packet = self.box.packet()
        body = FAKE_CLAUDE_DIRTY.replace("leaked.txt", "a.txt")
        report = self.box.report_path()
        code = self.run_worker(packet, report, body)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        self.assertEqual(json.loads(report.read_text())["changed_files"], ["a.txt"])

    def test_denied_rejected(self):
        packet = self.box.packet()
        report = self.box.report_path()
        code = self.run_worker(packet, report, FAKE_CLAUDE_DENIED)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "rejected")
        self.assertEqual(data["agent"]["outcome"], "denied")
        self.assertIn("rm -rf", data["notes_for_parent"])

    def test_read_denial_is_recorded_and_review_succeeds(self):
        # read-only で拒否されたのが読み取りツールだけなら、記録してレビューを採用する
        report = self.box.report_path()
        code = self.run_worker(self.box.packet(), report, FAKE_CLAUDE_READ_DENIED)
        self.assertEqual(code, ec.OK)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "succeeded")
        self.assertEqual(data["agent"]["outcome"], "denied")
        self.assertEqual(data["agent"]["denied_count"], 1)
        self.assertIn("指摘なし", data["findings"])
        self.assertIn("読み取りの拒否", data["notes_for_parent"])
        self.assertIn("/outside/secret.md", data["notes_for_parent"])

    def test_mcp_tools_rejected(self):
        report = self.box.report_path()
        code = self.run_worker(self.box.packet(), report, FAKE_CLAUDE_MCP)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "rejected")
        self.assertEqual(data["agent"]["raw_status"], "unexpected-tools")
        self.assertIn("claude_ai_Gmail", data["notes_for_parent"])
        self.assertIn("claude.ai Gmail", data["notes_for_parent"])

    def test_output_without_init_rejected(self):
        # ツールを確認できない出力は、境界を確認できないので採用しない
        report = self.box.report_path()
        code = self.run_worker(self.box.packet(), report, FAKE_CLAUDE_NO_INIT)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["agent"]["raw_status"], "unexpected-tools")

    def test_claude_isolation_flags_checklist_and_evidence(self):
        evidence = self.box.root / "runs" / "run1" / "evidence" / "demo" / "-".join(local_platform())
        evidence.mkdir(parents=True)
        evidence = evidence.resolve()  # worker は --root を解決して使う（macOS の /var → /private/var）
        (evidence / "diff.md").write_text("# 根拠\n", encoding="utf-8")
        args_file = self.tmp / "args.bin"
        for mode, needle in (("review", "メモリ安全性と未定義動作"), ("docs-check", "ドキュメントレビュー")):
            with self.subTest(mode=mode), patch.dict(os.environ, {"KIRIMA_TEST_ARGS": str(args_file)}):
                code = self.run_worker(self.box.packet(task_id=f"T-{mode}", mode=mode),
                                       self.box.report_path(task_id=f"T-{mode}"), FAKE_CLAUDE_ARGS)
                self.assertEqual(code, ec.OK)
                argv = args_file.read_bytes().decode("utf-8").split("\0")[:-1]
                for flag in ("--restricted", "--strict-mcp-config", "--no-session-persistence",
                             "--verbose", "--tools=Read,Glob,Grep", f"--add-dir={evidence}"):
                    self.assertIn(flag, argv)
                self.assertEqual(argv[argv.index("--output-format") + 1], "stream-json")
                self.assertNotIn("--tools", argv)
                prompt = argv[-1]
                self.assertIn(needle, prompt)            # チェックリストの本文を埋め込む
                self.assertIn(str(evidence), prompt)     # 根拠データの場所を伝える
                self.assertNotIn("${", prompt)           # プレースホルダの漏れがない
                self.assertNotIn(str(self.box.root / "reviews"), prompt)

    def test_unsafe_agent_config_rejected(self):
        (self.box.repo / ".mcp.json").write_text("{}", encoding="utf-8")
        run_git(["add", "."], self.box.repo)
        run_git(["commit", "-q", "-m", "add mcp"], self.box.repo)
        packet = self.box.packet()
        report = self.box.report_path()
        code = self.run_worker(packet, report, FAKE_CLAUDE_OK)
        self.assertEqual(code, ec.POLICY_VIOLATION)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "rejected")
        self.assertIn(".mcp.json", data["notes_for_parent"])

    def test_timeout(self):
        packet = self.box.packet(timeout=1)
        report = self.box.report_path()
        code = self.run_worker(packet, report, FAKE_CLAUDE_HANG)
        self.assertEqual(code, ec.TIMEOUT)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "timed_out")

    def test_implement_mode_not_phase1(self):
        packet = self.box.packet(mode="implement")
        report = self.box.report_path()
        # mode=implement は permission = "edit-worktree" でないと読めない
        text = packet.read_text(encoding="utf-8").replace(
            'permission = "read-only"', 'permission = "edit-worktree"'
        )
        packet.write_text(text, encoding="utf-8")
        code = self.run_worker(packet, report, FAKE_CLAUDE_OK)
        self.assertEqual(code, ec.INTERNAL_ERROR)
        data = json.loads(report.read_text(encoding="utf-8"))
        self.assertEqual(data["status"], "escalated")

    def test_invalid_packet_writes_report(self):
        bad = self.tmp / "bad.toml"
        bad.write_text("[task]\nrun_id = \"../evil\"\n", encoding="utf-8")
        report = self.box.report_path()
        code = self.worker.main(["--root", str(self.box.root), "--packet", str(bad),
                                 "--report", str(report)])
        self.assertEqual(code, ec.INTERNAL_ERROR)

    def test_unexpected_failure_and_interrupt_include_attempt(self):
        packet = self.box.packet()
        report = self.box.report_path()
        argv = ["--root", str(self.box.root), "--packet", str(packet), "--report", str(report),
                "--attempt", "2"]
        for error, status, exited in (
            (RuntimeError("テスト例外"), "escalated", ec.INTERNAL_ERROR),
            (KeyboardInterrupt(), "timed_out", ec.TIMEOUT),
        ):
            with self.subTest(status=status), patch.object(self.worker, "execute", side_effect=error):
                self.assertEqual(self.worker.main(argv), exited)
                data = json.loads(report.read_text(encoding="utf-8"))
                self.assertEqual(data["status"], status)
                self.assertEqual(data["attempt"], 2)


class DispatchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.dispatch = load_script_module("dispatch")

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.box = Sandbox(self.tmp)
        self.bin_dir = self.tmp / "bin"
        self.bin_dir.mkdir()

    def test_approve_requires_tty(self):
        rd = self.box.root / "runs" / "run1"
        rd.mkdir(parents=True)
        (rd / "contract.md").write_text("# 契約\n", encoding="utf-8")
        code = self.dispatch.main(["--root", str(self.box.root), "approve", "run1"])
        self.assertEqual(code, ec.POLICY_VIOLATION)  # 非対話端末では通らない

    def test_run_needs_approval_for_contract_task(self):
        tasks = self.box.root / "runs" / "run1" / "tasks"
        tasks.mkdir(parents=True)
        (tasks / "T01.toml").write_text(
            PACKET.format(run_id="run1", task_id="T01", mode="review", timeout=60).replace(
                '[objective]\nsummary = "テストレビュー"',
                '[objective]\nsummary = "x"\ncontract_doc = "runs/run1/contract.md"\n'
                'contract_sha256 = "' + "a" * 64 + '"',
            ),
            encoding="utf-8",
        )
        code = self.dispatch.main(["--root", str(self.box.root), "run", "run1"])
        self.assertEqual(code, ec.POLICY_VIOLATION)

    def test_dag_cycle_rejected(self):
        tasks = self.box.root / "runs" / "run1" / "tasks"
        tasks.mkdir(parents=True)
        for tid, dep in (("T01", "T02"), ("T02", "T01")):
            text = PACKET.format(run_id="run1", task_id=tid, mode="review", timeout=60)
            text = text.replace("[placement]", f'depends_on_tasks = ["{dep}"]\n\n[placement]')
            (tasks / f"{tid}.toml").write_text(text, encoding="utf-8")
        code = self.dispatch.main(["--root", str(self.box.root), "run", "run1"])
        self.assertEqual(code, ec.INTERNAL_ERROR)

    def test_run_succeeded_and_summary(self):
        claude = make_script(self.bin_dir / "claude", FAKE_CLAUDE_OK)
        self.box.packet()
        code = self.dispatch.main([
            "--root", str(self.box.root), "run", "run1",
            "--jobs", "1", "--claude-bin", str(claude),
        ])
        self.assertEqual(code, ec.OK)
        report = json.loads(
            (self.box.root / "runs" / "run1" / "reports" / "T01.json").read_text(encoding="utf-8")
        )
        self.assertEqual(report["status"], "succeeded")
        summary = self.box.root / "runs" / "run1" / "summary.md"
        self.assertTrue(summary.is_file())
        self.assertIn("T01", summary.read_text(encoding="utf-8"))

    def test_review_runs_codex_and_uses_its_result_report(self):
        codex = make_script(self.bin_dir / "codex", FAKE_CODEX_OK)
        cfg_path = self.box.root / "agents" / "config.toml"
        cfg_path.write_text(AGENT_CONFIG.replace('review_backend = "claude"', 'review_backend = "codex"'))
        with patch.dict(os.environ, {
            "CODEX_HOME": str(self.tmp / "codex-home"),
            "OPENAI_API_KEY": "fake",
            "CODEX_API_KEY": "fake",
        }):
            code = self.dispatch.main([
                "--root", str(self.box.root), "review", "--since", "main",
                "--kind", "all", "--codex-bin", str(codex),
            ])
        self.assertEqual(code, ec.OK)
        reports = sorted((self.box.root / "runs").glob("review-*/reports/*.json"))
        self.assertEqual([path.stem for path in reports], ["demo-code", "demo-docs"])
        for report in reports:
            data = json.loads(report.read_text(encoding="utf-8"))
            self.assertEqual(data["status"], "succeeded")
            self.assertEqual(data["findings"], "Codex レビュー")
            self.assertEqual(data["agent"]["backend"], "codex")
            self.assertEqual(data["agent"]["cli_version"], "fake-codex 0.1.0")
            self.assertEqual(data["agent"]["usage"]["input_tokens"], 11)
            self.assertTrue(data["guardrails"]["read_only_ok"])

    def test_codex_api_login_is_an_infrastructure_error(self):
        codex = make_script(self.bin_dir / "codex", FAKE_CODEX_OK.replace(
            "Logged in using ChatGPT", "Logged in using an API key",
        ))
        task = self.box.packet()
        task.write_text(task.read_text().replace('backend = "claude"', 'backend = "codex"'))
        with patch.dict(os.environ, {"CODEX_HOME": str(self.tmp / "codex-home")}):
            code = self.dispatch.main([
                "--root", str(self.box.root), "run", "run1", "--codex-bin", str(codex),
            ])
        self.assertEqual(code, ec.NODE_ERROR)
        report = json.loads(self.box.report_path().read_text(encoding="utf-8"))
        self.assertEqual(report["status"], "infra_error")
        self.assertFalse((self.box.root / "runs" / "run1" / "logs" / "T01.log").exists())

    def test_dependent_task_cancelled_when_dependency_fails(self):
        dirty = make_script(self.bin_dir / "claude-dirty", FAKE_CLAUDE_DIRTY)
        tasks = self.box.root / "runs" / "run1" / "tasks"
        tasks.mkdir(parents=True)
        t01 = PACKET.format(run_id="run1", task_id="T01", mode="review", timeout=60)
        t02 = PACKET.format(run_id="run1", task_id="T02", mode="review", timeout=60).replace(
            "[placement]", 'depends_on_tasks = ["T01"]\n\n[placement]'
        )
        (tasks / "T01.toml").write_text(t01, encoding="utf-8")
        (tasks / "T02.toml").write_text(t02, encoding="utf-8")
        code = self.dispatch.main([
            "--root", str(self.box.root), "run", "run1",
            "--jobs", "1", "--claude-bin", str(dirty),
        ])
        self.assertEqual(code, ec.POLICY_VIOLATION)
        r01 = json.loads((self.box.report_path("run1", "T01")).read_text(encoding="utf-8"))
        r02 = json.loads((self.box.report_path("run1", "T02")).read_text(encoding="utf-8")) if (
            self.box.report_path("run1", "T02")
        ).exists() else None
        self.assertEqual(r01["status"], "rejected")
        # T02 は実行されず、summary に cancelled と出ればよい
        summary = (self.box.root / "runs" / "run1" / "summary.md").read_text(encoding="utf-8")
        self.assertIn("cancelled", summary)
        self.assertIsNone(r02)

    def test_parallel_tasks_run_once_and_exclusive_isolated(self):
        # mock Transport で長さの異なる実行と排他タスクを再現する。
        from lib.packet import load_packet, write_report
        tasks = []
        for tid in ("T01", "T02", "T03", "T04"):
            path = self.box.packet(task_id=tid)
            if tid == "T03":
                path.write_text(path.read_text().replace("node = \"auto\"", "node = \"auto\"\nexclusive = true"))
            tasks.append(load_packet(path))
        active = set()
        calls = []
        overlaps = []
        guard = threading.Lock()

        def fake_run(transport, packet, report, *, log=None, attempt=1):
            task = load_packet(packet)
            tid = task.task_id
            with guard:
                calls.append(tid)
                if active and (tid == "T03" or "T03" in active):
                    overlaps.append(tid)
                active.add(tid)
            time.sleep(0.03 if tid == "T01" else 0.12)
            with guard:
                active.discard(tid)
            write_report(report, {"run_id": task.run_id, "task_id": tid,
                                  "attempt": attempt, "status": "succeeded"})
            return ec.OK

        with patch.object(self.dispatch.LocalTransport, "run", fake_run):
            outcomes = self.dispatch.execute_tasks(
                self.box.root, tasks, jobs=2, node_arg=None, cfg={}
            )
        self.assertCountEqual(calls, ["T01", "T02", "T03", "T04"])
        self.assertFalse(overlaps)
        self.assertTrue(all(o.status == "succeeded" for o in outcomes.values()))

    def test_stale_report_cannot_succeed(self):
        from lib.packet import load_packet, write_report
        task = load_packet(self.box.packet())
        write_report(self.box.report_path(), {"run_id": "run1", "task_id": "T01",
                                              "attempt": 1, "status": "succeeded"})
        with patch.object(self.dispatch.LocalTransport, "run", return_value=ec.OK):
            outcomes = self.dispatch.execute_tasks(
                self.box.root, [task], jobs=1, node_arg=None, cfg={}
            )
        self.assertEqual(outcomes["T01"].status, "infra_error")
        self.assertNotEqual(outcomes["T01"].exit_code, ec.OK)

    def test_budget_stops_further_submission(self):
        from lib.packet import load_packet, write_report
        tasks = [load_packet(self.box.packet(task_id=tid)) for tid in ("T01", "T02")]
        def fake_run(transport, packet, report, *, log=None, attempt=1):
            task = load_packet(packet)
            write_report(report, {"run_id": task.run_id, "task_id": task.task_id,
                                  "attempt": attempt, "status": "succeeded",
                                  "agent": {"usage": {"input_tokens": 8, "output_tokens": 2}}})
            return ec.OK
        with patch.object(self.dispatch.LocalTransport, "run", fake_run) as mocked:
            outcomes = self.dispatch.execute_tasks(
                self.box.root, tasks, jobs=1, node_arg=None,
                cfg={"limits": {"run_token_budget": 10}}
            )
        self.assertEqual(outcomes["T01"].status, "succeeded")
        self.assertEqual(outcomes["T02"].status, "cancelled")
        self.assertNotEqual(outcomes["T02"].exit_code, ec.OK)

    def test_mismatched_run_id_rejected(self):
        path = self.box.packet()
        path.write_text(path.read_text().replace('run_id = "run1"', 'run_id = "run2"'))
        code = self.dispatch.main(["--root", str(self.box.root), "run", "run1"])
        self.assertEqual(code, ec.POLICY_VIOLATION)

    def test_review_dry_run(self):
        nodes = self.box.root / "nodes.toml"
        text = nodes.read_text(encoding="utf-8")
        second_node = text[text.index("[nodes.test-local]"):].replace("test-local", "review-local", 1)
        nodes.write_text(text + "\n" + second_node, encoding="utf-8")
        code = self.dispatch.main([
            "--root", str(self.box.root), "review", "--since", "main", "--node", "review-local", "--dry-run",
        ])
        self.assertEqual(code, ec.OK)
        tasks = list((self.box.root / "runs").glob("review-*/tasks/demo-code.toml"))
        self.assertEqual(len(tasks), 1)
        evidence = list((self.box.root / "runs").glob("review-*/evidence/demo/*/diff.md"))
        self.assertEqual(len(evidence), 1)
        from lib.packet import load_packet
        from lib.gitutil import head
        packet = load_packet(tasks[0])
        self.assertEqual(packet.base_ref, head(self.box.repo))
        self.assertEqual(packet.node, "review-local")

    def test_review_dry_runs_in_same_second_use_independent_directories(self):
        args = ["--root", str(self.box.root), "review", "--since", "main", "--dry-run"]
        with patch.object(self.dispatch, "datetime") as clock:
            clock.now.return_value = datetime(2026, 12, 11, 10, 0, 0)
            self.assertEqual(self.dispatch.main([*args, "--kind", "code"]), ec.OK)
            self.assertEqual(self.dispatch.main([*args, "--kind", "docs"]), ec.OK)
        runs = self.box.root / "runs"
        self.assertEqual(sorted(p.name for p in (runs / "review-20261211-100000" / "tasks").iterdir()),
                         ["demo-code.toml"])
        self.assertEqual(sorted(p.name for p in (runs / "review-20261211-100000-2" / "tasks").iterdir()),
                         ["demo-docs.toml"])

    def test_repeated_dependencies_are_counted_once(self):
        from lib.packet import load_packet
        first = load_packet(self.box.packet(task_id="T01"))
        second = load_packet(self.box.packet(task_id="T02"))
        second.depends_on_tasks = ["T01", "T01"]
        self.assertEqual(self.dispatch.topo_order([second, first]), [first, second])


if __name__ == "__main__":
    unittest.main()
