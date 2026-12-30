"""基準 clone の HEAD から管理対象どうしの固定版を取り出す（SPEC.md 2.3）。

docs/repositories.md の表にある形式だけを読む。CMake や workflow は実行しない。
"""
from __future__ import annotations

import json
import re
import tomllib
from pathlib import Path
from typing import Any

from . import gitutil

CI = ".github/workflows/ci.yml"
SOURCES = {
    "kirimasim": ("cmake/Dependencies.cmake",),
    "kirimasim-formal-native": ("CMakeLists.txt", ".github/workflows/native.yml"),
    "kirimasim-formal-tests": ("versions.json",),
    "kirimasim-ams": (CI, ".github/workflows/nightly.yml"),
    "kirimasim-bench": ("simulators/lock.toml",),
    "kirimasim-uvm-template": ("tools.lock.json",),
    "kirimasim-uvm-ddr": ("tools.lock.json",),
    "kirimasim-uvm-builder": (CI,),
}
SHA = re.compile(r"[0-9a-fA-F]{40}(?:[0-9a-fA-F]{24})?")
TAG = re.compile(r"v[0-9]+(?:\.[0-9]+){2}(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?")


def _one(text: str, pattern: str, key: str) -> str:
    matches = list(re.finditer(pattern, text, re.MULTILINE))
    if len(matches) != 1:
        raise ValueError(f"{key} が {len(matches)} 件です（1 件必要）")
    return matches[0]["ref"]


def _workflow(repo: str, text: str) -> dict[str, str]:
    # 対応するのは同じ行の単純な値だけ。別の checkout の ref を取り違えない。
    scalar = r"""[ \t]*(?P<quote>['"]?)(?P<ref>[\w.-]+)(?P=quote)[ \t]*(?:#.*)?$"""
    if repo == "kirimasim-ams":
        return {target: _one(text, rf"^[ \t]+{target}-ref:" + scalar, target)
                for target in ("kirimasim", "kirimaspice")}

    builder = repo == "kirimasim-uvm-builder"
    target = "kirimasim-uvm-template" if builder else "kirimasim-formal-tests"
    checkout = (rf"""^(?P<indent>[ \t]+)repository:[ \t]*(?P<q>['"]?)kurochan001/{target}(?P=q)[ \t]*(?:#.*)?\n"""
                r"""(?:[ \t]*(?:#.*)?\n)*(?P=indent)ref:""" + scalar)
    refs = {target: _one(text, checkout, target)}
    if builder:
        url = r"""^[ \t]*["']?https://github\.com/kurochan001/kirimasim/releases/download/(?P<ref>[^/\s]+)/"""
        refs["kirimasim"] = _one(text, url, "kirimasim")
    return refs


def extract(repo: str, source: str, text: str, managed: set[str]) -> dict[str, str]:
    """リポジトリ名 → SHA、リリースタグ、または追従ブランチ名。"""
    if source.endswith(".yml"):
        refs = _workflow(repo, text)
    elif source in ("cmake/Dependencies.cmake", "CMakeLists.txt"):
        key = "KIRIMASIM_SLANG_PIN" if repo == "kirimasim" else "SLANG_REV"
        pattern = rf'^[ \t]*set\s*\(\s*{key}\s+(?P<q>"?)(?P<ref>[\w.-]+)(?P=q)\s*\)[ \t]*(?:#.*)?$'
        refs = {"slang": _one(text, pattern, key)}
    else:
        data = tomllib.loads(text) if source.endswith(".toml") else json.loads(text)
        if not isinstance(data, dict):
            raise ValueError("オブジェクトが必要です")
        if source == "versions.json":
            refs = data
        else:
            tools = data.get("tools")
            if not isinstance(tools, dict):
                raise ValueError("tools がありません")
            refs = {}
            for name, tool in tools.items():
                if name in managed:
                    if not isinstance(tool, dict) or "commit" not in tool:
                        raise ValueError(f"tools.{name}.commit がありません")
                    refs[name] = tool["commit"]  # 注釈付きタグの tag_object は比較しない

    pins = {name: ref for name, ref in refs.items() if name in managed}
    if not pins:
        raise ValueError("管理対象の参照を検出できません")
    for name, ref in pins.items():
        if isinstance(ref, str) and SHA.fullmatch(ref):
            pins[name] = ref.lower()
        elif not (source.endswith(".yml") and isinstance(ref, str)
                  and (ref == "main" or TAG.fullmatch(ref))):
            raise ValueError(f"{name} の参照を解釈できません")
    return pins


def compare(path: Path, ref: str, locked: str | None) -> tuple[str | None, str]:
    """参照をローカルだけで比較する。移動する main は SHA が同じでも固定版に数えない。"""
    if ref == "main":
        return None, "floating"
    commit = ref
    if TAG.fullmatch(ref):
        commit = gitutil.resolve(path, f"refs/tags/{ref}") if gitutil.is_repo(path) else None
        if not commit:
            return None, "unresolved"
    if locked is None:
        return commit, "no-lock"
    return commit, "match" if commit == locked else "different"


def collect(base: Path, repos: list[str], managed: set[str],
            locked: dict[str, Any]) -> tuple[list[dict[str, Any]], list[str]]:
    pins, errors = [], []
    for repo in repos:
        if repo not in SOURCES:
            continue
        path = base / repo
        head = gitutil.resolve(path, "HEAD") if gitutil.is_repo(path) else None
        if not head:
            errors.append(f"{repo}: 基準 clone の HEAD を取得できません")
            continue
        for source in SOURCES[repo]:
            try:
                # 作業中の変更や作業ツリーのシンボリックリンクをたどらない。
                text = gitutil.git(["cat-file", "blob", f"{head}:{source}"], cwd=path, check=False)
                if text.returncode:
                    raise ValueError("HEAD からファイルを読み取れません")
                refs = extract(repo, source, text.stdout, managed)
            except ValueError as exc:
                errors.append(f"{repo}/{source}: {exc}")
                continue
            for target, ref in refs.items():
                lock = locked.get(target, {}).get("commit")
                commit, status = compare(base / target, ref, lock)
                pins.append({"repo": repo, "head": head, "source": source, "target": target,
                             "ref": ref, "commit": commit, "lock": lock, "status": status})
    return pins, errors
