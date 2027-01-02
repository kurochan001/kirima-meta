"""管理台帳にある公開リポジトリを読み、日英 README の状況表だけを更新する。"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, urlencode

if sys.version_info < (3, 12):
    sys.stderr.write("Python 3.12 以上が必要です\n")
    sys.exit(50)

from lib import exitcodes
from lib.manifest import Repo, load_lock, load_manifest

ROOT = Path(__file__).resolve().parents[1]
START = "<!-- repository-status:start -->"
END = "<!-- repository-status:end -->"
POLICY = ".github/workflows/ai-policy.yml"
NIGHTLY = ".github/workflows/nightly.yml"
# 表の列数。AI 方針は列にせず、表の上の要約の行に示す。
COLUMNS = 9

# issues は PullRequest を含まない。同じリクエストで総数と bug の内数を取得する。
QUERY = """
query($owner:String!, $name:String!, $ref:String!) {
  repository(owner:$owner, name:$name) {
    isPrivate
    hasIssuesEnabled
    issues(states:OPEN) { totalCount }
    bugs:issues(states:OPEN, labels:["bug"]) { totalCount }
    latestRelease { tagName }
    ref(qualifiedName:$ref) { target { ... on Commit { oid committedDate } } }
  }
}
"""


@dataclass(frozen=True)
class Status:
    sha: str
    day: str
    release: str | None
    issues: int | None
    bugs: int | None
    delta: str
    ci: tuple[str, int] | None
    policy: tuple[str, int] | None
    # nightly.yml の最後の定期実行（状態、run ID、実行日 YYYY-MM-DD）。
    nightly: tuple[str, int, str] | None = None


def api(endpoint: str, *fields: str) -> dict:
    result = subprocess.run(
        ["gh", "api", "--hostname", "github.com", endpoint, *fields],
        capture_output=True, text=True, check=True, timeout=40,
    )
    return json.loads(result.stdout)


def project(repo: Repo) -> str:
    match = re.fullmatch(r"https://github\.com/([\w-]+)/([\w.-]+)\.git", repo.url, re.ASCII)
    if not match or match[2] != repo.name or repo.name in (".", ".."):
        raise ValueError("管理台帳の GitHub URL と名前が一致しません")
    return f"{match[1]}/{match[2]}"


def distance(slug: str, base: str | None, sha: str) -> str:
    if not base:
        return "—"
    if base == sha:
        return "0"
    # 変更ファイルの一覧とパッチが付く先頭ページを避け、比較全体の件数だけを使う。
    result = api(f"repos/{slug}/compare/{base}...{sha}?per_page=1&page=2")
    ahead, behind = int(result["ahead_by"]), int(result["behind_by"])
    return f"+{ahead}" + (f" / −{behind}" if behind else "")


# 複数の通常 CI がある場合は、確認の必要性が高いものを表示する。
STATES = {
    "failure": ("🔴 Failed", "🔴 失敗"),
    "cancelled": ("🟠 Stopped", "🟠 中断"),
    "pending": ("🟡 Pending", "🟡 待機中"),
    "in_progress": ("🟡 Running", "🟡 実行中"),
    "unknown": ("❓ Unknown", "❓ 不明"),
    "success": ("🟢 Passed", "🟢 合格"),
    "skipped": ("⚪ Skipped", "⚪ 対象外"),
}


def workflow_status(slug: str, runs: list[dict], policy: bool) -> tuple[str, int] | None:
    latest = {}
    for run in sorted(runs, key=lambda r: int(r["id"]), reverse=True):
        path = run["path"].split("@")[0]
        if (path == POLICY) == policy:
            latest.setdefault(path, run)
    states = []
    for run in latest.values():
        run_id = int(run["id"])
        state = run["conclusion"] or run["status"]
        # ランナー不足などでジョブが中断されただけでも、全体が failure になることがある。
        if state == "failure":
            page = api(f"repos/{slug}/actions/runs/{run_id}/jobs?per_page=100")
            jobs = {job["conclusion"] for job in page["jobs"]}
            if (len(page["jobs"]) == page["total_count"] and "cancelled" in jobs
                    and jobs <= {"success", "cancelled", "skipped", "neutral"}):
                state = "cancelled"
        if state in ("queued", "requested", "waiting"):
            state = "pending"
        elif state in ("timed_out", "stale", "action_required"):
            state = "cancelled"
        if state not in STATES:
            state = "unknown"
        states.append((state, run_id))
    return min(states, key=lambda item: list(STATES).index(item[0]), default=None)


def nightly_status(slug: str, branch: str) -> tuple[str, int, str] | None:
    """nightly.yml を追従ブランチで最後に定期実行した結果を返す。実行の SHA は問わない。"""
    page = api(f"repos/{slug}/actions/workflows?per_page=100")
    if len(page["workflows"]) != page["total_count"]:
        raise ValueError("ワークフローの取得が不完全です")
    # ないファイルを直接読むと 404 で行全体が失敗するため、一覧から探す。
    found = [w for w in page["workflows"] if w["path"] == NIGHTLY]
    if not found:
        return None
    query = urlencode(dict(branch=branch, event="schedule", per_page=1))
    runs = api(f"repos/{slug}/actions/workflows/{int(found[0]['id'])}/runs?{query}")["workflow_runs"]
    if not runs:
        return None
    state, run_id = workflow_status(slug, runs[:1], False)
    day = datetime.fromisoformat(runs[0]["created_at"]).astimezone(timezone.utc).date().isoformat()
    return state, run_id, day


def collect(repo: Repo, base: str | None) -> Status:
    slug = project(repo)
    owner, name = slug.split("/")
    result = api("graphql", "-f", f"query={QUERY}", "-f", f"owner={owner}",
                 "-f", f"name={name}", "-f", f"ref=refs/heads/{repo.branch}")
    info = result["data"]["repository"]
    if result.get("errors") or info["isPrivate"] is not False:
        raise ValueError("公開データを確認できません")
    target = info["ref"]["target"]
    sha = target["oid"]
    if not re.fullmatch("[a-f0-9]{40}", sha):
        raise ValueError("コミット ID が不正です")
    day = datetime.fromisoformat(target["committedDate"]).astimezone(timezone.utc).date().isoformat()
    release = info["latestRelease"]
    issues = bugs = None
    if info["hasIssuesEnabled"]:
        issues, bugs = int(info["issues"]["totalCount"]), int(info["bugs"]["totalCount"])
        if not 0 <= bugs <= issues:
            raise ValueError("Issue 件数が不正です")
    query = urlencode(dict(branch=repo.branch, head_sha=sha, event="push", per_page=100))
    page = api(f"repos/{slug}/actions/runs?{query}")
    runs = page["workflow_runs"]
    if len(runs) != page["total_count"]:
        raise ValueError("ワークフローの取得が不完全です")
    ci, policy = workflow_status(slug, runs, False), workflow_status(slug, runs, True)
    nightly = nightly_status(slug, repo.branch)
    return Status(sha, day, release["tagName"] if release else None, issues, bugs,
                  distance(slug, base, sha), ci, policy, nightly)


def row(repo: Repo, status: Status | None, ja: bool, old: str) -> str:
    url = f"https://github.com/{project(repo)}"
    link = f"[{repo.name}]({url})"
    if status is None:
        # 前回行があれば再利用する。失敗が続いても印を重ねない。
        for line in old.splitlines():
            if line.startswith((f"| {link} |", f"| ⚠️ {link} |")):
                # 列の構成を変える前の行は使わない。
                if line.count("|") == COLUMNS + 1:
                    return "| ⚠️ " + line[line.index(link):]
                break
        return f"| ⚠️ {link} |" + " ? |" * (COLUMNS - 1)

    def check(run: tuple[str, int] | None) -> str:
        if not run:
            return "—"
        state, run_id = run
        return f"[{STATES[state][int(ja)]}]({url}/actions/runs/{run_id})"

    issues = bugs = "無効" if ja else "Off"
    if status.issues is not None:
        query = f"{url}/issues?q=is%3Aissue+is%3Aopen"
        issues = f"[{status.issues}]({query})"
        bugs = f"[{status.bugs}]({query}+label%3Abug)"
    release = "—"
    if status.release:
        # 外部のタグ名をそのまま Markdown として解釈させない。
        tag = status.release
        label = tag if re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9.+_-]{0,63}", tag) else "Release"
        release = f"[{label}]({url}/releases/tag/{quote(tag, safe='')})"
    head = f"[{status.sha[:8]}]({url}/commit/{status.sha})"
    delta = status.delta if status.delta != "—" else ("未収録" if ja else "Unpinned")
    nightly = "—"
    if status.nightly:
        state, run_id, ran = status.nightly
        nightly = f"{check((state, run_id))} {ran[5:]}"
    columns = [link, issues, bugs, head, status.day, release, check(status.ci), nightly, delta]
    return "| " + " | ".join(columns) + " |"


def policy_summary(repos: list[Repo], data: dict[str, Status | None], ja: bool) -> str | None:
    """AI 方針の検査を 1 行にまとめ、合格以外のリポジトリだけを実行へのリンク付きで挙げる。"""
    checked = [(repo, data[repo.name]) for repo in repos if data[repo.name] is not None]
    if not checked:
        return None
    passed = STATES["success"][int(ja)]
    others = []
    for repo, status in checked:
        url = f"https://github.com/{project(repo)}"
        if status.policy is None:
            others.append(f"[{repo.name}]({url}/actions) — {'検査なし' if ja else 'No check'}")
        elif status.policy[0] != "success":
            state, run_id = status.policy
            others.append(f"[{repo.name}]({url}/actions/runs/{run_id}) {STATES[state][int(ja)]}")
    total, good = len(checked), len(checked) - len(others)
    if ja:
        if not others:
            return f"AI 方針の検査：{total} リポジトリすべて {passed}"
        return f"AI 方針の検査：{total} リポジトリ中 {good} 件が {passed}。合格以外：{'、'.join(others)}"
    if not others:
        return f"AI policy check: all {total} repositories {passed}"
    return f"AI policy check: {good} of {total} repositories {passed}. Others: {', '.join(others)}"


def render(text: str, repos: list[Repo], data: dict[str, Status | None], ja: bool, now: str) -> str:
    if text.count(START) != 1 or text.count(END) != 1 or text.index(START) > text.index(END):
        raise ValueError("README の自動更新範囲が不正です")
    before, old = text.split(START)
    old, after = old.split(END)
    fresh = [s for s in data.values() if s is not None and s.issues is not None]
    total = sum(s.issues for s in fresh)
    bugs = sum(s.bugs for s in fresh)
    if ja:
        summary = f"{len(fresh)} リポジトリで未解決の Issue **{total} 件**（うち Bug **{bugs} 件**）"
        header = "| リポジトリ | 未解決 | Bug | 最新 SHA | 更新日 (UTC) | 公開版 | CI | Nightly | 基準版との差 |"
        warning = "⚠️ 取得できなかった行は前回値または ? を表示し、集計から除外しています。"
        stamp = "最終更新"
    else:
        summary = f"**{total} open issues** across {len(fresh)} repositories, including **{bugs} bugs**"
        header = "| Repository | Open | Bugs | Latest SHA | Updated (UTC) | Release | CI | Nightly | vs. baseline |"
        warning = "⚠️ Unavailable rows show previous values or ? and are excluded from the totals."
        stamp = "Last change"
    lines = [summary, ""]
    policy = policy_summary(repos, data, ja)
    if policy:
        lines.extend([policy, ""])
    if None in data.values():
        lines.extend([warning, ""])
    lines.extend([header, "|---|---:|---:|---|---|---|---|---|---:|"])
    lines.extend(row(r, data[r.name], ja, old) for r in repos)
    body = "\n".join(lines)
    # 実行時刻だけが変わっても更新しない。
    if old.strip().partition("\n\n")[2] == body:
        return text
    return f"{before}{START}\n{stamp} {now} UTC\n\n{body}\n{END}{after}"


def update(root: Path) -> int:
    repos = list(load_manifest(root / "manifest.toml").repos.values())
    locked = (load_lock(root / "manifest.lock.json") or {}).get("repos", {})
    data = {}
    for repo in repos:
        project(repo)
        try:
            data[repo.name] = collect(repo, locked.get(repo.name, {}).get("commit"))
        except (KeyError, TypeError, ValueError, subprocess.SubprocessError) as exc:
            # 外部レスポンスの本文や認証情報をログに含めない。
            print(f"::warning::{repo.name}: {type(exc).__name__}", file=sys.stderr)
            data[repo.name] = None
    if not any(data.values()):
        print("全件の取得に失敗したため README を維持します", file=sys.stderr)
        return exitcodes.NODE_ERROR
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    changes = {}
    for ja, name in ((False, "README.md"), (True, "README.ja.md")):
        path = root / name
        text = path.read_text(encoding="utf-8")
        new = render(text, repos, data, ja, now)
        if new != text:
            changes[path] = new
    for path, text in changes.items():
        path.write_text(text, encoding="utf-8")
    print(f"取得成功 {sum(s is not None for s in data.values())}/{len(repos)}、README 更新 {len(changes)} 件")
    return exitcodes.OK


if __name__ == "__main__":
    try:
        sys.exit(update(ROOT))
    except (OSError, ValueError, exitcodes.KirimaError) as error:
        print(f"状況表を更新できません: {error}", file=sys.stderr)
        sys.exit(exitcodes.INTERNAL_ERROR)
