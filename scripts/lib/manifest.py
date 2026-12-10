"""manifest.toml（人が編集）と manifest.lock.json（meta.py lock が書く）の読み書き。

SPEC.md 4.1、9.1、9.2 に対応する。
"""
from __future__ import annotations

import heapq
import json
import os
import re
import tempfile
import tomllib
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .exitcodes import INTERNAL_ERROR, KirimaError

MANIFEST_SCHEMA_VERSION = 2
LOCK_SCHEMA_VERSION = 1
VALID_PIN = ("tag", "commit")
VALID_BUILD = ("cmake", "python", "none")

# 未知のキーは打ち間違いの可能性が高いのでエラーにする
_KNOWN_REPO_KEYS = {
    "url", "upstream_url", "upstream_branch", "role", "branch", "pin", "tag_pattern",
    "build", "build_commands", "depends_on", "provides", "requires",
    "compat_simulators", "status", "smoke_enabled", "standard",
}
_SHA_RE = re.compile(r"[0-9a-f]{40}([0-9a-f]{24})?")


@dataclass
class Repo:
    name: str
    url: str
    branch: str
    pin: str
    role: str = ""
    build: str = "none"
    build_commands: list[str] = field(default_factory=list)
    depends_on: list[str] = field(default_factory=list)
    tag_pattern: str | None = None
    upstream_url: str | None = None
    upstream_branch: str | None = None
    provides: dict[str, str] = field(default_factory=dict)
    requires: dict[str, str] = field(default_factory=dict)
    extra: dict[str, Any] = field(default_factory=dict)


@dataclass
class Manifest:
    path: Path
    suite: str
    repos: dict[str, Repo]

    def build_order(self) -> list[str]:
        """depends_on からトポロジカルソートした順序（同じ順位は名前順）。循環があれば例外。"""
        indegree = {name: 0 for name in self.repos}
        dependents: dict[str, list[str]] = {name: [] for name in self.repos}
        for name, repo in self.repos.items():
            for dep in repo.depends_on:
                indegree[name] += 1
                dependents[dep].append(name)
        ready = [name for name, n in indegree.items() if n == 0]
        heapq.heapify(ready)
        order: list[str] = []
        while ready:
            name = heapq.heappop(ready)
            order.append(name)
            for user in dependents[name]:
                indegree[user] -= 1
                if indegree[user] == 0:
                    heapq.heappush(ready, user)
        if len(order) != len(self.repos):
            cyclic = sorted(name for name, n in indegree.items() if n > 0)
            raise KirimaError(
                f"{self.path}: depends_on に循環があります: {', '.join(cyclic)}", INTERNAL_ERROR
            )
        return order

    def select(self, names: list[str] | None) -> list[str]:
        """指定されたリポジトリをビルド順に並べて返す。None なら全部。"""
        order = self.build_order()
        if not names:
            return order
        unknown = sorted(set(names) - set(self.repos))
        if unknown:
            raise KirimaError(f"manifest.toml にないリポジトリです: {', '.join(unknown)}", INTERNAL_ERROR)
        wanted = set(names)
        return [name for name in order if name in wanted]

    def interface_problems(self) -> list[str]:
        """requires と provides の不一致を文章で返す（静的な照合）。"""
        problems: list[str] = []
        for repo in self.repos.values():
            for key, want in sorted(repo.requires.items()):
                provider, _, iface = key.partition(".")
                have = self.repos[provider].provides.get(iface)
                if have is None:
                    problems.append(
                        f"{repo.name} が要求する {key} を、{provider} が provides に宣言していません"
                    )
                elif have != want:
                    problems.append(
                        f"{repo.name} は {key} = {want} を要求していますが、{provider} は {have} を提供しています"
                    )
        return problems


def _err(path: Path, message: str) -> KirimaError:
    return KirimaError(f"{path}: {message}", INTERNAL_ERROR)


def _str_list(path: Path, where: str, value: Any) -> list[str]:
    if not isinstance(value, list) or not all(isinstance(v, str) and v for v in value):
        raise _err(path, f"{where} は空でない文字列の配列である必要があります")
    return list(value)


def _str_map(path: Path, where: str, value: Any) -> dict[str, str]:
    if not isinstance(value, dict):
        raise _err(path, f"{where} はテーブル（例: {{ capi = \"1\" }}）である必要があります")
    return {str(k): str(v) for k, v in value.items()}


