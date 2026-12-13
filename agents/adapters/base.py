"""Adapter 共通インターフェースと正規化結果（SPEC.md 5.3）。

Adapter は backend（エージェント CLI）ごとの起動方法と成否判定の差を吸収する。
成否は CLI の終了コードだけでなく、正規化した Outcome で判断する（SPEC.md 3.1）。
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from lib.exitcodes import POLICY_VIOLATION, KirimaError

# どの backend でも使ってはいけないフラグ（権限の回避に使うもの）
FORBIDDEN_FLAGS = (
    "--dangerously-skip-permissions",
    "--dangerously-bypass-approvals-and-sandbox",
    "--auto",
)
# 「--permission-mode bypassPermissions」のような組み合わせも禁止
FORBIDDEN_MODES = ("bypassPermissions", "danger-full-access")


@dataclass
class Outcome:
    """正規化した実行結果（SPEC.md 5.3）。"""

    outcome: str  # completed / error / denied / timeout / interrupted
    raw_status: Any = None
    denied_count: int = 0
    denied_details: list[str] = field(default_factory=list)
    denied_tools: list[str] = field(default_factory=list)  # 拒否されたツール名（重複あり、拒否の順）
    usage: dict[str, Any] = field(
        default_factory=lambda: {"input_tokens": 0, "output_tokens": 0, "cost_usd": None}
    )
    duration_seconds: float = 0.0
    result_text: str = ""


def assert_no_forbidden_flags(argv: list[str]) -> None:
    """起動コマンドに使用禁止のフラグが含まれていないか確かめる（念のための二重検査）。"""
    for flag in FORBIDDEN_FLAGS:
        if flag in argv:
            raise KirimaError(f"使用禁止のフラグです: {flag}", POLICY_VIOLATION)
    for i, arg in enumerate(argv):
        if arg in ("--permission-mode", "--sandbox") and i + 1 < len(argv):
            if argv[i + 1] in FORBIDDEN_MODES:
                raise KirimaError(f"使用禁止のモードです: {arg} {argv[i + 1]}", POLICY_VIOLATION)
        # 「--permission-mode=bypassPermissions」の形も禁止
        name, sep, value = arg.partition("=")
        if sep and name in ("--permission-mode", "--sandbox") and value in FORBIDDEN_MODES:
            raise KirimaError(f"使用禁止のモードです: {arg}", POLICY_VIOLATION)
