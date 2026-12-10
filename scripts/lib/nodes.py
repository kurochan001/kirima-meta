"""nodes.toml の読み込みと、ノード上でのコマンド実行（SPEC.md 6 章、9.3）。

Phase 1 では、sync / status / build / lock は手元のノードだけを対象にする。
doctor は ssh ノードにも点検用プローブを送る。
"""
from __future__ import annotations

import os
import platform
import shlex
import tomllib
from dataclasses import dataclass, field
from pathlib import Path

from .exitcodes import INTERNAL_ERROR, POLICY_VIOLATION, KirimaError

NODES_SCHEMA_VERSION = 2
VALID_OS = ("darwin", "linux")
VALID_TRANSPORT = ("local", "ssh")
VALID_AGY_MODE = ("accept-edits", "auto")

# backend 名と CLI のコマンド名
BACKEND_COMMANDS = {
    "claude": "claude",
    "codex": "codex",
    "opencode": "opencode",
    "antigravity": "agy",
}

# capability 名と、存在を確かめるコマンド名（OS の capability は別に照合する）
CAPABILITY_TOOLS = {
    "iverilog": "iverilog",
    "clang": "clang",
    "gcc": "gcc",
    "docker": "docker",
    "python": "python3",
}

SSH_CONNECT_TIMEOUT_SEC = 10


@dataclass
class Node:
    name: str
    os: str
    arch: str
    transport: str
    workspace_root: Path
    ssh_host: str | None = None
    env_path: str | None = None
    available_backends: list[str] = field(default_factory=list)
    capabilities: list[str] = field(default_factory=list)
    max_concurrency: int = 1
    antigravity_implement_mode: str = "accept-edits"

    @property
    def platform(self) -> str:
        return f"{self.os}-{self.arch}"


def normalize_os(name: str) -> str:
    return name.strip().lower()


def normalize_arch(machine: str) -> str:
    m = machine.strip().lower()
    return {"aarch64": "arm64", "arm64": "arm64", "amd64": "x86_64", "x86_64": "x86_64"}.get(m, m)


def local_platform() -> tuple[str, str]:
    return normalize_os(platform.system()), normalize_arch(platform.machine())


def _err(path: Path, message: str) -> KirimaError:
    return KirimaError(f"{path}: {message}", INTERNAL_ERROR)


def load_nodes(path: Path, *, use_local: bool = True) -> dict[str, Node]:
    """公開用設定を読む。nodes.local.toml があれば全体を置き換える。"""
    if use_local and path.name == "nodes.toml":
        local_path = path.with_name("nodes.local.toml")
        if local_path.exists() or local_path.is_symlink():
            path = local_path
    try:
        with open(path, "rb") as f:
            data = tomllib.load(f)
    except FileNotFoundError:
        raise _err(path, "ファイルがありません") from None
    except tomllib.TOMLDecodeError as e:
        raise _err(path, f"TOML の構文エラー: {e}") from None
    if data.get("meta", {}).get("schema_version") != NODES_SCHEMA_VERSION:
        raise _err(path, f"[meta] schema_version は {NODES_SCHEMA_VERSION} にしてください")
    raw_nodes = data.get("nodes")
    if not isinstance(raw_nodes, dict) or not raw_nodes:
        raise _err(path, "[nodes.*] が 1 つもありません")

    nodes: dict[str, Node] = {}
    for name, raw in raw_nodes.items():
        where = f"nodes.{name}"
        for key in ("os", "arch", "transport", "workspace_root"):
            if not isinstance(raw.get(key), str) or not raw[key]:
                raise _err(path, f"{where}.{key} は必須の文字列です")
        if raw["os"] not in VALID_OS:
            raise _err(path, f"{where}.os は {' / '.join(VALID_OS)} のどれかです")
        if raw["transport"] not in VALID_TRANSPORT:
            raise _err(path, f"{where}.transport は {' / '.join(VALID_TRANSPORT)} のどれかです")
        if raw["transport"] == "ssh" and not raw.get("ssh_host"):
            raise _err(path, f"{where}: transport = \"ssh\" のときは ssh_host が必要です")
        ws = Path(raw["workspace_root"])
        # ローカルだけ現在のユーザーのホームを展開する。
        # SSH ノードのパスは接続先の絶対パスでなければならない。
        if raw["transport"] == "local" and raw["workspace_root"].startswith("~/"):
            ws = ws.expanduser()
        if not ws.is_absolute():
            raise _err(path, f"{where}.workspace_root は絶対パス（local は ~/ も可）で書いてください")
        backends = raw.get("available_backends", [])
        unknown = sorted(set(backends) - set(BACKEND_COMMANDS))
        if unknown:
            raise _err(path, f"{where}.available_backends に未知の backend があります: {', '.join(unknown)}")
        agy_mode = raw.get("antigravity_implement_mode", "accept-edits")
        if agy_mode not in VALID_AGY_MODE:
            raise _err(path, f"{where}.antigravity_implement_mode は {' / '.join(VALID_AGY_MODE)} のどれかです")
        concurrency = raw.get("max_concurrency", 1)
        if not isinstance(concurrency, int) or concurrency < 1:
            raise _err(path, f"{where}.max_concurrency は 1 以上の整数です")
        nodes[name] = Node(
            name=name,
            os=raw["os"],
            arch=normalize_arch(raw["arch"]),
            transport=raw["transport"],
            workspace_root=ws,
            ssh_host=raw.get("ssh_host"),
            env_path=raw.get("env_path"),
            available_backends=list(backends),
            capabilities=list(raw.get("capabilities", [])),
            max_concurrency=concurrency,
            antigravity_implement_mode=agy_mode,
        )
    return nodes


def select_local_node(nodes: dict[str, Node], name: str | None = None) -> Node:
    """このマシンで実行するノードを選ぶ。

    --node を指定した場合は、そのノードの OS とアーキテクチャがこのマシンと一致することを確かめる
    （ssh ノード上で kirima-meta を直接実行する場合に使う）。
    """
    los, larch = local_platform()
    if name:
        node = nodes.get(name)
        if node is None:
            raise KirimaError(f"nodes.toml にノード {name} がありません", INTERNAL_ERROR)
        if (node.os, node.arch) != (los, larch):
            raise KirimaError(
                f"ノード {name} は {node.platform} ですが、このマシンは {los}-{larch} です。"
                "このコマンドはそのノード上で実行してください",
                POLICY_VIOLATION,
            )
        return node
    for node in nodes.values():
        if node.transport == "local" and (node.os, node.arch) == (los, larch):
            return node
    raise KirimaError(
        f"このマシン（{los}-{larch}）に対応する transport = \"local\" のノードが nodes.toml にありません。"
        "--node で指定してください",
        INTERNAL_ERROR,
    )


def node_command(node: Node, argv: list[str]) -> list[str]:
    """ノード上で argv を実行するためのコマンド列を返す。ssh では非対話・PATH 明示で実行する。"""
    if node.transport == "local":
        return list(argv)
    remote = (["env", f"PATH={node.env_path}"] if node.env_path else []) + list(argv)
    return [
        "ssh",
        "-o", "BatchMode=yes",
        "-o", f"ConnectTimeout={SSH_CONNECT_TIMEOUT_SEC}",
        str(node.ssh_host),
        shlex.join(remote),
    ]


def node_env(node: Node, base: dict[str, str] | None = None) -> dict[str, str]:
    """ローカル実行用の環境変数。env_path があれば PATH を置き換える。"""
    env = dict(os.environ if base is None else base)
    if node.transport == "local" and node.env_path:
        env["PATH"] = node.env_path
    return env
