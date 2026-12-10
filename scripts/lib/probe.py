#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ノード点検用のプローブ（meta.py doctor が各ノードで実行する。SPEC.md 6.4）。

- 標準ライブラリのみを使う。
- 古い Python でもバージョンを報告できるよう、Python 3.6 で動く構文だけで書く。
- 使い方: python3 - <base64 で符号化した JSON>（スクリプト本体は標準入力から渡す）
- 結果は JSON で標準出力に出す。meta.py からは関数としても使う。
"""
import base64
import json
import os
import platform
import shutil
import subprocess
import sys

PROBE_VERSION = 1
RULE_FILES = ("CLAUDE.md", "CLAUDE.local.md", "AGENTS.md")

# 名前と、バージョンを調べるコマンド
TOOLS = {
    "git": ["git", "--version"],
    "cmake": ["cmake", "--version"],
    "iverilog": ["iverilog", "-V"],
    "clang": ["clang", "--version"],
    "gcc": ["gcc", "--version"],
    "docker": ["docker", "--version"],
    "python3": ["python3", "--version"],
    "claude": ["claude", "--version"],
    "codex": ["codex", "--version"],
    "opencode": ["opencode", "--version"],
    "agy": ["agy", "--version"],
}


def tool_info(argv, timeout=30):
    path = shutil.which(argv[0])
    if path is None:
        return {"found": False}
    try:
        proc = subprocess.run(
            argv,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            universal_newlines=True,
            timeout=timeout,
        )
    except Exception as e:  # タイムアウトや実行権限の問題も「見つかったが版不明」として返す
        return {"found": True, "path": path, "version": "", "error": str(e)}
    first = ""
    for line in proc.stdout.splitlines():
        if line.strip():
            first = line.strip()
            break
    return {"found": True, "path": path, "version": first[:200], "exit_code": proc.returncode}


def nearest_existing(path):
    path = os.path.abspath(path)
    while not os.path.exists(path):
        parent = os.path.dirname(path)
        if parent == path:
            break
        path = parent
    return path


def git_toplevel(path):
    """path が Git リポジトリの中なら、そのトップレベルを返す。"""
    if shutil.which("git") is None:
        return None
    try:
        proc = subprocess.run(
            ["git", "-C", path, "rev-parse", "--show-toplevel"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            universal_newlines=True,
            timeout=30,
        )
    except Exception:
        return None
    return proc.stdout.strip() if proc.returncode == 0 else None


def rule_files_in_ancestors(path):
    """path とその上位ディレクトリにあるエージェント用ルールファイルを列挙する。"""
    found = []
    current = os.path.abspath(path)
    while True:
        for name in RULE_FILES:
            candidate = os.path.join(current, name)
            if os.path.isfile(candidate):
                found.append(candidate)
        parent = os.path.dirname(current)
        if parent == current:
            break
        current = parent
    return found


def is_within(path, root):
    path = os.path.realpath(path)
    root = os.path.realpath(root)
    return path == root or path.startswith(root.rstrip(os.sep) + os.sep)


def check_workspace(workspace_root, min_free_gib=20, kirima_meta_root=None):
    """workspace_root の配置条件（SPEC.md 6.2）と空き容量を調べる。"""
    existing = nearest_existing(workspace_root)
    usage = shutil.disk_usage(existing)
    return {
        "path": os.path.abspath(workspace_root),
        "exists": os.path.isdir(workspace_root),
        "checked_from": existing,
        "git_toplevel": git_toplevel(existing),
        "rule_files": rule_files_in_ancestors(existing),
        "inside_kirima_meta": bool(kirima_meta_root) and is_within(workspace_root, kirima_meta_root),
        "free_gib": round(usage.free / float(1024 ** 3), 1),
        "min_free_gib": min_free_gib,
    }


def main(argv):
    payload = {}
    if len(argv) > 1:
        payload = json.loads(base64.b64decode(argv[1]).decode("utf-8"))
    for key, value in payload.get("env", {}).items():
        os.environ[str(key)] = str(value)
    result = {
        "probe_version": PROBE_VERSION,
        "python": {
            "version": platform.python_version(),
            "version_info": list(sys.version_info[:3]),
            "executable": sys.executable,
        },
        "platform": {"system": platform.system(), "machine": platform.machine()},
        "tools": dict((name, tool_info(cmd)) for name, cmd in TOOLS.items()),
    }
    if payload.get("workspace_root"):
        result["workspace"] = check_workspace(
            payload["workspace_root"],
            payload.get("min_free_gib", 20),
            payload.get("kirima_meta_root"),
        )
    sys.stdout.write(json.dumps(result, ensure_ascii=True) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
