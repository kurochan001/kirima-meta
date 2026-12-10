"""Codex CLI の読み取り専用アダプタ（SPEC.md 5.3）。"""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

from agents.adapters.base import Outcome, assert_no_forbidden_flags
from lib.exitcodes import NODE_ERROR, POLICY_VIOLATION, TIMEOUT, KirimaError
from lib.packet import READ_ONLY_MODES


COMMAND = "codex"
_CREDENTIAL_STORE = 'cli_auth_credentials_store="auto"'


def build_command(
    mode: str,
    prompt: str,
    *,
    codex_bin: str = COMMAND,
    model: str = "default",
) -> list[str]:
    """ローカルの読み取り専用レビューを起動する引数を組み立てる。"""
    if mode not in READ_ONLY_MODES:
        raise ValueError(f"mode は {' / '.join(READ_ONLY_MODES)} です: {mode}")
    argv = [
        codex_bin, "--ask-for-approval", "never", "exec", "--sandbox", "read-only",
        "--json", "--ephemeral", "--ignore-user-config", "--disable", "hooks",
        "--disable", "plugins", "--disable", "multi_agent_v2", "-c", 'web_search="disabled"',
        "-c", "agents.enabled=false", "-c", "allow_login_shell=false",
        "-c", _CREDENTIAL_STORE,
    ]
    if model and model != "default":
        argv.append(f"--model={model}")
    assert_no_forbidden_flags(argv)
    return [*argv, "--", prompt]


def check_startup(codex_bin: str, cwd: Path, env: dict[str, str]) -> None:
    """読み取り専用の境界と ChatGPT ログインを起動前に確認する。"""
    home = Path(env.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    rules_dir = cwd / home / "rules"
    try:
        # --ignore-user-config だけでは実行ルールは無効にならない。
        has_rules = any(path.suffix == ".rules" for path in rules_dir.iterdir())
    except FileNotFoundError:
        has_rules = False
    except OSError:
        raise KirimaError("Codex CLI のルールディレクトリを点検できません", NODE_ERROR) from None
    if has_rules:
        raise KirimaError(
            "Codex CLI の実行ルールがサンドボックス外の実行を許可する可能性があります。"
            "ルールファイルのないレビュー専用の CODEX_HOME を指定してください",
            POLICY_VIOLATION,
        )

    try:
        proc = subprocess.run(
            [codex_bin, "login", "status", "-c", _CREDENTIAL_STORE],
            cwd=cwd, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30,
        )
    except FileNotFoundError:
        raise KirimaError(f"{codex_bin} が見つかりません", NODE_ERROR) from None
    except subprocess.TimeoutExpired:
        raise KirimaError("Codex CLI の認証状態の確認がタイムアウトしました", TIMEOUT) from None
    lines = (proc.stdout + "\n" + proc.stderr).splitlines()
    if proc.returncode != 0 or "Logged in using ChatGPT" not in {line.strip() for line in lines}:
        raise KirimaError("Codex CLI の ChatGPT ログインを確認できません。codex login で確認してください", NODE_ERROR)


def parse_outcome(
    exit_code: int,
    stdout: str,
    stderr: str,
    duration_seconds: float = 0.0,
) -> Outcome:
    """JSONL の終了イベント、最終メッセージ、使用量を正規化する。"""
    result = Outcome(outcome="error", duration_seconds=duration_seconds)
    if exit_code in (124, 137, 143, -9, -15):
        result.outcome = "timeout"
        result.raw_status = exit_code
        return result
    if exit_code in (130, -2):
        result.outcome = "interrupted"
        result.raw_status = exit_code
        return result

    completed = False
    invalid_jsonl = False
    file_changes = False
    failures: list[str] = []
    for line in stdout.split("\n"):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            invalid_jsonl = True
            continue
        if not isinstance(event, dict) or not isinstance(event.get("type"), str):
            invalid_jsonl = True
            continue

        event_type = event["type"]
        if event_type == "turn.completed":
            usage = event.get("usage")
            if isinstance(usage, dict) and all(
                type(usage.get(key)) is int and usage[key] >= 0 for key in ("input_tokens", "output_tokens")
            ):
                result.usage.update(input_tokens=usage["input_tokens"], output_tokens=usage["output_tokens"])
                completed = True
            else:
                invalid_jsonl = True
        elif event_type in ("turn.failed", "error"):
            error = event.get("error")
            message = error.get("message") if isinstance(error, dict) else event.get("message")
            failures.append(str(message or event_type))
            result.raw_status = event_type
        elif event_type in ("item.started", "item.updated", "item.completed"):
            item = event.get("item")
            if not isinstance(item, dict):
                invalid_jsonl = True
            elif item.get("type") == "file_change":
                file_changes = True
            elif event_type == "item.completed" and item.get("type") == "agent_message":
                message = item.get("text")
                if isinstance(message, str):
                    result.result_text = message

    if file_changes:
        result.outcome = "denied"
        result.raw_status = "file_change"
        result.denied_count = 1
        result.denied_details = ["読み取り専用モードで Codex CLI がファイル変更を報告しました"]
    elif exit_code != 0 or failures:
        result.raw_status = result.raw_status or exit_code
        result.denied_details = failures + stderr.strip().splitlines()[-3:]
    elif invalid_jsonl or not completed or not result.result_text.strip():
        result.raw_status = "invalid-result"
        result.denied_details = ["Codex CLI から正常な完了イベントと最終メッセージを取得できませんでした"]
    else:
        result.outcome = "completed"
        result.raw_status = "turn.completed"
    return result
