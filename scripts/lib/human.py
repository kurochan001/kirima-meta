"""人間の承認ゲート（SPEC.md 7.2）。

lock、契約の承認などは、エージェントではなく人間が端末から実行する。
対話端末で nowhere に同じ文字列を入力させることで、非対話の実行から通らないようにする。
"""
from __future__ import annotations

import sys

from .exitcodes import POLICY_VIOLATION, KirimaError


def require_human_confirmation(expected: str, action: str) -> None:
    """対話端末で expected と同じ文字列を入力させる。一致しなければ例外。"""
    if not (sys.stdin.isatty() and sys.stdout.isatty()):
        raise KirimaError(
            f"{action}は対話端末からだけ実行できます（人間の承認ゲート、SPEC.md 7.2）",
            POLICY_VIOLATION,
        )
    answer = input(f"確認のため「{expected}」と入力してください: ").strip()
    if answer != expected:
        raise KirimaError("入力が一致しないため中止しました", POLICY_VIOLATION)
