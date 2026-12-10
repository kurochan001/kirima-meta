"""自マシンでの実行（SPEC.md 6.1）。Phase 1 で唯一使える Transport。

worker_exec.py を別の Python プロセスとして起動する。
エージェントの認証情報はノード上に置くため、転送は行わない。
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from agents.transports.base import Transport


class LocalTransport(Transport):
    name = "local"

    def __init__(
        self,
        worker_exec: Path,
        python: str | None = None,
        extra_args: list[str] | None = None,
    ) -> None:
        self.worker_exec = Path(worker_exec)
        self.python = python or sys.executable
        self.extra_args = list(extra_args or [])

    def run(self, packet: Path, report: Path, *, log: Path | None = None, attempt: int = 1) -> int:
        argv = [
            self.python, str(self.worker_exec),
            "--packet", str(packet),
            "--report", str(report),
            "--attempt", str(attempt),
            *self.extra_args,
        ]
        if log is not None:
            argv += ["--log", str(log)]
        proc = subprocess.run(argv)
        return proc.returncode
