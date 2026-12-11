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
    """コミット参照または Git が解釈できる日付を固定する。"""
    sha = gitutil.resolve(repo, since)
    if sha:
        return sha, []
    # git log --since は解釈できない文字列でも成功するため、Git の日付検証を使う。
    key = "kirima.review-since"
    cutoff = gitutil.try_out(["-c", f"{key}={since}", "config", "--type=expiry-date", "--get", key], repo)
    if cutoff is None:
        raise KirimaError(f"{repo.name}: --since {since!r} をコミット参照または日付として解決できません",
                          CHECK_FAILED)
    return None, [f"--since=@{cutoff}"]


def diff_output(repo: Path, option: str, base_sha: str | None, log_args: list[str]) -> str:
    """比較元がない日付指定では、対象コミットごとの差分を返す。"""
    args = ["diff", option] if base_sha else ["log", option, "--format="]
    return gitutil.out([*args, *log_args], repo)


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
    log_args = [f"{base_sha}..{head}"] if base_sha else [*extra, head]
    history = gitutil.out(["log", "--oneline", "--no-decorate", *log_args], repo)
    changed = diff_output(repo, "--name-status", base_sha, log_args)
    result: dict = {
        "repo": repo.name,
        "since": since,
        "base": base_sha,
        "head": head,
        "commits": history.splitlines(),
        "changed": [line for line in changed.splitlines() if line.strip()],
        "diffstat": diff_output(repo, "--stat", base_sha, log_args),
    }
    result["todo_head"] = todo_count(repo, head)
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
    if info.get("broken_links"):
        lines += ["", "## リンク切れ", "", *(f"- {link}" for link in info["broken_links"])]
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
