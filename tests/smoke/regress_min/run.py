"""ハンドブックの Icarus 用の例を回帰ツールで実行し、結果と Excel 報告書を確認する。"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "scripts"))
from lib import exitcodes as ec  # noqa: E402


def check_results(folder: Path, expected: set[str]) -> None:
    """終了コードだけでは、空の回帰や一部だけの成功を検出できない。"""
    seen = set()
    with (folder / "results.jsonl").open(encoding="utf-8") as rows:
        for line in rows:
            row = json.loads(line)
            if not isinstance(row, dict) or row.get("schema") != "kirimasim-regress.results/1":
                raise ValueError("results.jsonl の形式が不正です")
            if row.get("kind") != "test":
                continue
            name = row.get("test")
            if not isinstance(name, str) or name in seen or row.get("class") != "pass":
                raise ValueError(f"試験名が不正、重複、または不合格です: {name!r}")
            seen.add(name)
    if not expected or seen != expected:
        raise ValueError(f"計画と結果が一致しません（予定 {len(expected)} 件、実行 {len(seen)} 件）")
    with zipfile.ZipFile(folder / "report.xlsx") as book:
        files = book.namelist()
        if ("xl/workbook.xml" not in files or not any(f.startswith("xl/worksheets/sheet") for f in files)
                or book.testzip() is not None):
            raise ValueError("report.xlsx のブックまたはワークシートを読めません")


def smoke(regress: Path, handbook: Path, out: Path, all_icarus: bool) -> None:
    # 対象側の生成器と判定規則を使い、テストの件数や期待値をここに複製しない。
    generator = regress / "examples/lsi-verification-handbook/make_plan.py"
    for source in (generator, regress / "src/kirimasim_regress/__main__.py", handbook / "tools/regressions.json"):
        if not source.is_file():
            raise ValueError(f"検証に必要なファイルがありません: {source}")
    env = dict(os.environ, PYTHONPATH=str(regress / "src"), PYTHONDONTWRITEBYTECODE="1")
    plan = out / "plan.json"
    results = out / "results"
    subprocess.run([sys.executable, generator, "--lsi", handbook, "--examples", "icarus",
                    "--command-timeout", "180",
                    "--out", plan], check=True, cwd=out, env=env, timeout=60)
    data = json.loads(plan.read_text(encoding="utf-8"))
    names = [test["name"] for item in data["item"] for test in item["test"]]
    if not names or not all(isinstance(n, str) and n for n in names) or len(set(names)) != len(names):
        raise ValueError("計画が空か、テスト名が不正または重複しています")
    selected = names if all_icarus else names[:1]
    args = [] if all_icarus else ["--test", selected[0]]
    cli = [sys.executable, "-m", "kirimasim_regress"]
    run = subprocess.run([*cli, "run", plan, "--root", handbook, "--out", results,
                          "--backend", "local", "--jobs", "2", *args],
                         cwd=out, env=env, timeout=1800 if all_icarus else 240)
    # 一部の例が失敗しても、回帰が記録されていれば報告書を残す。
    if run.returncode and not (results / "results.jsonl").is_file():
        run.check_returncode()
    subprocess.run([*cli, "report", results], check=True, cwd=out, env=env, timeout=90)
    run.check_returncode()
    check_results(results, set(selected))
    print(f"{len(selected)} 件が合格し、Excel 報告書を確認しました")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regress", type=Path, required=True, help="kirimasim-regress の検証用コピー")
    parser.add_argument("--handbook", type=Path, required=True, help="lsi-verification-handbook の検証用コピー")
    parser.add_argument("--all-icarus", action="store_true", help="先頭 1 件から Icarus 用の全件へ広げる")
    try:
        args = parser.parse_args()
    except SystemExit as exc:
        return ec.INTERNAL_ERROR if exc.code else ec.OK
    try:
        runs = ROOT / "runs"
        runs.mkdir(exist_ok=True)
        out = Path(tempfile.mkdtemp(dir=runs, prefix="regress-min-"))
        print(f"実行記録: {out}", flush=True)
        smoke(args.regress.resolve(), args.handbook.resolve(), out, args.all_icarus)
    except subprocess.TimeoutExpired as exc:
        print(f"時間切れ: {exc}", file=sys.stderr)
        return ec.TIMEOUT
    except (OSError, ValueError, TypeError, KeyError, subprocess.CalledProcessError, zipfile.BadZipFile) as exc:
        print(f"検査失敗: {exc}", file=sys.stderr)
        return ec.CHECK_FAILED
    return ec.OK


if __name__ == "__main__":
    sys.exit(main())
