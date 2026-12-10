"""単体テスト共通の補助。scripts/ を import できるようにする。"""
from __future__ import annotations

import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
META = SCRIPTS / "meta.py"

if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

GIT_ENV = {
    "GIT_AUTHOR_NAME": "test",
    "GIT_AUTHOR_EMAIL": "test@example.invalid",
    "GIT_COMMITTER_NAME": "test",
    "GIT_COMMITTER_EMAIL": "test@example.invalid",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def run_git(args: list[str], cwd: Path) -> str:
    env = dict(os.environ, **GIT_ENV)
    proc = subprocess.run(["git", *args], cwd=cwd, env=env, text=True, capture_output=True, check=True)
    return proc.stdout.strip()


def load_meta_module():
    """scripts/meta.py をモジュールとして読み込む。"""
    spec = importlib.util.spec_from_file_location("kirima_meta_cli", META)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module  # dataclass が自モジュールを参照するため
    spec.loader.exec_module(module)
    return module


def load_script_module(name: str):
    """scripts/<name>.py をモジュールとして読み込む（name はハイフンなし）。"""
    path = SCRIPTS / f"{name}.py"
    spec = importlib.util.spec_from_file_location(f"kirima_{name.replace('-', '_')}", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module
