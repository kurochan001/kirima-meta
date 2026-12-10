from __future__ import annotations

import shlex
import tempfile
import unittest
from pathlib import Path

from _helpers import ROOT
from lib.agentcfg import build_agent_env, load_agent_config
from lib.exitcodes import POLICY_VIOLATION, KirimaError
from lib.nodes import Node, load_nodes, local_platform, node_command, normalize_arch, select_local_node


class NodesTest(unittest.TestCase):
    def test_real_nodes_load(self):
        # 実ファイルを読めることと、手元ノード（mac-main）の定義を確認する。
        # リモートノード（linux-build01 など）は環境でコメントアウトされうるため固定しない。
        nodes = load_nodes(ROOT / "nodes.toml", use_local=False)
        self.assertIn("mac-main", nodes)
        self.assertEqual(nodes["mac-main"].transport, "local")

    def test_local_config_overrides_public_template(self):
        template = """[meta]
schema_version = 2
[nodes.example]
os = "linux"
arch = "x86_64"
transport = "local"
workspace_root = "~/kirima-workspaces"
"""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nodes.toml"
            path.write_text(template, encoding="utf-8")
            self.assertEqual(load_nodes(path)["example"].workspace_root,
                             Path.home() / "kirima-workspaces")
            local = path.with_name("nodes.local.toml")
            local.write_text(template.replace("nodes.example", "nodes.custom")
                             .replace("~/kirima-workspaces", "/tmp/custom-ws"),
                             encoding="utf-8")
            self.assertEqual(set(load_nodes(path)), {"custom"})
            self.assertEqual(load_nodes(path)["custom"].workspace_root, Path("/tmp/custom-ws"))
            self.assertEqual(set(load_nodes(path, use_local=False)), {"example"})
            local.write_text("invalid", encoding="utf-8")
            with self.assertRaises(KirimaError):
                load_nodes(path)

    def test_ssh_workspace_root_does_not_expand_local_home(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "nodes.toml"
            path.write_text(
                '[meta]\nschema_version = 2\n[nodes.remote]\nos = "linux"\narch = "x86_64"\n'
                'transport = "ssh"\nssh_host = "example"\nworkspace_root = "~/ws"\n',
                encoding="utf-8",
            )
            with self.assertRaises(KirimaError):
                load_nodes(path)

    def test_normalize_arch(self):
        self.assertEqual(normalize_arch("aarch64"), "arm64")
        self.assertEqual(normalize_arch("AMD64"), "x86_64")

    def test_ssh_command_quotes_path_and_args(self):
        node = Node(name="n", os="linux", arch="x86_64", transport="ssh", workspace_root=Path("/w"),
                    ssh_host="host", env_path="/a b/bin:/usr/bin")
        argv = node_command(node, ["python3", "-", "x y"])
        self.assertEqual(argv[:5], ["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=10"])
        self.assertEqual(argv[5], "host")
        self.assertEqual(shlex.split(argv[6]), ["env", "PATH=/a b/bin:/usr/bin", "python3", "-", "x y"])

    def test_select_local_node_rejects_other_platform(self):
        los, larch = local_platform()
        other_os = "linux" if los == "darwin" else "darwin"
        nodes = {"x": Node(name="x", os=other_os, arch=larch, transport="local", workspace_root=Path("/w"))}
        with self.assertRaises(KirimaError) as cm:
            select_local_node(nodes, "x")
        self.assertEqual(cm.exception.code, POLICY_VIOLATION)

    def test_relative_workspace_root_is_rejected(self):
        tmp = Path(tempfile.mkdtemp())
        (tmp / "nodes.toml").write_text(
            '[meta]\nschema_version = 2\n[nodes.a]\nos = "linux"\narch = "x86_64"\n'
            'transport = "local"\nworkspace_root = "ws"\n', encoding="utf-8")
        with self.assertRaises(KirimaError):
            load_nodes(tmp / "nodes.toml")


class AgentEnvTest(unittest.TestCase):
    def setUp(self):
        self.cfg = load_agent_config(ROOT / "agents" / "config.toml")

    def test_strip_env_and_overrides(self):
        base = {"SSH_AUTH_SOCK": "s", "GH_TOKEN": "t", "HOME": "/h",
                "ANTHROPIC_API_KEY": "a", "OPENAI_API_KEY": "o"}
        env = build_agent_env(self.cfg, "codex", base)
        self.assertNotIn("SSH_AUTH_SOCK", env)
        self.assertNotIn("GH_TOKEN", env)
        self.assertNotIn("ANTHROPIC_API_KEY", env)   # 他の backend のキーは外す
        self.assertEqual(env["OPENAI_API_KEY"], "o")  # 自分のキーは残す
        self.assertEqual(env["HOME"], "/h")

    def test_backend_env_is_applied(self):
        env = build_agent_env(self.cfg, "antigravity", {})
        self.assertEqual(env["AGY_CLI_DISABLE_AUTO_UPDATE"], "true")
        env = build_agent_env(self.cfg, "claude", {"ANTHROPIC_API_KEY": "a"})
        self.assertEqual(env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"], "1")
        self.assertEqual(env["ANTHROPIC_API_KEY"], "a")


if __name__ == "__main__":
    unittest.main()
