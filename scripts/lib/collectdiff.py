"""定期レビュー用の期間差分の収集（SPEC.md 4.3）。

collect-diff.py の中身。読み取り専用（git log / diff / grep だけを使う）。
--since はコミット参照（タグ・ブランチ・SHA）でも日付（git log --since の書式）でもよい。
"""
from __future__ import annotations

import re
from pathlib import Path

from . import gitutil
from .exitcodes import CHECK_FAILED, KirimaError

TODO_PATTERN = r"TODO|FIXME"
_LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
_SKIP_SCHEMES = ("http://", "https://", "mailto:", "git://", "ssh://")


def resolve_base(repo: Path, since: str) -> tuple[str | None, list[str]]:
    """--since を基準にする。コミット参照なら SHA、日付なら git log の --since 引数を返す。"""
    sha = gitutil.resolve(repo, since)
    if sha:
        return sha, []
    # コミット参照でなければ日付として扱う（拒否するより、まず試す）
    return None, [f"--since={since}"]


def _log_args(base_sha: str | None, extra: list[str]) -> list[str]:
    if base_sha:
        return [f"{base_sha}..HEAD"]
    return [*extra, "HEAD"]


def commits(repo: Path, base_sha: str | None, extra: list[str]) -> list[str]:
    text = gitutil.try_out(["log", "--oneline", "--no-decorate", *_log_args(base_sha, extra)], repo)
    return [line for line in (text or "").splitlines() if line]


def diff_name_status(repo: Path, base_sha: str | None, extra: list[str]) -> list[str]:
    """base..HEAD の変更ファイル一覧（A/M/D の付いた行）。"""
    if base_sha:
        args = ["diff", "--name-status", f"{base_sha}..HEAD"]
    else:
        # 日付指定では比較相手が定まらないので、該当コミット群の diff を合并する
        revs = gitutil.try_out(["rev-list", "--reverse", *_log_args(base_sha, extra)], repo) or ""
        args = ["log", "--name-status", "--format=", *extra, "HEAD"]
    text = gitutil.try_out(args, repo)
    return [line for line in (text or "").splitlines() if line.strip()]


def diffstat(repo: Path, base_sha: str | None, extra: list[str]) -> str:
    if base_sha:
        return gitutil.try_out(["diff", "--stat", f"{base_sha}..HEAD"], repo) or ""
    return gitutil.try_out(["log", "--stat", "--format=", *extra, "HEAD"], repo) or ""


def todo_count(repo: Path, ref: str) -> int:
    """指定 ref のツリーでの TODO / FIXME の数（git grep -c を合算）。"""
    text = gitutil.try_out(["grep", "-I", "-c", "-E", TODO_PATTERN, ref], repo)
    total = 0
    for line in (text or "").splitlines():
        # 出力は "<ref>:<path>:<count>" または "<path>:<count>"
        parts = line.rsplit(":", 1)
        if len(parts) == 2 and parts[1].isdigit():
            total += int(parts[1])
    return total


def collect(repo: Path, since: str) -> dict:
    """基準 clone で期間差分を収集する。"""
    if not gitutil.is_repo(repo):
        raise KirimaError(f"{repo}: 基準 clone がありません（meta.py sync してください）", CHECK_FAILED)
    base_sha, extra = resolve_base(repo, since)
    head = gitutil.head(repo)
    result: dict = {
        "repo": repo.name,
        "since": since,
        "base": base_sha,
        "head": head,
        "commits": commits(repo, base_sha, extra),
        "changed": diff_name_status(repo, base_sha, extra),
        "diffstat": diffstat(repo, base_sha, extra),
    }
    result["todo_head"] = todo_count(repo, "HEAD")
    if base_sha:
        result["todo_base"] = todo_count(repo, base_sha)
    else:
        result["todo_base"] = None
    return result


def render_markdown(info: dict) -> str:
    """収集結果を Markdown にする（evidence 用）。"""
    lines = [
        f"# {info['repo']} の期間差分（--since {info['since']}）",
        "",
        f"- 基準: {info['base'] or '（日付指定）'}",
        f"- HEAD: {info['head']}",
        f"- コミット数: {len(info['commits'])}",
    ]
    if info.get("todo_base") is not None:
        delta = info["todo_head"] - info["todo_base"]
        sign = "+" if delta > 0 else ""
        lines.append(f"- TODO / FIXME: {info['todo_base']} → {info['todo_head']}（{sign}{delta}）")
    else:
        lines.append(f"- TODO / FIXME（HEAD）: {info['todo_head']}")
    lines += ["", "## コミット一覧", ""]
    lines += [f"- {c}" for c in info["commits"]] or ["- （なし）"]
    lines += ["", "## 変更ファイル", ""]
    lines += [f"- {c}" for c in info["changed"]] or ["- （なし）"]
    if info["diffstat"].strip():
        lines += ["", "## diffstat", "", "```", info["diffstat"].rstrip(), "```"]
    return "\n".join(lines) + "\n"


def check_links(root: Path) -> list[str]:
    """Markdown の相対リンク切れを調べる。返り値は「ファイル:行: リンク先」の行。

    コードフェンスとインラインコード内はリンクではないので除外する
    （SystemVerilog の ``new[n](e)` `` のような書式を誤検出するため）。
    """
    problems: list[str] = []
    for md in sorted(root.rglob("*.md")):
        if ".git" in md.relative_to(root).parts:
            continue
        try:
            text = md.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        in_fence = False
        for lineno, line in enumerate(text.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("```") or stripped.startswith("~~~"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            line = re.sub(r"`[^`]*`", "", line)  # インラインコードを除く
            # マークダウンでエスケープされた括弧（new\[n\](d のような書式）はリンクではない
            line = line.replace("\\[", "").replace("\\]", "")
            for target in _LINK_RE.findall(line):
                if target.startswith(_SKIP_SCHEMES) or target.startswith("#"):
                    continue
                path_part = target.split("#", 1)[0]
                if not path_part:
                    continue
                resolved = (md.parent / path_part).resolve()
                if not resolved.exists():
                    rel = md.relative_to(root)
                    problems.append(f"{rel}:{lineno}: {target}")
    return problems
