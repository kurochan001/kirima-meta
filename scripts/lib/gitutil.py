"""git コマンドの薄いラッパー。認証の入力待ちで止まらないよう GIT_TERMINAL_PROMPT=0 で実行する。"""
from __future__ import annotations

import os
import subprocess
from pathlib import Path

from .exitcodes import CHECK_FAILED, TIMEOUT, KirimaError


class GitError(KirimaError):
    pass


def git(
    args: list[str],
    cwd: Path | None = None,
    check: bool = True,
    timeout: float = 600,
) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    try:
        proc = subprocess.run(
            ["git", *args],
            cwd=cwd,
            env=env,
            text=True,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            timeout=timeout,
        )
    except FileNotFoundError:
        raise GitError("git が見つかりません", CHECK_FAILED) from None
    except subprocess.TimeoutExpired:
        raise GitError(f"git {' '.join(args)} が {timeout:.0f} 秒以内に終わりませんでした", TIMEOUT) from None
    if check and proc.returncode != 0:
        tail = (proc.stderr or proc.stdout).strip().splitlines()[-3:]
        raise GitError(f"git {' '.join(args)} が失敗しました: {' / '.join(tail)}", CHECK_FAILED)
    return proc


def out(args: list[str], cwd: Path) -> str:
    return git(args, cwd=cwd).stdout.strip()


def try_out(args: list[str], cwd: Path) -> str | None:
    proc = git(args, cwd=cwd, check=False)
    return proc.stdout.strip() if proc.returncode == 0 else None


def is_repo(path: Path) -> bool:
    return (path / ".git").exists()


def is_dirty(path: Path) -> bool:
    return out(["status", "--porcelain"], path) != ""


def head(path: Path) -> str:
    return out(["rev-parse", "HEAD"], path)


def resolve(path: Path, ref: str) -> str | None:
    """ref をコミット SHA に解決する。なければ None。"""
    return try_out(["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], path)


def count_between(path: Path, base: str, tip: str) -> int | None:
    """base..tip のコミット数。"""
    text = try_out(["rev-list", "--count", f"{base}..{tip}"], path)
    return int(text) if text is not None and text.isdigit() else None


def tags_pointing_at(path: Path, commit: str) -> list[str]:
    text = try_out(["tag", "--points-at", commit], path)
    return [t for t in (text or "").splitlines() if t]


def remote_url(path: Path, name: str) -> str | None:
    return try_out(["remote", "get-url", name], path)
