#!/usr/bin/env python3
"""kirima-meta 統合管理 CLI（SPEC.md 10.1）。

実装済みのサブコマンド:
  doctor            全ノードの点検（ssh ノードにはプローブを送る）
  sync              基準 clone の一括 clone / fetch / checkout（手元のノード）
  status            lock 済み SHA と追従ブランチ最新との差、I/F バージョンの照合
  pins              各リポジトリで固定した依存先の版と lock の照合
  build             依存順の一括ビルド（手元のノード）
  lock --baseline   初回の基準を「未検証」として manifest.lock.json に記録

Phase 2 以降: verify、lock --verified-run、cleanup、ssh ノードでの sync / build
Python 3.11 以上の標準ライブラリだけで動く。
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):
    sys.stderr.write("meta.py には Python 3.11 以上が必要です\n")
    sys.exit(50)

import argparse  # noqa: E402
import base64  # noqa: E402
import json  # noqa: E402
import os  # noqa: E402
import shlex  # noqa: E402
import string  # noqa: E402
import subprocess  # noqa: E402
import time  # noqa: E402
import traceback  # noqa: E402
from dataclasses import dataclass  # noqa: E402
from datetime import datetime  # noqa: E402
from fnmatch import fnmatch  # noqa: E402
from pathlib import Path  # noqa: E402
from typing import Any  # noqa: E402

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from lib import exitcodes as ec  # noqa: E402
from lib import gitutil, pins, probe  # noqa: E402
from lib.agentcfg import backend_env_overrides, build_agent_env, load_agent_config  # noqa: E402
from lib.exitcodes import KirimaError  # noqa: E402
from lib.human import require_human_confirmation  # noqa: E402
from lib.manifest import Manifest, Repo, load_lock, load_manifest, write_lock  # noqa: E402
from lib.nodes import (  # noqa: E402
    BACKEND_COMMANDS,
    CAPABILITY_TOOLS,
    Node,
    load_nodes,
    node_command,
    node_env,
    normalize_arch,
    normalize_os,
    select_local_node,
)

DEFAULT_ROOT = SCRIPTS_DIR.parent
ORIGIN = "origin"
PROBE_TIMEOUT_SEC = 300

DEFAULT_BUILD_COMMANDS = {
    "cmake": [
        "cmake -S ${SRC} -B ${BUILD_DIR} -DCMAKE_BUILD_TYPE=Release -DCMAKE_PREFIX_PATH=${PREFIX}",
        "cmake --build ${BUILD_DIR} --parallel ${JOBS}",
    ],
    "python": ["python3 -m compileall -q ${SRC}"],
    "none": [],
}


# ---------------------------------------------------------------------------
# 共通
# ---------------------------------------------------------------------------

@dataclass
class Ctx:
    root: Path

    @property
    def manifest_path(self) -> Path:
        return self.root / "manifest.toml"

    @property
    def lock_path(self) -> Path:
        return self.root / "manifest.lock.json"

    @property
    def nodes_path(self) -> Path:
        return self.root / "nodes.toml"

    @property
    def config_path(self) -> Path:
        return self.root / "agents" / "config.toml"

    @property
    def runs_dir(self) -> Path:
        return self.root / "runs"


Finding = tuple[str, str]  # (レベル, 内容)。レベルは OK / INFO / WARN / ERROR


def short(sha: str | None) -> str:
    return sha[:10] if sha else "-"


def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def print_table(headers: list[str], rows: list[list[str]]) -> None:
    widths = [max(len(h), *(len(r[i]) for r in rows)) if rows else len(h) for i, h in enumerate(headers)]
    print("  ".join(h.ljust(w) for h, w in zip(headers, widths, strict=True)))
    print("  ".join("-" * w for w in widths))
    for row in rows:
        print("  ".join(c.ljust(w) for c, w in zip(row, widths, strict=True)))


def workspace_findings(ws: dict[str, Any]) -> list[Finding]:
    """probe.check_workspace の結果を評価する（SPEC.md 6.2）。"""
    findings: list[Finding] = []
    path = ws["path"]
    if ws.get("inside_kirima_meta"):
        findings.append(("ERROR", f"workspace_root {path} が kirima-meta の中にあります"))
    if ws.get("git_toplevel"):
        findings.append(("ERROR", f"workspace_root {path} が Git リポジトリ {ws['git_toplevel']} の中にあります"))
    for rule_file in ws.get("rule_files", []):
        findings.append(("ERROR", f"workspace_root の上位に {rule_file} があります（エージェントが読み込んでしまう）"))
    if ws.get("free_gib", 0) < ws.get("min_free_gib", 0):
        findings.append(("WARN", f"空き容量が {ws['free_gib']} GiB です（目安 {ws['min_free_gib']} GiB 以上）"))
    if not findings:
        state = "" if ws.get("exists") else "（まだ作成されていません。sync で作成します）"
        findings.append(("OK", f"workspace_root {path} の配置は条件を満たしています{state}"))
    return findings


def ensure_local_workspace(ctx: Ctx, node: Node) -> Path:
    """手元のノードの workspace_root を検査し、なければ作る。"""
    cfg = load_agent_config(ctx.config_path)
    min_free = cfg.get("doctor", {}).get("min_free_gib", 20)
    ws = probe.check_workspace(str(node.workspace_root), min_free, str(ctx.root))
    errors = [msg for level, msg in workspace_findings(ws) if level == "ERROR"]
    if errors:
        raise KirimaError(
            "workspace_root の配置が SPEC.md 6.2 の条件を満たしていません:\n  - " + "\n  - ".join(errors),
            ec.POLICY_VIOLATION,
        )
    (node.workspace_root / "repos").mkdir(parents=True, exist_ok=True)
    return node.workspace_root


def repo_path(node: Node, name: str) -> Path:
    return node.workspace_root / "repos" / name


# ---------------------------------------------------------------------------
# doctor
# ---------------------------------------------------------------------------

def run_probe(ctx: Ctx, node: Node, cfg: dict[str, Any]) -> tuple[dict[str, Any] | None, str | None, bool]:
    """ノードでプローブを実行する。戻り値は (結果, エラー文, 到達不能か)。"""
    env_for_tools: dict[str, str] = {}
    for backend in node.available_backends:
        env_for_tools.update(backend_env_overrides(cfg, backend))
    payload = {
        "workspace_root": str(node.workspace_root),
        "min_free_gib": cfg.get("doctor", {}).get("min_free_gib", 20),
        "env": env_for_tools,
        "kirima_meta_root": str(ctx.root) if node.transport == "local" else None,
    }
    encoded = base64.b64encode(json.dumps(payload).encode("utf-8")).decode("ascii")
    argv = node_command(node, ["python3", "-", encoded])
    source = (SCRIPTS_DIR / "lib" / "probe.py").read_text(encoding="utf-8")
    try:
        proc = subprocess.run(
            argv, input=source, text=True, capture_output=True,
            timeout=PROBE_TIMEOUT_SEC, env=node_env(node),
        )
    except FileNotFoundError:
        missing = "ssh" if node.transport == "ssh" else "python3"
        return None, f"{missing} が見つかりません", node.transport == "ssh"
    except subprocess.TimeoutExpired:
        return None, f"プローブが {PROBE_TIMEOUT_SEC} 秒以内に終わりませんでした", node.transport == "ssh"
    if node.transport == "ssh" and proc.returncode == 255:
        return None, f"SSH で接続できません: {proc.stderr.strip()[-300:]}", True
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip()[-300:]
        return None, f"プローブが失敗しました（python3 がない、または古い可能性）: {detail}", False
    try:
        return json.loads(proc.stdout), None, False
    except json.JSONDecodeError:
        return None, f"プローブの出力を読めません: {proc.stdout.strip()[-300:]}", False


def evaluate_probe(node: Node, result: dict[str, Any]) -> list[Finding]:
    findings: list[Finding] = []
    tools = result.get("tools", {})

    plat = result.get("platform", {})
    actual = f"{normalize_os(plat.get('system', ''))}-{normalize_arch(plat.get('machine', ''))}"
    if actual != node.platform:
        findings.append(("ERROR", f"nodes.toml では {node.platform} ですが、実際は {actual} です"))
    else:
        findings.append(("OK", f"プラットフォーム {actual}"))

    py = result.get("python", {})
    if tuple(py.get("version_info", [0])) >= (3, 11):
        findings.append(("OK", f"Python {py.get('version')}"))
    else:
        findings.append(("ERROR", f"Python {py.get('version')}（3.11 以上が必要）"))

    def tool_line(name: str) -> str:
        info = tools.get(name, {})
        return info.get("version") or info.get("path") or name

    for name, level in (("git", "ERROR"), ("cmake", "WARN")):
        if tools.get(name, {}).get("found"):
            findings.append(("OK", tool_line(name)))
        else:
            findings.append((level, f"{name} が見つかりません"))

    for backend in node.available_backends:
        command = BACKEND_COMMANDS[backend]
        info = tools.get(command, {})
        if info.get("found"):
            findings.append(("OK", f"{backend}: {tool_line(command)}"))
        else:
            findings.append(("ERROR", f"{backend}（{command}）が見つかりません（available_backends に記載あり）"))

    for cap in node.capabilities:
        if cap == "macos" and node.os != "darwin" or cap == "linux" and node.os != "linux":
            findings.append(("ERROR", f"capability {cap} が os = {node.os} と合いません"))
        tool = CAPABILITY_TOOLS.get(cap)
        if tool and not tools.get(tool, {}).get("found"):
            findings.append(("ERROR", f"capability {cap} に必要な {tool} が見つかりません"))

    if "workspace" in result:
        findings.extend(workspace_findings(result["workspace"]))

    if node.available_backends:
        findings.append(("INFO", "各 CLI の認証状態の点検は Phase 2 で実装予定です"))
    if "antigravity" in node.available_backends and node.antigravity_implement_mode == "auto":
        findings.append((
            "WARN",
            "antigravity_implement_mode = \"auto\" ですが、auto と --sandbox の実効性の点検は Phase 3 で実装予定です。"
            "それまでは accept-edits を推奨します",
        ))
    return findings


def env_strip_selftest(cfg: dict[str, Any]) -> list[Finding]:
    """エージェント起動環境から strip_env の変数が消えることを確かめる。"""
    strip = cfg.get("security", {}).get("strip_env", [])
    fake = {key: "dummy" for key in strip}
    leaked: list[str] = []
    for backend in BACKEND_COMMANDS:
        env = build_agent_env(cfg, backend, fake)
        leaked += [f"{backend}:{key}" for key in strip if key in env]
    if leaked:
        return [("ERROR", f"strip_env の変数が残っています: {', '.join(leaked)}")]
    return [("OK", f"エージェント起動環境から {len(strip)} 個の変数を外せることを確認")]


def cmd_doctor(ctx: Ctx, args: argparse.Namespace) -> int:
    nodes = load_nodes(ctx.nodes_path)
    cfg = load_agent_config(ctx.config_path)
    load_manifest(ctx.manifest_path)  # 設定の構文確認を兼ねる
    if args.node and args.node not in nodes:
        raise KirimaError(f"nodes.toml にノード {args.node} がありません", ec.INTERNAL_ERROR)
    targets = [nodes[args.node]] if args.node else list(nodes.values())

    record: dict[str, Any] = {"checked_at": now_iso(), "nodes": {}}
    code = ec.OK
    common = env_strip_selftest(cfg)
    record["common"] = common
    for node in targets:
        result, error, unreachable = run_probe(ctx, node, cfg)
        if error:
            findings: list[Finding] = [("ERROR", error)]
            code = ec.worst(code, ec.NODE_ERROR if unreachable else ec.CHECK_FAILED)
        else:
            findings = evaluate_probe(node, result or {})
        if any(level == "ERROR" for level, _ in findings):
            code = ec.worst(code, ec.CHECK_FAILED)
        record["nodes"][node.name] = {"platform": node.platform, "transport": node.transport,
                                      "findings": findings, "probe": result}
    if any(level == "ERROR" for level, _ in common):
        code = ec.worst(code, ec.CHECK_FAILED)

    out_dir = ctx.runs_dir / "doctor"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{datetime.now().strftime('%Y%m%d-%H%M%S')}.json"
    out_path.write_text(json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if args.json:
        print(json.dumps(record, ensure_ascii=False, indent=2))
    else:
        for name, data in record["nodes"].items():
            print(f"== {name}（{data['platform']}、{data['transport']}）==")
            for level, msg in data["findings"]:
                print(f"  {level:<5} {msg}")
        print("== 共通 ==")
        for level, msg in common:
            print(f"  {level:<5} {msg}")
        print(f"\n結果: {ec.NAMES[code]}（記録: {out_path.relative_to(ctx.root)}）")
    return code


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------

def parse_ref_overrides(items: list[str] | None, manifest: Manifest) -> dict[str, str]:
    overrides: dict[str, str] = {}
    for item in items or []:
        name, sep, ref = item.partition("=")
        if not sep or not name or not ref:
            raise KirimaError(f"--ref は「リポジトリ名=参照」で指定してください: {item}", ec.INTERNAL_ERROR)
        if name not in manifest.repos:
            raise KirimaError(f"--ref のリポジトリ {name} は manifest.toml にありません", ec.INTERNAL_ERROR)
        overrides[name] = ref
    return overrides


def sync_one(repo: Repo, path: Path, args: argparse.Namespace,
             lock: dict[str, Any] | None, ref_override: str | None) -> str:
    if not gitutil.is_repo(path):
        if path.exists() and any(path.iterdir()):
            raise KirimaError(f"{path} は Git リポジトリではない空でないディレクトリです", ec.POLICY_VIOLATION)
        try:
            gitutil.git(["clone", "--quiet", repo.url, str(path)], timeout=3600)
        except KirimaError as e:
            raise KirimaError(f"clone に失敗しました: {e}", ec.NODE_ERROR) from None
    else:
        url = gitutil.remote_url(path, ORIGIN)
        if url != repo.url:
            raise KirimaError(f"origin の URL（{url}）が manifest.toml と違います", ec.POLICY_VIOLATION)
        if gitutil.is_dirty(path):
            raise KirimaError("基準 clone に未コミットの変更があります（基準 clone は手で編集しない）",
                              ec.POLICY_VIOLATION)
        try:
            gitutil.git(["fetch", "--quiet", "--prune", "--tags", ORIGIN], cwd=path, timeout=3600)
        except KirimaError as e:
            raise KirimaError(f"fetch に失敗しました: {e}", ec.NODE_ERROR) from None

    if repo.upstream_url:
        current = gitutil.remote_url(path, "upstream")
        if current is None:
            gitutil.git(["remote", "add", "upstream", repo.upstream_url], cwd=path)
        elif current != repo.upstream_url:
            gitutil.git(["remote", "set-url", "upstream", repo.upstream_url], cwd=path)
        if args.fetch_upstream:
            try:
                gitutil.git(["fetch", "--quiet", "--no-tags", "upstream"], cwd=path, timeout=3600)
            except KirimaError as e:
                raise KirimaError(f"upstream の fetch に失敗しました: {e}", ec.NODE_ERROR) from None

    if ref_override:
        target = gitutil.resolve(path, ref_override)
        if target is None:
            raise KirimaError(f"--ref の {ref_override} が見つかりません", ec.CHECK_FAILED)
        label = f"--ref {ref_override}"
    elif args.locked:
        entry = (lock or {}).get("repos", {}).get(repo.name)
        if not entry:
            raise KirimaError("manifest.lock.json にこのリポジトリの記録がありません", ec.CHECK_FAILED)
        target = entry["commit"]
        if gitutil.resolve(path, target) is None:
            raise KirimaError(f"固定コミット {short(target)} を取得できません", ec.CHECK_FAILED)
        label = "locked"
        if entry.get("tag"):
            tagged = gitutil.resolve(path, f"refs/tags/{entry['tag']}")
            label += f" {entry['tag']}" if tagged == target else f"（警告: タグ {entry['tag']} が別のコミットを指しています）"
    else:
        target = gitutil.resolve(path, f"refs/remotes/{ORIGIN}/{repo.branch}")
        if target is None:
            raise KirimaError(f"{ORIGIN}/{repo.branch} がありません", ec.CHECK_FAILED)
        label = f"latest {ORIGIN}/{repo.branch}"

    gitutil.git(["checkout", "--quiet", "--detach", target], cwd=path)
    return f"{short(target)}  {label}"


def cmd_sync(ctx: Ctx, args: argparse.Namespace) -> int:
    manifest = load_manifest(ctx.manifest_path)
    node = select_local_node(load_nodes(ctx.nodes_path), args.node)
    lock = load_lock(ctx.lock_path)
    if args.locked and lock is None:
        raise KirimaError(
            "manifest.lock.json がありません。初回は --latest で同期し、"
            "meta.py lock --baseline で基準を記録してください",
            ec.CHECK_FAILED,
        )
    overrides = parse_ref_overrides(args.ref, manifest)
    ensure_local_workspace(ctx, node)

    code = ec.OK
    rows: list[list[str]] = []
    for name in manifest.select(args.repo):
        try:
            detail = sync_one(manifest.repos[name], repo_path(node, name), args, lock, overrides.get(name))
            rows.append([name, "OK", detail])
        except KirimaError as e:
            code = ec.worst(code, e.code)
            rows.append([name, "NG", str(e)])
    print(f"ノード {node.name}（{node.platform}）: {node.workspace_root / 'repos'}")
    print_table(["repo", "result", "detail"], rows)
    return code


# ---------------------------------------------------------------------------
# status
# ---------------------------------------------------------------------------

def cmd_status(ctx: Ctx, args: argparse.Namespace) -> int:
    manifest = load_manifest(ctx.manifest_path)
    node = select_local_node(load_nodes(ctx.nodes_path), args.node)
    lock = load_lock(ctx.lock_path)
    lock_repos = (lock or {}).get("repos", {})

    code = ec.OK
    repos: list[dict[str, Any]] = []
    for name in manifest.build_order():
        repo = manifest.repos[name]
        path = repo_path(node, name)
        info: dict[str, Any] = {"repo": name, "branch": repo.branch, "cloned": gitutil.is_repo(path),
                                "lock": lock_repos.get(name, {}).get("commit")}
        if info["cloned"]:
            if args.fetch:
                try:
                    gitutil.git(["fetch", "--quiet", "--prune", "--tags", ORIGIN], cwd=path, timeout=3600)
                except KirimaError as e:
                    info["fetch_error"] = str(e)
                    code = ec.worst(code, ec.TIMEOUT if e.code == ec.TIMEOUT else ec.NODE_ERROR)
            head = gitutil.head(path)
            tip = gitutil.resolve(path, f"refs/remotes/{ORIGIN}/{repo.branch}")
            locked = info["lock"]
            unverified = None
            if locked and tip and gitutil.resolve(path, locked):
                unverified = gitutil.count_between(path, locked, tip)
            if gitutil.is_dirty(path):
                state = "dirty"
            elif locked and head == locked:
                state = "locked"
            elif tip and head == tip:
                state = "latest"
            else:
                state = "other"
            info.update(head=head, tip=tip, unverified=unverified, state=state)
        repos.append(info)

    problems = manifest.interface_problems()
    report = {
        "node": node.name,
        "lock": None if lock is None else {k: lock.get(k) for k in
                                           ("suite_version", "locked_at", "baseline", "verified_by_run")},
        "repos": repos,
        "interface_problems": problems,
    }
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        if lock is None:
            print("lock: manifest.lock.json はまだありません")
        else:
            kind = "未検証の基準（baseline）" if lock.get("baseline") else f"検証済み（{lock.get('verified_by_run')}）"
            print(f"lock: {lock.get('suite_version')}  {lock.get('locked_at')}  {kind}")
        rows = []
        for r in repos:
            if not r["cloned"]:
                rows.append([r["repo"], "-", short(r["lock"]), "-", "-", "未 clone"])
                continue
            unverified = "?" if r["unverified"] is None else str(r["unverified"])
            state = r["state"] + ("（fetch 失敗）" if r.get("fetch_error") else "")
            rows.append([r["repo"], short(r["head"]), short(r["lock"]), short(r["tip"]), unverified, state])
        print_table(["repo", "HEAD", "lock", "branch tip", "unverified", "state"], rows)
        print("\nI/F バージョン: " + ("整合" if not problems else "不一致あり"))
        for p in problems:
            print(f"  - {p}")
    return ec.worst(code, ec.CHECK_FAILED if problems else ec.OK)


# ---------------------------------------------------------------------------
# pins
# ---------------------------------------------------------------------------

def cmd_pins(ctx: Ctx, args: argparse.Namespace) -> int:
    manifest = load_manifest(ctx.manifest_path)
    node = select_local_node(load_nodes(ctx.nodes_path), args.node)
    lock = load_lock(ctx.lock_path) or {}
    entries, errors = pins.collect(node.workspace_root / "repos", manifest.select(args.repo),
                                   set(manifest.repos), lock.get("repos", {}))
    if args.json:
        print(json.dumps({"node": node.name, "suite_version": lock.get("suite_version"),
                          "pins": entries, "errors": errors}, ensure_ascii=False, indent=2))
    else:
        print(f"lock: {lock.get('suite_version') or '未記録'}")
        rows = [[p["repo"], p["source"], p["target"],
                 "-" if p["ref"] == p["commit"] else p["ref"],
                 short(p["commit"]), short(p["lock"]), p["status"]] for p in entries]
        print_table(["repo", "source", "target", "tag/branch", "commit", "lock", "status"], rows)
        if any(p["status"] != "match" for p in entries):
            print("警告: lock と異なる版、または一致を確認できない参照があります。")
        if not entries and not errors:
            print("指定したリポジトリに検査対象のファイルはありません。")
        for error in errors:
            print(f"エラー: {error}", file=sys.stderr)
    return ec.CHECK_FAILED if errors else ec.OK


# ---------------------------------------------------------------------------
# build
# ---------------------------------------------------------------------------

def expand_command(template: str, values: dict[str, str]) -> list[str]:
    """プレースホルダを展開する。先に分割してから展開するので、空白を含むパスも 1 引数のまま。"""
    argv: list[str] = []
    for token in shlex.split(template):
        try:
            argv.append(string.Template(token).substitute(values))
        except KeyError as e:
            raise KirimaError(f"未知のプレースホルダ ${{{e.args[0]}}}: {template}", ec.INTERNAL_ERROR) from None
        except ValueError:
            raise KirimaError(f"プレースホルダの書き方が不正です: {template}", ec.INTERNAL_ERROR) from None
    return argv


def build_plan(repo: Repo, node: Node, jobs: int) -> list[list[str]]:
    values = {
        "SRC": str(repo_path(node, repo.name)),
        "BUILD_DIR": str(node.workspace_root / "build" / node.platform / repo.name),
        "PREFIX": str(node.workspace_root / "prefix" / "base" / node.platform),
        "PLATFORM": node.platform,
        "JOBS": str(jobs),
    }
    templates = repo.build_commands or DEFAULT_BUILD_COMMANDS[repo.build]
    return [expand_command(t, values) for t in templates]


def cmd_build(ctx: Ctx, args: argparse.Namespace) -> int:
    manifest = load_manifest(ctx.manifest_path)
    node = select_local_node(load_nodes(ctx.nodes_path), args.node)
    jobs = args.jobs or os.cpu_count() or 1
    names = manifest.select(args.repo)

    plans = {name: build_plan(manifest.repos[name], node, jobs) for name in names}
    if args.dry_run:
        for name in names:
            print(f"== {name}")
            if not plans[name]:
                print("  （ビルドなし）")
            for argv in plans[name]:
                print("  " + shlex.join(argv))
        return ec.OK

    ensure_local_workspace(ctx, node)
    missing = [name for name in names if plans[name] and not gitutil.is_repo(repo_path(node, name))]
    if missing:
        raise KirimaError(f"clone されていません（先に sync を実行）: {', '.join(missing)}", ec.CHECK_FAILED)

    rows: list[list[str]] = []
    code = ec.OK
    for name in names:
        if not plans[name]:
            rows.append([name, "skip", "build = none"])
            continue
        if code != ec.OK and not args.keep_going:
            rows.append([name, "skip", "前のリポジトリが失敗"])
            continue
        start = time.monotonic()
        result = "OK"
        for argv in plans[name]:
            print(f"[{name}] $ {shlex.join(argv)}", flush=True)
            try:
                proc = subprocess.run(argv, cwd=repo_path(node, name), env=node_env(node))
            except FileNotFoundError:
                result = f"{argv[0]} が見つかりません"
                break
            if proc.returncode != 0:
                result = f"終了コード {proc.returncode}"
                break
        elapsed = f"{time.monotonic() - start:.1f}s"
        if result != "OK":
            code = ec.CHECK_FAILED
        rows.append([name, "OK" if result == "OK" else "NG", f"{elapsed}  {result}"])
    print()
    print_table(["repo", "result", "detail"], rows)
    return code


# ---------------------------------------------------------------------------
# lock
# ---------------------------------------------------------------------------

def collect_baseline(manifest: Manifest, node: Node) -> tuple[dict[str, dict[str, str]], list[str], list[str]]:
    entries: dict[str, dict[str, str]] = {}
    problems: list[str] = []
    notes: list[str] = []
    for name in manifest.build_order():
        repo = manifest.repos[name]
        path = repo_path(node, name)
        if not gitutil.is_repo(path):
            problems.append(f"{name}: clone されていません")
            continue
        if gitutil.is_dirty(path):
            problems.append(f"{name}: 基準 clone に未コミットの変更があります")
            continue
        head = gitutil.head(path)
        entry = {"commit": head}
        if repo.pin == "tag":
            tags = sorted(t for t in gitutil.tags_pointing_at(path, head) if fnmatch(t, repo.tag_pattern or ""))
            if not tags:
                problems.append(
                    f"{name}: HEAD（{short(head)}）に {repo.tag_pattern} に合うタグがありません。"
                    f"meta.py sync --latest --ref {name}=<タグ> でタグに合わせてください"
                )
                continue
            if len(tags) > 1:
                notes.append(f"{name}: 合うタグが複数あります（{', '.join(tags)}）。{tags[-1]} を記録します")
            entry["tag"] = tags[-1]
        entries[name] = entry
    return entries, problems, notes


def cmd_lock(ctx: Ctx, args: argparse.Namespace) -> int:
    manifest = load_manifest(ctx.manifest_path)
    node = select_local_node(load_nodes(ctx.nodes_path), args.node)
    existing = load_lock(ctx.lock_path)
    if existing is not None and not existing.get("baseline"):
        raise KirimaError("検証済みの manifest.lock.json があるため、--baseline では上書きしません", ec.POLICY_VIOLATION)

    entries, problems, notes = collect_baseline(manifest, node)
    if problems:
        raise KirimaError("lock できません:\n  - " + "\n  - ".join(problems), ec.CHECK_FAILED)
    print_table(["repo", "commit", "tag"], [[n, e["commit"], e.get("tag", "")] for n, e in entries.items()])
    for note in notes:
        print(f"注意: {note}")
    print(f"\nスイートバージョン {args.suite_version} として、未検証の基準（baseline）を記録します。")
    require_human_confirmation(args.suite_version, "lock")

    data = {
        "schema_version": 1,
        "suite_version": args.suite_version,
        "locked_at": now_iso(),
        "baseline": True,
        "verified_by_run": None,
        "verified_platforms": [],
        "repos": entries,
    }
    write_lock(ctx.lock_path, data)
    branch = f"lock/{args.suite_version}"
    print(f"\n{ctx.lock_path.name} を書きました。次の手順で PR にしてください:")
    print(f"  git switch -c {branch}")
    print(f"  git add {ctx.lock_path.name}")
    print(f"  git commit -m \"Lock baseline {args.suite_version}\"")
    print(f"  git push -u origin {branch}")
    return ec.OK


# ---------------------------------------------------------------------------
# 引数
# ---------------------------------------------------------------------------

class Parser(argparse.ArgumentParser):
    """引数エラーを 2 ではなく 50 で終える（SPEC.md 10.3）。"""

    def error(self, message: str) -> None:  # type: ignore[override]
        self.print_usage(sys.stderr)
        self.exit(ec.INTERNAL_ERROR, f"{self.prog}: エラー: {message}\n")


def build_parser() -> Parser:
    p = Parser(prog="meta.py", description="kirima-meta 統合管理 CLI")
    p.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="kirima-meta のルート（既定: このスクリプトの親）")
    sub = p.add_subparsers(dest="cmd", required=True, metavar="<command>")

    d = sub.add_parser("doctor", help="全ノードを点検する")
    d.add_argument("--node", help="点検するノード（既定: 全ノード）")
    d.add_argument("--json", action="store_true", help="結果を JSON で表示する")

    s = sub.add_parser("sync", help="基準 clone を同期する（手元のノード）")
    mode = s.add_mutually_exclusive_group(required=True)
    mode.add_argument("--locked", action="store_true", help="manifest.lock.json の SHA に合わせる")
    mode.add_argument("--latest", action="store_true", help="各リポジトリの追従ブランチ最新に合わせる")
    s.add_argument("--node", help="ノード名（このマシンと同じプラットフォームであること）")
    s.add_argument("--repo", action="append", help="対象リポジトリ（複数指定可、既定: 全部）")
    s.add_argument("--ref", action="append", metavar="REPO=REF", help="特定リポジトリの参照（タグ・ブランチ・SHA）を指定する")
    s.add_argument("--fetch-upstream", action="store_true", help="upstream_url のあるリポジトリで upstream も fetch する")

    st = sub.add_parser("status", help="lock との差と I/F バージョンの整合を表示する")
    st.add_argument("--node", help="ノード名")
    st.add_argument("--fetch", action="store_true", help="表示の前に origin を fetch する")
    st.add_argument("--json", action="store_true", help="結果を JSON で表示する")

    pn = sub.add_parser("pins", help="管理対象の依存先の固定版と lock を照合する")
    pn.add_argument("--node", help="ノード名")
    pn.add_argument("--repo", action="append", help="版を固定する側のリポジトリ（複数指定可）")
    pn.add_argument("--json", action="store_true", help="結果を JSON で表示する")

    b = sub.add_parser("build", help="依存順に一括ビルドする（手元のノード）")
    b.add_argument("--node", help="ノード名")
    b.add_argument("--repo", action="append", help="対象リポジトリ（複数指定可、既定: 全部）")
    b.add_argument("--jobs", type=int, help="並列ビルド数（既定: CPU 数）")
    b.add_argument("--dry-run", action="store_true", help="実行するコマンドを表示するだけ")
    b.add_argument("--keep-going", action="store_true", help="失敗しても残りのリポジトリをビルドする")

    lk = sub.add_parser("lock", help="manifest.lock.json を書く（Phase 1 は --baseline のみ）")
    lk.add_argument("--baseline", action="store_true", required=True, help="現在の HEAD を未検証の基準として記録する")
    lk.add_argument("--suite-version", required=True, help="スイートバージョン（例: 2026.12.0）")
    lk.add_argument("--node", help="ノード名")
    return p


HANDLERS = {
    "doctor": cmd_doctor,
    "sync": cmd_sync,
    "status": cmd_status,
    "pins": cmd_pins,
    "build": cmd_build,
    "lock": cmd_lock,
}


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    ctx = Ctx(args.root.resolve())
    try:
        return HANDLERS[args.cmd](ctx, args)
    except KirimaError as e:
        print(f"エラー: {e}", file=sys.stderr)
        return e.code
    except KeyboardInterrupt:
        print("中断しました", file=sys.stderr)
        return ec.TIMEOUT
    except Exception:
        traceback.print_exc()
        return ec.INTERNAL_ERROR


if __name__ == "__main__":
    sys.exit(main())
