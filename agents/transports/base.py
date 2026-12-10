"""Transport 共通インターフェース（SPEC.md 6.1）。

Transport は実行場所（local / ssh）の差を吸収する。
どの Transport でも同じ Task Packet と Result Report を使う。
"""
from __future__ import annotations

from pathlib import Path


class Transport:
    """ノード上で worker_exec.py を 1 回実行する。戻り値は終了コード。"""

    name = ""

    def run(self, packet: Path, report: Path, *, log: Path | None = None, attempt: int = 1) -> int:
        raise NotImplementedError
