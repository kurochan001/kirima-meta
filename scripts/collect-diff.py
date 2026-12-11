#!/usr/bin/env python3
"""定期レビュー用の期間差分の集約（SPEC.md 4.3、10 章）。

基準 clone（<workspace_root>/repos/<repo>）に対して、--since 以降の
コミット一覧、変更ファイル、TODO / FIXME の増減、Markdown のリンク切れを集め、
runs/<run_id>/evidence/<repo>/<platform>/ に書き出す。

読み取り専用。git log / diff / grep だけを使う。
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):
    sys.stderr.write("collect-diff.py には Python 3.11 以上が必要です\n")
    sys.exit(50)

import argparse  # noqa: E402
import json  # noqa: E402
import traceback  # noqa: E402
from pathlib import Path  # noqa: E402

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))

from lib import collectdiff  # noqa: E402
from lib import exitcodes as ec  # noqa: E402
from lib.exitcodes import KirimaError  # noqa: E402
from lib.manifest import load_manifest  # noqa: E402
from lib.nodes import load_nodes, select_local_node  # noqa: E402

DEFAULT_ROOT = SCRIPTS_DIR.parent


class Parser(argparse.ArgumentParser):
    """引数エラーを 2 ではなく 50 で終える（SPEC.md 10.3）。"""

    def error(self, message: str) -> None:  # type: ignore[override]
        self.print_usage(sys.stderr)
        self.exit(ec.INTERNAL_ERROR, f"{self.prog}: エラー: {message}\n")


def build_parser() -> Parser:
    p = Parser(prog="collect-diff.py", description="定期レビュー用の期間差分を集める（読み取り専用）")
    p.add_argument("--root", type=Path, default=DEFAULT_ROOT, help="kirima-meta のルート")
    p.add_argument("--since", required=True, help="基準（タグ・ブランチ・SHA・日付）")
    p.add_argument("--repo", action="append", help="対象リポジトリ（複数指定可、既定: 全部）")
    p.add_argument("--node", help="基準 clone に使うノード名")
    p.add_argument("--out", type=Path, help="出力ディレクトリ（既定: 表示するだけ）")
    p.add_argument("--json", action="store_true", help="JSON を出力する（複数リポジトリの標準出力は配列）")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    root = args.root.resolve()
    try:
        manifest = load_manifest(root / "manifest.toml")
        node = select_local_node(load_nodes(root / "nodes.toml"), args.node)
        names = manifest.select(args.repo)

        code = ec.OK
        results = []
        for name in names:
            repo_path = node.workspace_root / "repos" / name
            try:
                info = collectdiff.collect(repo_path, args.since)
            except KirimaError as e:
                code = ec.worst(code, e.code)
                print(f"[{name}] NG: {e}", file=sys.stderr)
                continue
            info["broken_links"] = collectdiff.check_links(repo_path)
            if args.json and args.out is None:
                results.append(info)
                continue
            text = (
                json.dumps(info, ensure_ascii=False, indent=2) + "\n"
                if args.json
                else collectdiff.render_markdown(info)
            )
            if args.out:
                out_dir = args.out / name / node.platform
                out_dir.mkdir(parents=True, exist_ok=True)
                suffix = "json" if args.json else "md"
                (out_dir / f"diff.{suffix}").write_text(text, encoding="utf-8")
                print(f"[{name}] {out_dir / f'diff.{suffix}'}")
            else:
                print(text)
        if args.json and args.out is None:
            if len(names) > 1:
                print(json.dumps(results, ensure_ascii=False, indent=2))
            elif results:
                print(json.dumps(results[0], ensure_ascii=False, indent=2))
        return code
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
