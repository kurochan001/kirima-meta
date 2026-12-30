# kirima-meta

[English](README.md) · [操作ガイド](docs/usage.md) · [リポジトリ一覧](docs/repositories.md) · [ロードマップ](docs/roadmap.md) · [変更履歴](docs/history.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.11 以上](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](#必要なもの)
[![既定ノードは macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![読み取り専用レビューは Claude Code と Codex CLI に対応](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#定期レビューの使い方)
[![管理対象は 21 リポジトリ](https://img.shields.io/badge/repositories-21-19564e)](docs/repositories.md)
[![ライセンスは Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

kirima-meta は、SystemVerilog、SPICE、UVM、形式検証などに使う **21 リポジトリ**をまとめて管理します。各ツールのソースは元のリポジトリにあり、ここから版の確認、同期、依存順のビルド、コードと文書の読み取り専用レビューを行えます。

コード、テスト、文書の作成とレビューに AI を利用しています。仕様と変更の採否は人が決めます。[AI 開発方針](AI_POLICY.ja.md) · [管理対象 21 件の方針 1.1 と CI](docs/ai-policy.md)

商用シミュレータや比較・検証用の商用プログラムは実行・比較・リバースエンジニアリングをせず、出力も使いません。報告には規格の節番号と自作の再現例を添え、これらの製品の結果は第三者のものや匿名化した要約も含めて除いてください。[Issue の種類を選ぶ](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [投稿時の注意](AI_POLICY.ja.md#商用シミュレータと商用プログラム)

## 現在の状況

2026-12-30 現在、[管理台帳](manifest.toml)の 21 件のうち **19 件**が[基準版 `2026.12.3`](manifest.lock.json) に記録されています。`kirima-db` と `kirima-lint` は未収録です。この基準版は未検証で、組み合わせの動作保証はありません。

| 項目 | 状況 |
|---|---|
| 中核ツールの公開版 | [kirimasim v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) · [kirimaspice v0.0.5](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.5) · [基準版に記録したコミット](docs/repositories.md#現在の-lock-との差) |
| Phase 1 | 全 21 件の基準版の記録と初回のコード・文書レビューが進行中。[手順](docs/roadmap.md#最初の全件レビュー) · [関連 Issue #19](https://github.com/kurochan001/kirima-meta/issues/19) |
| Phase 2a | `meta.py pins`、[単体テストの CI](.github/workflows/unit.yml)、[Linux 環境](env/Dockerfile)、[最小の回帰テスト](#最小の回帰テスト) を利用可能 |
| 既知の問題 | [実行権限のないランナーで回帰の集計が途切れる](https://github.com/kurochan001/kirimasim-regress/issues/6) · [`--runs` が回帰結果のサブディレクトリや単一ファイルの `.ksdb` を見落とす](https://github.com/kurochan001/kirima-db/issues/1) |

## はじめかた

### 必要なもの

管理 CLI は Python 3.11 以上の標準ライブラリと Git で動きます。[既定の設定](nodes.toml)は macOS arm64 用です。環境が異なる場合は[ノードの設定](docs/usage.md#はじめかた)を先に行ってください。

kirima-meta のルートで次を実行します。`sync` は作業用ディレクトリに基準 clone を作成・更新します。未収録の `kirima-db` と `kirima-lint` には、それぞれ `--ref` で取得先を指定します。残り 19 件には基準版を使います。

```bash
python3 scripts/meta.py doctor
python3 scripts/meta.py sync --locked --ref kirima-db=origin/main --ref kirima-lint=origin/main
python3 scripts/meta.py status
python3 scripts/meta.py pins
python3 scripts/meta.py build --dry-run
```

`origin/main` は更新されるため、結果を再現するには `status` で確認した 2 件のコミットを控え、次回の同期ではそれぞれの `origin/main` を該当する SHA に置き換えます。[同期とビルドの手順](docs/usage.md#はじめかた) · [コマンド一覧](docs/usage.md#コマンド)

個人設定、認証情報、実行ログは公開しないでください。取得したコードを実行する前に、[安全上の注意](SECURITY.md)を確認してください。

## 全体構成

![21 リポジトリの関係。kirima-lint は静的検査の仕様検討中。kirima-db は単独実行、回帰、形式検証と UNR の結果を読み取る](docs/diagrams/related-repositories.svg)

青緑の枠内が管理対象です。矢印は、各ツールが何を利用するかを示します。右下の [kirima-db M1c](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.ja.md#形式検証の結果を取り込む) では、`make` で単独実行、`regress` で回帰、`formal` で形式検証と UNR の保存済み結果を取り込めます。[受け渡すファイルの形式](docs/repositories.md#受け渡すファイルの形式)

| 分野 | リポジトリ | できること |
|---|---|---|
| 中核 | [kirimasim](https://github.com/kurochan001/kirimasim)、[kirimaspice](https://github.com/kurochan001/kirimaspice)、[slang のフォーク](https://github.com/kurochan001/slang) | SystemVerilog と SPICE のシミュレーション |
| 静的検査 | [kirima-lint](https://github.com/kurochan001/kirima-lint) | RTL とテストベンチの誤りを実行前に見つける診断を[検討中（P0）](https://github.com/kurochan001/kirima-lint/blob/3c0a5d44c71e22a8503d3f7172b44c4d57b513ef/docs/PLAN.ja.md)。実行ファイルは未提供 |
| 混在信号・協調 | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams)、[kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | デジタルとアナログの接続、FMI 3 の協調シミュレーション |
| 回帰とカバレッジ | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress)、[kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | 検証計画の実行と報告、未達カバレッジの分類 |
| 実行データベース | [kirima-db](https://github.com/kurochan001/kirima-db) | 単独実行・回帰・形式検証・UNR の結果を `.ksdb` に保存し、失敗の原因を調べる |
| フォーマル検証 | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal)、[kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native)、[kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | 方式の違う 2 つの有界モデル検査器と、共通の試験 |
| UVM と操作画面 | [kirima-uvm](https://github.com/kurochan001/kirima-uvm)、[kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template)、[kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder)、[kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | UVM ライブラリ、検証環境のテンプレート、ブラウザで作る UVM 案件キット、VS Code での実行と結果の比較 |
| 実用性評価 | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | AXI4 ポートを持つ DDR4 メモリコントローラを実務に近い UVM 環境で検証し、kirimasim シリーズの[不具合・不足機能・性能上の課題](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.ja.md#ツールに足りないこと)を洗い出す |
| テスト・測定・手引き | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests)、[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests)、[kirimasim-bench](https://github.com/kurochan001/kirimasim-bench)、[lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | 規格の適合テスト、性能の比較、動く RTL の例 |

## 依存先の固定版を確認する

`status` は各 clone の HEAD と基準版を比較します。`pins` は各ツールが依存先に指定した版を読みます。たとえば、`python3 scripts/meta.py pins --repo kirimasim-ams` でブリッジが使うシミュレータの版を確認できます。[結果の読み方](docs/usage.md#依存先の固定版を確認する)

## 定期レビューの使い方

`python3 scripts/dispatch.py review --repo kirimasim --since v0.7.5 --kind all --dry-run` でコードと文書の点検資料を作れます。外部 CLI は起動しません。本実行の前に、対象のソースや資料を外部サービスへ送信できることを人が確認します。[レビュー手順](docs/usage.md#定期レビューの使い方) · [Codex CLI の設定](docs/usage.md#codex-cli-を選ぶ) · [公開範囲と安全上の注意](SECURITY.md)

## テスト

`python3 -m unittest discover -s tests/unit` で単体テストを実行します。GitHub Actions では PR と `main` への push 時に Linux と macOS で実行します。[最新の実行結果](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)

`python3 scripts/check_ai_policy.py --shared` で日英の方針と参照を確認できます。管理対象では 20 件で計 84 の Issue フォームを利用できます。slang は Issues が無効です。[AI 方針の CI](.github/workflows/ai-policy.yml) では新規コミットのトレーラーも検査します。

### 最小の回帰テスト

[`regress_min`](tests/smoke/regress_min/run.py) はハンドブックの Icarus 用テストを先頭から 1 件実行し、合否と Excel 報告書を確認します。`--all-icarus` で Icarus 用の全件を選択できます。[環境の準備と実行例](docs/usage.md#最小の回帰テスト)

## 関連資料

[統合仕様書](SPEC.md) · [AI を使う検証の評価案](docs/ai-verification-review.md) · [開発の引き継ぎ](HANDOFF.md) · [ファイル構成](docs/usage.md#ファイル構成)

## ライセンス

本リポジトリ独自のコードと文書には、別記のない限り [Apache License 2.0 with LLVM Exceptions](LICENSE) が適用されます。管理対象のライセンスは各リポジトリで確認してください。
