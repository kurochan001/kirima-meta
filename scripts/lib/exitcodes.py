"""終了コード（SPEC.md 10.3）。

1 と 2 は使わない。Python は未捕捉の例外で 1、argparse は引数エラーで 2 を返すため、
意図した終了と区別できなくなる。
"""
from __future__ import annotations

OK = 0
CHECK_FAILED = 10       # ビルド・テスト・点検の失敗
POLICY_VIOLATION = 20   # ガードレール・運用ルールへの違反
TIMEOUT = 30            # タイムアウト・中断
NODE_ERROR = 40         # ノード通信・認証・ネットワークのエラー
INTERNAL_ERROR = 50     # 想定外の例外、設定ファイルや Task Packet の不正

NAMES = {
    OK: "OK",
    CHECK_FAILED: "CHECK_FAILED",
    POLICY_VIOLATION: "POLICY_VIOLATION",
    TIMEOUT: "TIMEOUT",
    NODE_ERROR: "NODE_ERROR",
    INTERNAL_ERROR: "INTERNAL_ERROR",
}


class KirimaError(Exception):
    """終了コードを伴うエラー。meta.py の最上位で捕捉して code で終了する。"""

    def __init__(self, message: str, code: int = INTERNAL_ERROR) -> None:
        super().__init__(message)
        self.code = code


def worst(*codes: int) -> int:
    """複数の結果から最も重い終了コードを返す（数値が大きいほど重い）。"""
    return max((OK, *codes))
