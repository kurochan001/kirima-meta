"""Task Packet（SPEC.md 9.6）の読み込み・検証と、Result Report（9.8）の書き出し。

Task Packet は runs/<run_id>/tasks/<task_id>.toml に 1 タスク 1 ファイルで置く。
run_id / task_id はパスとブランチ名に使うため、英数字・ピリオド・アンダースコア・ハイフンに限定する。
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import string
import tempfile
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .exitcodes import INTERNAL_ERROR, KirimaError

# パスやブランチ名に使える安全な識別子
_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}\Z")
_SHA256_RE = re.compile(r"[0-9a-f]{64}\Z")

VALID_MODES = ("implement", "review", "docs-check", "verify")
VALID_PERMISSIONS = ("edit-worktree", "read-only")
VALID_BACKENDS = ("claude", "codex", "opencode", "antigravity", "none")
VALID_ARTIFACT_SYNC = ("git-branch", "patch-relay")
# Phase 1 で worker_exec が受け付ける mode（SPEC.md 12 章）
PHASE1_MODES = ("review", "docs-check")
READ_ONLY_MODES = ("review", "docs-check")


def _err(path: Path, message: str) -> KirimaError:
    return KirimaError(f"{path}: {message}", INTERNAL_ERROR)


def _require_id(path: Path, where: str, value: Any) -> str:
    if not isinstance(value, str) or not _ID_RE.fullmatch(value):
        raise _err(
            path,
            f"{where} は英数字・ピリオド・アンダースコア・ハイフンの識別子です: {value!r}",
        )
    return value


def _str_list(path: Path, where: str, value: Any) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(v, str) and v for v in value):
        raise _err(path, f"{where} は空でない文字列の配列です")
    return list(value)


@dataclass
class Task:
    path: Path
    run_id: str
    task_id: str
    target_repo: str
    base_ref: str
    work_branch: str
    depends_on_tasks: list[str] = field(default_factory=list)
    artifact_sync: str = "git-branch"
    node: str = "auto"
    requires: list[str] = field(default_factory=list)
    exclusive: bool = False
    backend: str = "claude"
    model: str = "default"
    mode: str = "review"
    permission: str = "read-only"
    agent_timeout_sec: int = 900
    max_attempts: int = 1
    summary: str = ""
    contract_doc: str | None = None
    contract_sha256: str | None = None
    dependency_overrides: dict[str, str] = field(default_factory=dict)
    network: bool = False
    allowed_paths: list[str] = field(default_factory=list)
    forbidden_paths: list[str] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    acceptance_timeout_sec: int = 1800
    required_commands: list[str] = field(default_factory=list)

    @property
    def read_only(self) -> bool:
        return self.mode in READ_ONLY_MODES


def load_packet(path: Path) -> Task:
    """Task Packet を読んで検証する。不正なら KirimaError（50）。"""
    try:
        with open(path, "rb") as f:
            data = tomllib.load(f)
    except FileNotFoundError:
        raise _err(path, "ファイルがありません") from None
    except tomllib.TOMLDecodeError as e:
        raise _err(path, f"TOML の構文エラー: {e}") from None
    if not isinstance(data, dict):
        raise _err(path, "テーブルである必要があります")

    task_raw = data.get("task")
    if not isinstance(task_raw, dict):
        raise _err(path, "[task] が必要です")
    where = "[task]"
    run_id = _require_id(path, f"{where}.run_id", task_raw.get("run_id"))
    task_id = _require_id(path, f"{where}.task_id", task_raw.get("task_id"))
    target_repo = task_raw.get("target_repo")
    if not isinstance(target_repo, str) or not target_repo:
        raise _err(path, "[task].target_repo は必須の文字列です")
    base_ref = task_raw.get("base_ref")
    if not isinstance(base_ref, str) or not base_ref:
        raise _err(path, "[task].base_ref は必須の文字列です")
    work_branch = task_raw.get("work_branch", f"agent/{run_id}/{task_id}")
    if not isinstance(work_branch, str) or not work_branch:
        raise _err(path, "[task].work_branch は文字列です")
    if work_branch != f"agent/{run_id}/{task_id}":
        raise _err(
            path,
            f"[task].work_branch は agent/<run_id>/<task_id>（{run_id}/{task_id}）にしてください",
        )
    depends_on_tasks = _str_list(path, "[task].depends_on_tasks", task_raw.get("depends_on_tasks", []))
    artifact_sync = task_raw.get("artifact_sync", "git-branch")
    if artifact_sync not in VALID_ARTIFACT_SYNC:
        raise _err(path, f"[task].artifact_sync は {' / '.join(VALID_ARTIFACT_SYNC)} です")

    placement = data.get("placement", {})
    if not isinstance(placement, dict):
        raise _err(path, "[placement] はテーブルです")
    node = placement.get("node", "auto")
    if not isinstance(node, str) or not node:
        raise _err(path, "[placement].node は文字列です（auto またはノード名）")
    requires = _str_list(path, "[placement].requires", placement.get("requires", []))
    exclusive = placement.get("exclusive", False)
    if not isinstance(exclusive, bool):
        raise _err(path, "[placement].exclusive は真偽値です")

    executor = data.get("executor", {})
    if not isinstance(executor, dict):
        raise _err(path, "[executor] はテーブルです")
    where = "[executor]"
    backend = executor.get("backend", "claude")
    if backend not in VALID_BACKENDS:
        raise _err(path, f"{where}.backend は {' / '.join(VALID_BACKENDS)} です")
    model = executor.get("model", "default")
    if not isinstance(model, str) or not model:
        raise _err(path, f"{where}.model は文字列です")
    mode = executor.get("mode", "review")
    if mode not in VALID_MODES:
        raise _err(path, f"{where}.mode は {' / '.join(VALID_MODES)} です")
    permission = executor.get("permission", "read-only")
    if permission not in VALID_PERMISSIONS:
        raise _err(path, f"{where}.permission は {' / '.join(VALID_PERMISSIONS)} です")
    if mode in READ_ONLY_MODES and permission != "read-only":
        raise _err(path, f'mode = "{mode}" では permission = "read-only" を強制します（SPEC.md 7.2）')
    if backend == "none" and mode != "verify":
        raise _err(path, 'backend = "none" は mode = "verify" 専用です')
    agent_timeout_sec = executor.get("agent_timeout_sec", 900)
    if not isinstance(agent_timeout_sec, int) or agent_timeout_sec < 1:
        raise _err(path, "[executor].agent_timeout_sec は 1 以上の整数です")
    max_attempts = executor.get("max_attempts", 1)
    if not isinstance(max_attempts, int) or max_attempts < 1:
        raise _err(path, "[executor].max_attempts は 1 以上の整数です")

    objective = data.get("objective", {})
    if not isinstance(objective, dict):
        raise _err(path, "[objective] はテーブルです")
    summary = objective.get("summary", "")
    if not isinstance(summary, str) or not summary:
        raise _err(path, "[objective].summary は必須の文字列です")
    contract_doc = objective.get("contract_doc")
    contract_sha256 = objective.get("contract_sha256")
    if contract_doc is not None and (not isinstance(contract_doc, str) or not contract_doc):
        raise _err(path, "[objective].contract_doc は文字列です")
    if contract_sha256 is not None:
        if not isinstance(contract_sha256, str) or not _SHA256_RE.fullmatch(contract_sha256):
            raise _err(path, "[objective].contract_sha256 は 64 桁の 16 進数です")
        if contract_doc is None:
            raise _err(path, "[objective].contract_sha256 があるときは contract_doc も書いてください")

    workspace = data.get("workspace", {})
    if not isinstance(workspace, dict):
        raise _err(path, "[workspace] はテーブルです")
    dependency_overrides = workspace.get("dependency_overrides", {})
    if not isinstance(dependency_overrides, dict) or not all(
        isinstance(k, str) and isinstance(v, str) for k, v in dependency_overrides.items()
    ):
        raise _err(path, "[workspace].dependency_overrides は文字列のテーブルです")
    network = workspace.get("network", False)
    if not isinstance(network, bool):
        raise _err(path, "[workspace].network は真偽値です")

    constraints = data.get("constraints", {})
    if not isinstance(constraints, dict):
        raise _err(path, "[constraints] はテーブルです")
    allowed_paths = _str_list(path, "[constraints].allowed_paths", constraints.get("allowed_paths", []))
    forbidden_paths = _str_list(
        path, "[constraints].forbidden_paths", constraints.get("forbidden_paths", [])
    )

    guidance = data.get("guidance", {})
    if not isinstance(guidance, dict):
        raise _err(path, "[guidance] はテーブルです")
    notes = _str_list(path, "[guidance].notes", guidance.get("notes", []))

    acceptance = data.get("acceptance", {})
    if not isinstance(acceptance, dict):
        raise _err(path, "[acceptance] はテーブルです")
    acceptance_timeout_sec = acceptance.get("timeout_sec", 1800)
    if not isinstance(acceptance_timeout_sec, int) or acceptance_timeout_sec < 1:
        raise _err(path, "[acceptance].timeout_sec は 1 以上の整数です")
    required_commands = _str_list(
        path, "[acceptance].required_commands", acceptance.get("required_commands", [])
    )
    if mode == "verify" and not required_commands:
        raise _err(path, 'mode = "verify" には [acceptance].required_commands が必要です')

    return Task(
        path=path,
        run_id=run_id,
        task_id=task_id,
        target_repo=target_repo,
        base_ref=base_ref,
        work_branch=work_branch,
        depends_on_tasks=depends_on_tasks,
        artifact_sync=artifact_sync,
        node=node,
        requires=requires,
        exclusive=exclusive,
        backend=backend,
        model=model,
        mode=mode,
        permission=permission,
        agent_timeout_sec=agent_timeout_sec,
        max_attempts=max_attempts,
        summary=summary,
        contract_doc=contract_doc,
        contract_sha256=contract_sha256,
        dependency_overrides=dependency_overrides,
        network=network,
        allowed_paths=allowed_paths,
        forbidden_paths=forbidden_paths,
        notes=notes,
        acceptance_timeout_sec=acceptance_timeout_sec,
        required_commands=required_commands,
    )


def load_tasks(dirpath: Path) -> list[Task]:
    """runs/<run_id>/tasks/*.toml を task_id 順に読み込む。"""
    if not dirpath.is_dir():
        raise KirimaError(f"{dirpath}: Task Packet のディレクトリがありません", INTERNAL_ERROR)
    tasks = [load_packet(p) for p in sorted(dirpath.glob("*.toml"))]
    if not tasks:
        raise KirimaError(f"{dirpath}: Task Packet がありません", INTERNAL_ERROR)
    ids = [t.task_id for t in tasks]
    dupes = sorted({i for i in ids if ids.count(i) > 1})
    if dupes:
        raise KirimaError(f"{dirpath}: task_id が重複しています: {', '.join(dupes)}", INTERNAL_ERROR)
    return tasks


def write_packet(path: Path, text: str) -> None:
    """Task Packet を atomic に書く。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".packet.", suffix=".tmp")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def worktree_path(workspace_root: Path, task: Task) -> Path:
    """<workspace_root>/worktrees/<repo>/<run_id>/<task_id>（SPEC.md 6.2）。"""
    return workspace_root / "worktrees" / task.target_repo / task.run_id / task.task_id


def expand_placeholders(
    template: str,
    task: Task,
    *,
    worktree: Path,
    platform: str,
    deps_prefix: Path,
) -> str:
    """SPEC.md 9.7 のプレースホルダを展開する。"""
    values = {
        "WORKTREE": str(worktree),
        "BUILD_DIR": f"build/{platform}",
        "DEPS_PREFIX": str(deps_prefix),
        "PLATFORM": platform,
        "RUN_ID": task.run_id,
        "TASK_ID": task.task_id,
    }
    try:
        return string.Template(template).substitute(values)
    except KeyError as e:
        raise KirimaError(f"未知のプレースホルダ ${{{e.args[0]}}}: {template}", INTERNAL_ERROR) from None
    except ValueError:
        raise KirimaError(f"プレースホルダの書き方が不正です: {template}", INTERNAL_ERROR) from None


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_report(path: Path, report: dict[str, Any]) -> None:
    """Result Report を atomic に書く（SPEC.md 9.8）。"""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".report.", suffix=".tmp")
    tmp = Path(tmp_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        tmp.unlink(missing_ok=True)
        raise


def load_report(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise KirimaError(f"{path}: JSON の構文エラー: {e}", INTERNAL_ERROR) from None
    if not isinstance(data, dict):
        raise KirimaError(f"{path}: オブジェクトではありません", INTERNAL_ERROR)
    return data