def load_manifest(path: Path) -> Manifest:
    try:
        with open(path, "rb") as f:
            data = tomllib.load(f)
    except FileNotFoundError:
        raise _err(path, "ファイルがありません") from None
    except tomllib.TOMLDecodeError as e:
        raise _err(path, f"TOML の構文エラー: {e}") from None

    meta = data.get("meta", {})
    if meta.get("schema_version") != MANIFEST_SCHEMA_VERSION:
        raise _err(path, f"[meta] schema_version は {MANIFEST_SCHEMA_VERSION} にしてください")
    raw_repos = data.get("repos")
    if not isinstance(raw_repos, dict) or not raw_repos:
        raise _err(path, "[repos.*] が 1 つもありません")

    repos: dict[str, Repo] = {}
    for name, raw in raw_repos.items():
        where = f"repos.{name}"
        if not isinstance(raw, dict):
            raise _err(path, f"{where} はテーブルである必要があります")
        unknown = sorted(set(raw) - _KNOWN_REPO_KEYS)
        if unknown:
            raise _err(path, f"{where} に未知のキーがあります: {', '.join(unknown)}")
        for key in ("url", "branch", "pin"):
            if not isinstance(raw.get(key), str) or not raw[key]:
                raise _err(path, f"{where}.{key} は必須の文字列です")
        if raw["pin"] not in VALID_PIN:
            raise _err(path, f"{where}.pin は {' / '.join(VALID_PIN)} のどれかです")
        build = raw.get("build", "none")
        if build not in VALID_BUILD:
            raise _err(path, f"{where}.build は {' / '.join(VALID_BUILD)} のどれかです")
        tag_pattern = raw.get("tag_pattern")
        if raw["pin"] == "tag" and not (isinstance(tag_pattern, str) and tag_pattern):
            raise _err(path, f"{where}: pin = \"tag\" のときは tag_pattern が必要です")
        repos[name] = Repo(
            name=name,
            url=raw["url"],
            branch=raw["branch"],
            pin=raw["pin"],
            role=str(raw.get("role", "")),
            build=build,
            build_commands=_str_list(path, f"{where}.build_commands", raw.get("build_commands", [])),
            depends_on=_str_list(path, f"{where}.depends_on", raw.get("depends_on", [])),
            tag_pattern=tag_pattern,
            upstream_url=raw.get("upstream_url"),
            upstream_branch=raw.get("upstream_branch"),
            provides=_str_map(path, f"{where}.provides", raw.get("provides", {})),
            requires=_str_map(path, f"{where}.requires", raw.get("requires", {})),
            extra={k: raw[k] for k in ("compat_simulators", "status", "smoke_enabled", "standard") if k in raw},
        )

    for name, repo in repos.items():
        for dep in repo.depends_on:
            if dep == name:
                raise _err(path, f"repos.{name}.depends_on に自分自身があります")
            if dep not in repos:
                raise _err(path, f"repos.{name}.depends_on の {dep} は定義されていません")
        for key in repo.requires:
            provider, dot, iface = key.partition(".")
            if not dot or not iface or provider not in repos:
                raise _err(path, f"repos.{name}.requires のキー {key} は「リポジトリ名.I/F 名」で書いてください")

    manifest = Manifest(path=path, suite=str(meta.get("suite", "")), repos=repos)
    manifest.build_order()  # 循環の検出
    return manifest


def load_lock(path: Path) -> dict[str, Any] | None:
    """manifest.lock.json を読む。なければ None。"""
    if not path.exists():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        raise _err(path, f"JSON の構文エラー: {e}") from None
    if not isinstance(data, dict) or data.get("schema_version") != LOCK_SCHEMA_VERSION:
        raise _err(path, f"schema_version は {LOCK_SCHEMA_VERSION} である必要があります")
    repos = data.get("repos")
    if not isinstance(repos, dict):
        raise _err(path, "repos がありません")
    for name, entry in repos.items():
        if not isinstance(entry, dict) or not _SHA_RE.fullmatch(str(entry.get("commit", ""))):
            raise _err(path, f"repos.{name}.commit が SHA ではありません")
    return data


def write_lock(path: Path, data: dict[str, Any]) -> None:
    """manifest.lock.json を一時ファイル経由で書き換える（途中で止まっても壊れない）。"""
    text = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    fd, tmp_name = tempfile.mkstemp(dir=path.parent, prefix=".manifest.lock.", suffix=".tmp")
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
