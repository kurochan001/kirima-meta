"""SSH でのリモート実行（SPEC.md 6.1）。Phase 2 で実装する。"""
from __future__ import annotations

from pathlib import Path

from agents.transports.base import Transport
from lib.exitcodes import NODE_ERROR, KirimaError


class SshTransport(Transport):
    name = "ssh"

    def run(self, packet: Path, report: Path, *, log: Path | None = None, attempt: int = 1) -> int:
        raise KirimaError(
            "ssh Transport は Phase 2 で実装します（SPEC.md 12 章）", NODE_ERROR
        )
