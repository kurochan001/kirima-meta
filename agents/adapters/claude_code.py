"""claude（Claude Code）アダプタ（SPEC.md 5.3）。

Phase 1 で worker_exec が使うのは read-only（review / docs-check）のみ。
edit-worktree（implement）の起動コマンドも仕様どおり作るが、
worker_exec 側の Phase 1 では受け付けない（SPEC.md 12 章）。

起動（read-only）:
  claude -p --output-format stream-json --verbose --permission-mode dontAsk
         --restricted --strict-mcp-config --no-session-persistence
         --tools=Read,Glob,Grep [--add-dir=<根拠データ>] ... <プロンプト>
  - --restricted: user / project / local の設定ファイルを読まない（verbose、フック、許可設定を持ち込まない）
  - --strict-mcp-config: --mcp-config を渡さないので MCP サーバーを読み込まない
  - 出力は JSONL。先頭の system/init で、提示されたツールと MCP サーバーを検査する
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

# read-only（review / docs-check）でエージェントに渡すツール
READ_ONLY_TOOLS = ("Read", "Glob", "Grep")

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
    add_dirs: list[str] | tuple[str, ...] = (),
) -> list[str]:
    """起動コマンド（引数リスト）を返す。プロンプトは常に最後の引数。"""
    if mode not in ("review", "docs-check", "implement"):
        raise ValueError(f"mode は review / docs-check / implement です: {mode}")
    if mode in ("review", "docs-check"):
        argv = [
            claude_bin, "-p", "--output-format", "stream-json", "--verbose",
            "--permission-mode", "dontAsk",
            "--restricted", "--strict-mcp-config", "--no-session-persistence",
            # 値を複数とるオプションがプロンプトを取り込まないよう「=」の形で渡す
            f"--tools={','.join(READ_ONLY_TOOLS)}",
        ]
        argv += [f"--add-dir={d}" for d in add_dirs]
    else:
        argv = [claude_bin, "-p", "--output-format", "json", "--permission-mode", "dontAsk",
                "--allowedTools", EDIT_ALLOWED_TOOLS, "--disallowedTools", *EDIT_DISALLOWED_TOOLS]
    if max_budget_usd is not None:
        argv += ["--max-budget-usd", f"{max_budget_usd:.2f}"]
    if model and model != "default":
        argv += ["--model", model]
    argv.append(prompt)
    assert_no_forbidden_flags(argv[:-1])
    return argv


def _load_messages(stdout: str) -> list[dict[str, Any]] | None:
    """出力をメッセージの列にする。

    受け付ける形: JSONL（stream-json）、メッセージの配列（json と verbose の組み合わせ）、
    1 つの result オブジェクト（json）。どれでもなければ None。
    """
    text = stdout.strip()
    if not text:
        return None
    try:
        parsed: Any = json.loads(text)
    except json.JSONDecodeError:
        parsed = []
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                parsed.append(json.loads(line))
            except json.JSONDecodeError:
                return None
    if isinstance(parsed, dict):
        parsed = [parsed]
    if not isinstance(parsed, list) or not all(isinstance(m, dict) for m in parsed):
        return None
    return parsed


def _denials(entries: Any) -> tuple[list[str], list[str]]:
    """permission_denials から（表示用の詳細, ツール名）を作る。"""
    details: list[str] = []
    tools: list[str] = []
    if isinstance(entries, list):
        for entry in entries:
            if isinstance(entry, dict):
                tool = str(entry.get("tool_name", "?"))
                raw_args = entry.get("tool_input", entry.get("tool_args", {}))
                args = json.dumps(raw_args, ensure_ascii=False)[:200]
                details.append(f"{tool}: {args}")
                tools.append(tool)
            else:
                details.append(str(entry)[:200])
                tools.append("?")
    return details, tools


def _unexpected_tools(init: dict[str, Any], expected: set[str]) -> list[str]:
    """init で提示されたツールと MCP サーバーのうち、想定外のものを短く列挙する。"""
    problems: list[str] = []
    tools = init.get("tools")
    if not isinstance(tools, list):
        return ["init にツール一覧がありません"]
    extra = sorted({str(t) for t in tools} - expected)
    builtin = [t for t in extra if not t.startswith("mcp__")]
    mcp_servers = sorted({t.split("__")[1] for t in extra if t.startswith("mcp__") and t.count("__") >= 2})
    if builtin:
        problems.append("想定外のツール: " + ", ".join(builtin[:10]) + (" ほか" if len(builtin) > 10 else ""))
    if mcp_servers:
        problems.append(f"MCP ツール {len(extra) - len(builtin)} 個（サーバー: {', '.join(mcp_servers)}）")
    servers = init.get("mcp_servers")
    if isinstance(servers, list) and servers:
        names = [str(s.get("name", "?")) if isinstance(s, dict) else str(s) for s in servers]
        problems.append("MCP サーバーが読み込まれています: " + ", ".join(names[:10]))
    return problems


def parse_outcome(
    exit_code: int,
    stdout: str,
    stderr: str,
    duration_seconds: float = 0.0,
    *,
    expected_tools: set[str] | None = None,
) -> Outcome:
    """終了コードと JSON 出力から正規化結果を作る（SPEC.md 5.3）。

    最後の result メッセージで成否を判定する。is_error か不正な出力なら error、
    permission_denials が空でなければ denied（result_text と使用量は残す）。
    expected_tools を渡すと、system/init で提示されたツールがその範囲内で、
    MCP サーバーがないことを確かめる。init がない、または想定外があれば error（unexpected-tools）。
    """
    if exit_code in (124, 137, 143, -9, -15):
        # タイムアウト kill（124: timeout、137: SIGKILL、143: SIGTERM）
        return Outcome(outcome="timeout", raw_status=exit_code, duration_seconds=duration_seconds)

    messages = _load_messages(stdout)
    data: dict[str, Any] | None = None
    init: dict[str, Any] | None = None
    if messages is not None:
        results = [m for m in messages if m.get("type") == "result"]
        data = results[-1] if results else None
        init = next((m for m in messages if m.get("type") == "system" and m.get("subtype") == "init"), None)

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
    if messages is None:
        return Outcome(
            outcome="error",
            raw_status="invalid-json",
            denied_details=["JSON を解釈できません"],
            duration_seconds=duration_seconds,
        )
    if expected_tools is not None:
        problems = (["init（system/init）がないため、提示されたツールを確認できません"]
                    if init is None else _unexpected_tools(init, expected_tools))
        if problems:
            return Outcome(
                outcome="error",
                raw_status="unexpected-tools",
                denied_details=problems,
                usage=usage,
                duration_seconds=duration_seconds,
                result_text=result_text,
            )
    if data is None:
        return Outcome(
            outcome="error",
            raw_status="invalid-result",
            denied_details=["result メッセージがありません"],
            duration_seconds=duration_seconds,
        )
    details, tools = _denials(data.get("permission_denials"))
    if data.get("is_error") or (raw_status and str(raw_status).startswith("error")):
        return Outcome(
            outcome="error",
            raw_status=raw_status,
            denied_details=details,
            usage=usage,
            duration_seconds=duration_seconds,
            result_text=result_text,
        )
    if (raw_status != "success"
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
    if details:
        return Outcome(
            outcome="denied",
            raw_status=raw_status,
            denied_count=len(details),
            denied_details=details,
            denied_tools=tools,
            usage=usage,
            duration_seconds=duration_seconds,
            result_text=result_text,
        )
    return Outcome(
        outcome="completed",
        raw_status=raw_status,
        usage=usage,
        duration_seconds=duration_seconds,
        result_text=result_text,
    )
