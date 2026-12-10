"""agents/config.toml の読み込みと、エージェント起動用の環境変数づくり（SPEC.md 7.1、9.4）。"""
from __future__ import annotations

import tomllib
from pathlib import Path
from typing import Any, Mapping

from .exitcodes import INTERNAL_ERROR, KirimaError


def load_agent_config(path: Path) -> dict[str, Any]:
    try:
        with open(path, "rb") as f:
            cfg = tomllib.load(f)
    except FileNotFoundError:
        raise KirimaError(f"{path}: ファイルがありません", INTERNAL_ERROR) from None
    except tomllib.TOMLDecodeError as e:
        raise KirimaError(f"{path}: TOML の構文エラー: {e}", INTERNAL_ERROR) from None

    security = cfg.get("security", {})
    strip_env = security.get("strip_env", [])
    if not isinstance(strip_env, list) or not all(isinstance(v, str) for v in strip_env):
        raise KirimaError(f"{path}: security.strip_env は文字列の配列です", INTERNAL_ERROR)
    for name, backend in cfg.get("backends", {}).items():
        keys = backend.get("api_key_vars", [])
        if not isinstance(keys, list) or not all(isinstance(v, str) for v in keys):
            raise KirimaError(f"{path}: backends.{name}.api_key_vars は文字列の配列です", INTERNAL_ERROR)
        if not isinstance(backend.get("env", {}), dict):
            raise KirimaError(f"{path}: backends.{name}.env はテーブルです", INTERNAL_ERROR)
    return cfg


def backend_env_overrides(cfg: Mapping[str, Any], backend: str) -> dict[str, str]:
    """backend ごとに必ず設定する環境変数（自動更新の停止など）。"""
    env = cfg.get("backends", {}).get(backend, {}).get("env", {})
    return {str(k): str(v) for k, v in env.items()}


def build_agent_env(cfg: Mapping[str, Any], backend: str, base_env: Mapping[str, str]) -> dict[str, str]:
    """エージェントを起動するときの環境変数を作る。

    1. security.strip_env の変数（push 用の認証情報など）を外す
    2. strip_other_backend_keys が true なら、他の backend の api_key_vars を外す
       （起動する backend 自身の api_key_vars に含まれるものは残す）
    3. backends.<backend>.env を設定する
    """
    env = dict(base_env)
    security = cfg.get("security", {})
    for key in security.get("strip_env", []):
        env.pop(key, None)

    backends = cfg.get("backends", {})
    if security.get("strip_other_backend_keys", False):
        own = set(backends.get(backend, {}).get("api_key_vars", []))
        for other, other_cfg in backends.items():
            if other == backend:
                continue
            for key in other_cfg.get("api_key_vars", []):
                if key not in own:
                    env.pop(key, None)

    env.update(backend_env_overrides(cfg, backend))
    return env
