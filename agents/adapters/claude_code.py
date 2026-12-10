"""claude（Claude Code）アダプタ（SPEC.md 5.3）。

Phase 1 で worker_exec が使うのは read-only（review / docs-check）のみ。
edit-worktree（implement）の起動コマンドも仕様どおり作るが、
worker_exec 側の Phase 1 では受け付けない（SPEC.md 12 章）。

起動: claude -p --output-format json
read-only: --permission-mode dontAsk と --tools "Read,Glob,Grep"
使用禁止: --dangerously-skip-permissions、--permission-mode bypassPermissions
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "scripts")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from agents.adapters.base import Outcome, assert_no_forbidden_flags  # noqa: E402

BACKEND = "claude"
COMMAND = "claude"

# edit モードでエージェントに許可するツール（commit / push は disallowedTools で除外する）
EDIT_ALLOWED_TOOLS = "Read,Edit,Write,Bash"
EDIT_DISALLOWED_TOOLS = ["Bash(git commit *)", "Bash(git push *)"]


def build_command(
    mode: str,
    prompt: str,
    *,
    claude_bin: str = COMMAND,
    model: str = "default",
    max_budget_usd: float | None = None,
) -> list[str]:
    """起動コマンド（引数リスト）を返す。"""
    if mode not in ("review", "docs-check", "implement"):
        raise ValueError(f"mode は review / docs-check / implement です: {mode}")
    argv = [claude_bin, "-p", "--output-format", "json", "--permission-mode", "dontAsk"]
    if mode in ("review", "docs-check"):
        argv += ["--tools", "Read,Glob,Grep"]
    else:
        argv += ["--allowedTools", EDIT_ALLOWED_TOOLS, "--disallowedTools", *EDIT_DISALLOWED_TOOLS]
    if max_budget_usd is not None:
        argv += ["--max-budget-usd", f"{max_budget_usd:.2f}"]
    if model and model != "default":
        argv += ["--model", model]
    argv.append(prompt)
    assert_no_forbidden_flags(argv[:-1])
    return argv


def _denied_details(denials: Any) -> list[str]:
    details: list[str] = []
    if isinstance(denials, list):
        for entry in denials:
            if isinstance(entry, dict):
                tool = str(entry.get("tool_name", "?"))
                args = json.dumps(entry.get("tool_args", {}), ensure_ascii=False)[:200]
                details.append(f"{tool}: {args}")
            else:
                details.append(str(entry)[:200])
    return details


def parse_outcome(
    exit_code: int,
    stdout: str,
    stderr: str,
    duration_seconds: float = 0.0,
) -> Outcome:
    """終了コードと JSON 出力から正規化結果を作る（SPEC.md 5.3）。

    claude -p --output-format json の出力は 1 つの JSON オブジェクト。
    permission_denials が空でなければ拒否（denied）、is_error か不正な JSON なら error。
    """
    if exit_code in (124, 137, 143, -9, -15):
        # タイムアウト kill（124: timeout、137: SIGKILL、143: SIGTERM）
        return Outcome(outcome="timeout", raw_status=exit_code, duration_seconds=duration_seconds)

    data: dict[str, Any] | None = None
    try:
        parsed = json.loads(stdout)
        if isinstance(parsed, dict):
            data = parsed
    except json.JSONDecodeError:
        data = None

    usage_raw = (data or {}).get("usage") or {}
    if not isinstance(usage_raw, dict):
        usage_raw = {}
    usage = {
        "input_tokens": usage_raw.get("input_tokens", 0) or 0,
        "output_tokens": usage_raw.get("output_tokens", 0) or 0,
        "cost_usd": (data or {}).get("total_cost_usd"),
    }
    result_text = str((data or {}).get("result", "") or "")
    raw_status = (data or {}).get("subtype")

    if exit_code != 0:
        tail = (stderr or "").strip().splitlines()[-3:]
        return Outcome(
            outcome="error",
            raw_status=exit_code,
            denied_details=[f"stderr: {line}" for line in tail],
            usage=usage,
            duration_seconds=duration_seconds,
            result_text=result_text,
        )
    if data is None:
        return Outcome(
            outcome="error",
            raw_status="invalid-json",
            denied_details=["JSON を解釈できません"],
            usage=usage,
            duration_seconds=duration_seconds,
        )
    denials = _denied_details(data.get("permission_denials"))
    if data.get("is_error") or (raw_status and str(raw_status).startswith("error")):
        return Outcome(
            outcome="error",
            raw_status=raw_status,
            denied_details=denials,
            usage=usage,
            duration_seconds=duration_seconds,
            result_text=result_text,
        )
    if denials:
        return Outcome(
            outcome="denied",
            raw_status=raw_status,
            denied_count=len(denials),
            denied_details=denials,
            usage=usage,
            duration_seconds=duration_seconds,
            result_text=result_text,
        )
    if (data.get("type") != "result" or raw_status != "success"
            or data.get("is_error") is not False
            or not isinstance(data.get("result"), str) or not result_text.strip()
            or not isinstance(data.get("permission_denials", []), list)
            or not isinstance(data.get("usage"), dict)
            or any(type(usage_raw.get(key)) is not int or usage_raw[key] < 0
                   for key in ("input_tokens", "output_tokens"))):
        return Outcome(
            outcome="error",
            raw_status="invalid-result",
            denied_details=["正常な result JSON ではありません"],
            duration_seconds=duration_seconds,
        )
    return Outcome(
        outcome="completed",
        raw_status=raw_status,
        usage=usage,
        duration_seconds=duration_seconds,
        result_text=result_text,
    )
