"""トークンや鍵らしい文字列の伏せ字（SPEC.md 7.2 の監査証跡）。

runs/<run_id>/summary.md に書く前に通す。伏せ字は完全ではなく、runs/ は Git 管理外。
"""
from __future__ import annotations

import re

_MASK = "***伏せ字***"

# 全体を伏せ字にするパターン（API キーの形式）
_VALUE_PATTERNS = [
    re.compile(r"sk-ant-[A-Za-z0-9_-]{16,}"),
    re.compile(r"sk-[A-Za-z0-9_-]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"github_pat_[A-Za-z0-9_]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"xox[baprs]-[A-Za-z0-9-]{10,}"),
]

# 「key = value」形式で値だけを伏せ字にするパターン
_KV_PATTERN = re.compile(
    r"(?i)\b(api[_-]?key|token|secret|password|passwd)\b(\s*[:=]\s*)(\S{8,})"
)


def redact(text: str) -> str:
    """トークンや鍵らしい文字列を伏せ字にする。"""
    for pattern in _VALUE_PATTERNS:
        text = pattern.sub(_MASK, text)
    text = _KV_PATTERN.sub(lambda m: m.group(1) + m.group(2) + _MASK, text)
    return text
