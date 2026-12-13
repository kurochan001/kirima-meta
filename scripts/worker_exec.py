#!/usr/bin/env python3
"""ノード側の決定論的ランナー（SPEC.md 10.2）。

dispatch.py から呼ばれ、次の順に処理する:
  1. worktree の作成
  2. 依存の準備と、エージェント設定ファイルの確認（SPEC.md 5.6）
  3. Adapter の起動（backend = "none" では省略）
  4. 結果の正規化とガードレールの事後検査（SPEC.md 7.2）
  5. acceptance コマンドの実行
  6. コミットと同期（読み取り専用では省略）
  7. Result Report の出力（SPEC.md 9.8）

現在は local で mode = "review" / "docs-check"（claude / codex）を受け付ける。
最上位で例外を捕捉し、必ず Result Report を書いてから終了する（SPEC.md 10.3）。
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
import traceback
from pathlib import Path
from typing import Any

if sys.version_info < (3, 11):
    sys.stderr.write("worker_exec.py には Python 3.11 以上が必要です\n")
    sys.exit(50)

import argparse  # noqa: E402
import json  # noqa: E402
import shutil  # noqa: E402
import string  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from pathlib import Path  # noqa: E402
from typing import Any  # noqa: E402

if sys.version_info < (3, 11):
    sys.stderr.write("worker_exec.py には Python 3.11 以上が必要です\n")
    sys.exit(50)

SCRIPTS_DIR = Path(__file__).resolve().parent
ROOT = SCRIPTS_DIR.parent
for _p in (str(ROOT), str(SCRIPTS_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from agents.adapters import claude_code, codex  # noqa: E402
from agents.adapters.base import Outcome  # noqa: E402
from lib import exitcodes as ec  # noqa: E402
from lib import gitutil  # noqa: E402
from lib.agentcfg import build_agent_env, load_agent_config  # noqa: E402
from lib.exitcodes import KirimaError  # noqa: E402
from lib.manifest import load_manifest  # noqa: E402
from lib.nodes import Node, local_platform, load_nodes, select_local_node  # noqa: E402
from lib.packet import (  # noqa: E402
    READ_ONLY_MODES,
    Task,
    load_packet,
    sha256_file,
    worktree_path,
    write_report,
)

DEFAULT_ROOT = ROOT

# エージェント設定ファイルの許可リスト外（SPEC.md 5.6）。
# 存在したらエージェントを起動しない（Claude Code は信頼できないフォルダでも
# .claude/settings.json のフックや .mcp.json の MCP サーバーを実行する）。
UNSAFE_AGENT_CONFIGS = (
    ".claude/settings.json",
    ".claude/settings.local.json",
    ".mcp.json",
    "opencode.json",
    ".codex/",
    ".agents/",
)

# read-only で拒否されても、記録だけにしてレビューを採用するツール（SPEC.md 7.2）
TOLERATED_READ_DENIALS = frozenset({"Read", "Glob", "Grep"})


class Parser(argparse.ArgumentParser):
    """引数エラーを 2 ではなく 50 で終える（SPEC.md 10.3）。"""

    def error(self, message: str) -> None:  # type: ignore[override]
        self.print_usage(sys.stderr)
        self.exit(ec.INTERNAL_ERROR, f"{self.prog}: エラー: {message}\n")


def build_parser() -> Parser:
    p = Parser(prog="worker_exec.py", description="ノード側ランナー（review / docs-check）")
    p.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="kirima-meta のルート")
    p.add_argument("--node", help="実行する local ノード名（dispatch の選択を引き継ぐ）")
    p.add_argument("--packet", type=Path, required=True, help="Task Packet のパス")
    p.add_argument("--report", type=Path, required=True, help="Result Report の出力先")
    p.add_argument("--log", type=Path, help="エージェントの生ログの出力先")
    p.add_argument("--attempt", type=int, default=1, help="試行回数（Result Report に記録する）")
    p.add_argument("--claude-bin", default="claude", help="claude CLI のパス（既定: PATH から探す）")
    p.add_argument("--codex-bin", default=codex.COMMAND, help="codex CLI のパス（既定: PATH から探す）")
    p.add_argument("--keep-worktree", action="store_true", help="終了後も worktree を残す（調査用）")
    return p


# ---------------------------------------------------------------------------
# 事前準備
# ---------------------------------------------------------------------------

def select_node(nodes: dict[str, Node], task: Task, node_arg: str | None) -> Node:
    """Task Packet の [placement] に従ってノードを選ぶ。Phase 1 は local のみ。"""
    name = node_arg or task.node
    if name == "auto":
        node = select_local_node(nodes, None)
    else:
        node = nodes.get(name)
        if node is None:
            raise KirimaError(f"nodes.toml にノード {name} がありません", ec.INTERNAL_ERROR)
        los, larch = local_platform()
        if node.transport != "local" or (node.os, node.arch) != (los, larch):
            raise KirimaError(
                f"Phase 1 はこのマシン（{los}-{larch}）の local ノードだけ実行できます: {name}",
                ec.NODE_ERROR,
            )
    missing = [c for c in task.requires if c not in node.capabilities]
    if missing:
        raise KirimaError(
            f"ノード {node.name} に必要な capability がありません: {', '.join(missing)}",
            ec.NODE_ERROR,
        )
    if task.backend != "none" and task.backend not in node.available_backends:
        raise KirimaError(
            f"ノード {node.name} は backend {task.backend} を使っていません", ec.NODE_ERROR
        )
    return node


def resolve_base(repo_path: Path, base_ref: str) -> str:
    """base_ref を基準 clone 内で解決する。"""
    sha = gitutil.resolve(repo_path, base_ref)
    if sha:
        return sha
    sha = gitutil.resolve(repo_path, f"refs/remotes/origin/{base_ref}")
    if sha:
        return sha
    raise KirimaError(
        f"{repo_path.name}: base_ref {base_ref} を解決できません", ec.CHECK_FAILED
    )


def ensure_worktree_absent(wt: Path) -> None:
    if wt.exists() or wt.is_symlink():
        # 他の実行中の worktree や、人間が残した調査用データを削除しない。
        raise KirimaError(f"worktree が既に存在します: {wt}", ec.POLICY_VIOLATION)


def create_worktree(repo_path: Path, wt: Path, base_sha: str) -> None:
    ensure_worktree_absent(wt)
    wt.parent.mkdir(parents=True, exist_ok=True)
    try:
        gitutil.git(["worktree", "add", "--detach", str(wt), base_sha], cwd=repo_path, timeout=600)
    except KirimaError as e:
        raise KirimaError(f"worktree の作成に失敗しました: {e}", ec.NODE_ERROR) from None


def remove_worktree(repo_path: Path, wt: Path) -> str | None:
    """worktree を削除する。失敗したら理由を返す（残す）。"""
    try:
        gitutil.git(["worktree", "remove", "--force", str(wt)], cwd=repo_path, timeout=300)
        gitutil.git(["worktree", "prune"], cwd=repo_path, timeout=60)
        return None
    except KirimaError as e:
        return str(e)


def find_unsafe_agent_configs(wt: Path) -> list[str]:
    """エージェント設定ファイルの許可リスト外を探す（SPEC.md 5.6）。"""
    found: list[str] = []
    for rel in UNSAFE_AGENT_CONFIGS:
        p = wt / rel
        if rel.endswith("/"):
            if p.is_dir():
                found.append(rel)
        elif p.exists():
            found.append(rel)
    return found


def check_contract(root: Path, task: Task) -> None:
    """contract.md と承認記録のハッシュ照合（SPEC.md 7.2、9.9）。"""
    if not task.contract_sha256:
        return
    contract = root / task.contract_doc if task.contract_doc else None
    if contract is None or not contract.is_file():
        raise KirimaError(f"contract.md がありません: {task.contract_doc}", ec.POLICY_VIOLATION)
    current = sha256_file(contract)
    if current != task.contract_sha256:
        raise KirimaError(
            f"contract.md のハッシュが Task Packet と違います（承認後の改変？）", ec.POLICY_VIOLATION
        )
    approval_path = root / "runs" / task.run_id / "approval.json"
    if not approval_path.is_file():
        raise KirimaError(f"承認記録がありません: {approval_path}", ec.POLICY_VIOLATION)
    approval = json.loads(approval_path.read_text(encoding="utf-8"))
    if approval.get("contract_sha256") != task.contract_sha256:
        raise KirimaError("承認記録のハッシュが Task Packet と違います", ec.POLICY_VIOLATION)


# ---------------------------------------------------------------------------
# エージェントの起動
# ---------------------------------------------------------------------------

def evidence_dir(root: Path, task: Task, node: Node) -> Path | None:
    """このタスクの根拠データのディレクトリ。なければ None。"""
    path = root / "runs" / task.run_id / "evidence" / task.target_repo / node.platform
    return path if path.is_dir() else None


def build_prompt(root: Path, task: Task, node: Node, wt: Path, base_sha: str) -> str:
    """レビュー用プロンプトを作る（SPEC.md 9.6 の [objective] と [guidance]）。

    チェックリストは worktree の外にあり、claude の read-only では読めないため、
    本文をプロンプトに埋め込む（reviews/ 全体を読めるようにすると reviews/private/ まで見える）。
    """
    template = (root / "agents" / "prompts" / "worker-review.md").read_text(encoding="utf-8")
    checklist = "reviews/code-checklist.md" if task.mode == "review" else "reviews/docs-checklist.md"
    try:
        checklist_text = (root / checklist).read_text(encoding="utf-8").strip()
    except OSError as e:
        raise KirimaError(f"チェックリストを読めません: {checklist}: {e}", ec.INTERNAL_ERROR) from None
    # プロンプトの「## チェックリスト」の下に入れるため、見出しを 2 段下げる
    checklist_text = "\n".join(
        "##" + line if line.startswith("#") else line for line in checklist_text.splitlines()
    )
    evidence = evidence_dir(root, task, node)
    notes = "\n".join(f"- {n}" for n in task.notes) or "- （特記なし）"
    read_only_tools = (
        "シェルではファイルの探索・検索・閲覧に必要な読み取り専用コマンドだけを使います。"
        if task.backend == "codex"
        else "使えるツールは Read / Glob / Grep だけです。"
    )
    prompt = string.Template(template).substitute(
        mode=task.mode,
        repo=task.target_repo,
        run_id=task.run_id,
        task_id=task.task_id,
        base_ref=task.base_ref,
        head_sha=base_sha,
        objective=task.summary,
        checklist_name=checklist,
        checklist=checklist_text,
        evidence_dir=str(evidence) if evidence is not None else "（なし）",
        notes=notes,
        read_only_tools=read_only_tools,
    )
    return prompt


def run_agent(
    task: Task,
    wt: Path,
    prompt: str,
    cfg: dict[str, Any],
    agent_bin: str,
    log: Path | None,
    evidence: Path | None = None,
) -> Outcome:
    """読み取り専用のエージェントを起動し、結果を正規化する。"""
    env = build_agent_env(cfg, task.backend, os.environ)
    if task.backend == "claude":
        budget = cfg.get("limits", {}).get("claude_max_budget_usd")
        argv = claude_code.build_command(
            task.mode, prompt, claude_bin=agent_bin, model=task.model,
            max_budget_usd=float(budget) if budget is not None else None,
            add_dirs=[str(evidence)] if evidence is not None else [],
        )
        expected = set(claude_code.READ_ONLY_TOOLS)

        def parse(code: int, out: str, err: str, seconds: float) -> Outcome:
            # 提示されたツールが Read / Glob / Grep だけで、MCP がないことも確かめる（SPEC.md 7.2）
            return claude_code.parse_outcome(code, out, err, seconds, expected_tools=expected)
    elif task.backend == "codex":
        for key in ("OPENAI_API_KEY", "CODEX_API_KEY", "OPENAI_BASE_URL"):
            env.pop(key, None)
        codex.check_startup(agent_bin, wt, env)
        argv = codex.build_command(task.mode, prompt, codex_bin=agent_bin, model=task.model)
        parse = codex.parse_outcome
    else:
        raise KirimaError(
            f"読み取り専用レビューで使える backend は claude / codex です: {task.backend}",
            ec.INTERNAL_ERROR,
        )
    start = time.monotonic()
    try:
        proc = subprocess.run(
            argv,
            cwd=wt,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=task.agent_timeout_sec,
        )
    except FileNotFoundError:
        raise KirimaError(f"{agent_bin} が見つかりません", ec.NODE_ERROR) from None
    except subprocess.TimeoutExpired as e:
        stdout = (e.stdout or b"").decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        stderr = (e.stderr or b"").decode("utf-8", "replace") if isinstance(e.stderr, bytes) else (e.stderr or "")
        if log is not None:
            log.parent.mkdir(parents=True, exist_ok=True)
            log.write_text(
                f"--- timeout after {task.agent_timeout_sec}s ---\n{stdout}\n--- stderr ---\n{stderr}\n",
                encoding="utf-8",
            )
        return parse(124, stdout, stderr, time.monotonic() - start)
    duration = time.monotonic() - start
    if log is not None:
        log.parent.mkdir(parents=True, exist_ok=True)
        log.write_text(
            f"--- exit {proc.returncode} in {duration:.1f}s ---\n"
            f"--- stdout ---\n{proc.stdout}\n--- stderr ---\n{proc.stderr}\n",
            encoding="utf-8",
        )
    return parse(proc.returncode, proc.stdout, proc.stderr, duration)


# ---------------------------------------------------------------------------
# ガードレールの事後検査（SPEC.md 7.2）
# ---------------------------------------------------------------------------

def _path_matches(path: str, rule: str) -> bool:
    if rule.endswith("/"):
        return path.startswith(rule)
    return path == rule or path.startswith(rule + "/")


def path_violations(changed: list[str], allowed: list[str], forbidden: list[str]) -> list[str]:
    """変更パスが allowed_paths / forbidden_paths に反しないか調べる。"""
    violations: list[str] = []
    for p in changed:
        for rule in forbidden:
            if _path_matches(p, rule):
                violations.append(f"forbidden_paths 違反: {p}（{rule}）")
        if allowed and not any(_path_matches(p, rule) for rule in allowed):
            violations.append(f"allowed_paths 違反: {p}")
    return violations


def case_collisions(paths: list[str]) -> list[str]:
    """大文字小文字だけが違うファイル名の衝突を探す（SPEC.md 6.4）。"""
    seen: dict[str, str] = {}
    clashes: list[str] = []
    for p in paths:
        key = p.lower()
        if key in seen and seen[key] != p:
            clashes.append(f"{seen[key]} と {p}")
        else:
            seen[key] = p
    return clashes


def changed_paths(wt: Path) -> list[str]:
    """worktree の未コミット変更と未追跡ファイルの一覧。"""
    # -z でファイル名の quoting と改行の曖昧さを避ける。
    text = gitutil.git(["status", "--porcelain", "-z", "--untracked-files=all"], cwd=wt).stdout
    paths: list[str] = []
    entries = iter(text.split("\0"))
    for entry in entries:
        if not entry:
            continue
        paths.append(entry[3:])
        if "R" in entry[:2] or "C" in entry[:2]:
            paths.append(next(entries))
    return paths


# ---------------------------------------------------------------------------
# 本体
# ---------------------------------------------------------------------------

def execute(
    root: Path,
    task: Task,
    report_path: Path,
    args: argparse.Namespace,
) -> tuple[str, int]:
    """1 タスクを実行する。戻り値は (status, 終了コード)。必ず Report を書く。"""
    report: dict[str, Any] = {
        "schema_version": 2,
        "run_id": task.run_id,
        "task_id": task.task_id,
        "repo": task.target_repo,
        "node": None,
        "platform": None,
        "attempt": args.attempt,
        "status": "infra_error",
        "exit_code": ec.INTERNAL_ERROR,
        "agent": None,
        "contract_sha256": task.contract_sha256,
        "branch": None,
        "base_commit": None,
        "head_commit": None,
        "changed_files": [],
        "guardrails": {
            "allowed_paths_ok": None,
            "forbidden_paths_ok": None,
            "case_collision_ok": None,
            "read_only_ok": None,
            "contract_unchanged_ok": None,
        },
        "checks": [],
        "interface_changes": [],
        "open_issues": [],
        "notes_for_parent": "",
    }

    def finish(status: str, code: int, note: str = "") -> tuple[str, int]:
        report["status"] = status
        report["exit_code"] = code
        if note:
            report["notes_for_parent"] = (report["notes_for_parent"] + "\n" + note).strip()
        write_report(report_path, report)
        return status, code

    if task.mode not in READ_ONLY_MODES:
        return finish(
            "escalated", ec.INTERNAL_ERROR,
            f"現在実行できる mode は {' / '.join(READ_ONLY_MODES)} です: {task.mode}",
        )

    manifest = load_manifest(root / "manifest.toml")
    if task.target_repo not in manifest.repos:
        raise KirimaError(f"manifest.toml にリポジトリ {task.target_repo} がありません", ec.INTERNAL_ERROR)
    nodes = load_nodes(root / "nodes.toml")
    cfg = load_agent_config(root / "agents" / "config.toml")
    node = select_node(nodes, task, getattr(args, "node", None))
    report["node"] = node.name
    report["platform"] = node.platform

    check_contract(root, task)

    repo_path = node.workspace_root / "repos" / task.target_repo
    if not gitutil.is_repo(repo_path):
        raise KirimaError(f"基準 clone がありません: {repo_path}", ec.NODE_ERROR)
    base_sha = resolve_base(repo_path, task.base_ref)
    report["base_commit"] = base_sha
    report["head_commit"] = base_sha

    wt = worktree_path(node.workspace_root, task)
    create_worktree(repo_path, wt, base_sha)

    cleanup_error: str | None = None
    try:
        # エージェント設定ファイルの確認（SPEC.md 5.6）
        unsafe = find_unsafe_agent_configs(wt)
        if unsafe:
            return finish(
                "rejected", ec.POLICY_VIOLATION,
                "エージェント設定ファイルの許可リスト外があります（起動しませんでした）: "
                + ", ".join(unsafe),
            )

        prompt = build_prompt(root, task, node, wt, base_sha)
        agent_bin = args.codex_bin if task.backend == "codex" else args.claude_bin
        outcome = run_agent(task, wt, prompt, cfg, agent_bin, args.log,
                            evidence=evidence_dir(root, task, node))

        report["agent"] = {
            "backend": task.backend,
            "cli_version": _cli_version(agent_bin),
            "model": task.model,
            "outcome": outcome.outcome,
            "raw_status": outcome.raw_status,
            "denied_count": outcome.denied_count,
            "denied_details": outcome.denied_details,
            "duration_seconds": round(outcome.duration_seconds, 1),
            "usage": outcome.usage,
        }
        if task.mode in ("review", "docs-check") and outcome.result_text:
            report["findings"] = outcome.result_text

        # 読み取り専用の強制（SPEC.md 7.2）: 変更が 1 つでもあれば拒否
        changed = changed_paths(wt)
        report["changed_files"] = changed
        report["head_commit"] = gitutil.head(wt)
        read_only_ok = not changed and report["head_commit"] == base_sha
        report["guardrails"]["read_only_ok"] = read_only_ok
        if task.contract_sha256:
            try:
                check_contract(root, task)
            except KirimaError as e:
                report["guardrails"]["contract_unchanged_ok"] = False
                return finish("rejected", ec.POLICY_VIOLATION, str(e))
            report["guardrails"]["contract_unchanged_ok"] = True
        report["guardrails"]["allowed_paths_ok"] = not path_violations(
            changed, task.allowed_paths, []
        )
        report["guardrails"]["forbidden_paths_ok"] = not path_violations(
            changed, [], task.forbidden_paths
        )
        report["guardrails"]["case_collision_ok"] = not case_collisions(changed)

        if outcome.raw_status == "unexpected-tools":
            return finish(
                "rejected", ec.POLICY_VIOLATION,
                f"読み取り専用の境界を確認できません: {'; '.join(outcome.denied_details)}",
            )
        if outcome.outcome == "denied":
            # read-only で拒否されたのが読み取りツールだけなら、境界は守られている。
            # 記録だけ残してレビューを続ける（2026-12-13 決定、SPEC.md 7.2）
            read_denials_only = (
                task.read_only and bool(outcome.denied_tools)
                and set(outcome.denied_tools) <= TOLERATED_READ_DENIALS
            )
            if not read_denials_only:
                return finish(
                    "rejected", ec.POLICY_VIOLATION,
                    f"エージェントの操作が拒否されました: {'; '.join(outcome.denied_details)}",
                )
            report["notes_for_parent"] = (
                report["notes_for_parent"] + "\n"
                + f"読み取りの拒否が {outcome.denied_count} 件ありました（読める範囲の外。レビューは採用）: "
                + "; ".join(outcome.denied_details)
            ).strip()
        if not (read_only_ok and report["guardrails"]["case_collision_ok"]):
            problems = [v for v in path_violations(changed, task.allowed_paths, task.forbidden_paths)]
            problems += [f"大文字小文字の衝突: {c}" for c in case_collisions(changed)]
            if changed:
                problems.insert(0, f"読み取り専用モードで {len(changed)} 個の変更があります")
            if report["head_commit"] != base_sha:
                problems.insert(0, "読み取り専用モードで HEAD が変更されました")
            return finish("rejected", ec.POLICY_VIOLATION, "ガードレール違反: " + "; ".join(problems))
        if outcome.outcome == "timeout":
            return finish("timed_out", ec.TIMEOUT, "エージェントがタイムアウトしました")
        if outcome.outcome == "interrupted":
            return finish("timed_out", ec.TIMEOUT, "エージェントが中断されました")
        if outcome.outcome == "error":
            detail = "; ".join(outcome.denied_details) or "エージェントがエラーで終了しました"
            # 認証・ネットワーク系のエラーは infra_error とする
            auth_like = any(
                kw in detail.lower()
                for kw in ("auth", "login", "credential", "network", "enotfound", "econnrefused", "401", "403")
            )
            if auth_like:
                return finish("infra_error", ec.NODE_ERROR, detail)
            return finish("failed", ec.CHECK_FAILED, detail)

        # acceptance（review / docs-check ではコマンドを要求しない）
        return finish("succeeded", ec.OK)
    finally:
        if not args.keep_worktree:
            cleanup_error = remove_worktree(repo_path, wt)
            if cleanup_error:
                report["open_issues"].append(f"worktree を残しました: {cleanup_error}")
                try:
                    write_report(report_path, report)
                except KirimaError:
                    pass


def _cli_version(agent_bin: str) -> str | None:
    """エージェント CLI のバージョンを記録する（SPEC.md 4.6）。取れなければ None。"""
    try:
        proc = subprocess.run(
            [agent_bin, "--version"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=30,
        )
        return proc.stdout.strip().splitlines()[0][:200] if proc.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired, IndexError):
        return None


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.root.resolve()
    task: Task | None = None
    try:
        task = load_packet(args.packet)
        status, code = execute(root, task, args.report, args)
        print(f"[{task.task_id}] {status}")
        return code
    except KirimaError as e:
        print(f"エラー: {e}", file=sys.stderr)
        if task is not None:
            # 想定内のエラーでも Report は書く（SPEC.md 10.3）
            status = {
                ec.INTERNAL_ERROR: "escalated",
                ec.POLICY_VIOLATION: "rejected",
                ec.NODE_ERROR: "infra_error",
                ec.TIMEOUT: "timed_out",
                ec.CHECK_FAILED: "failed",
            }.get(e.code, "infra_error")
            write_report(args.report, {
                "schema_version": 2,
                "run_id": task.run_id,
                "task_id": task.task_id,
                "repo": task.target_repo,
                "node": None,
                "platform": None,
                "attempt": args.attempt,
                "status": status,
                "exit_code": e.code,
                "agent": None,
                "contract_sha256": task.contract_sha256,
                "branch": None,
                "base_commit": None,
                "head_commit": None,
                "changed_files": [],
                "guardrails": {},
                "checks": [],
                "interface_changes": [],
                "open_issues": [],
                "notes_for_parent": str(e),
            })
        return e.code
    except KeyboardInterrupt:
        print("中断しました", file=sys.stderr)
        if task is not None:
            write_report(args.report, {
                "schema_version": 2, "run_id": task.run_id, "task_id": task.task_id,
                "repo": task.target_repo, "attempt": args.attempt, "status": "timed_out", "exit_code": ec.TIMEOUT,
                "notes_for_parent": "KeyboardInterrupt",
            })
        return ec.TIMEOUT
    except Exception:
        traceback.print_exc()
        if task is not None:
            write_report(args.report, {
                "schema_version": 2, "run_id": task.run_id, "task_id": task.task_id,
                "repo": task.target_repo, "attempt": args.attempt, "status": "escalated", "exit_code": ec.INTERNAL_ERROR,
                "notes_for_parent": "想定外の例外（worker_exec の内部エラー）",
            })
        return ec.INTERNAL_ERROR


if __name__ == "__main__":
    sys.exit(main())
