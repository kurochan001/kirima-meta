# kirima-meta

コード、テスト、文書の作成とレビューに AI を利用しています。仕様と変更の採否は人が決めます。[AI 開発方針](AI_POLICY.ja.md)

[English](README.md)

[操作ガイド](docs/usage.md) · [リポジトリ一覧](docs/repositories.md) · [ロードマップ](docs/roadmap.md) · [変更履歴](docs/history.md) · [管理対象 21 件の方針 1.1 と CI](docs/ai-policy.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.12 以上](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](#必要なもの)
[![既定ノードは macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![読み取り専用レビューは Claude Code と Codex CLI に対応](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#定期レビューの使い方)
[![管理対象は 21 リポジトリ](https://img.shields.io/badge/repositories-21-19564e)](docs/repositories.md)
[![ライセンスは Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

### 商用シミュレータおよびその他の商用EDAツールの取り扱い

商用製品のライセンス契約では、リバースエンジニアリング、競合製品の開発を目的とした利用、比較・評価結果の公開などが制限されている場合があります。

本プロジェクトでは、ライセンス契約への抵触を防ぎ、開発の独立性と検証の再現性を確保するため、個々の製品のライセンス条件にかかわらず、以下の行為を禁止します。

- 本プロジェクトの開発・調査・比較・検証を目的として、商用シミュレータやその他の商用EDAツールを実行すること
- これらの製品との動作・性能・実行結果の比較
- リバースエンジニアリングや内部動作の調査
- 上記の行為を第三者に依頼すること
- これらの製品の出力や診断情報を利用・投稿すること

第三者が取得した結果や、匿名化した抜粋・要約も禁止の対象です。ファイルの添付や外部リンクによる共有も禁止します。

実装や検証の根拠には、公開された規格・仕様、自作の最小再現例、解析解、独立した参照モデル、[プロジェクトが認めたオープンソースツール](docs/OPEN_SOURCE_TOOLS.ja.md)を使用してください。

## プロジェクトの概要

kirima-meta は、SystemVerilog、SPICE、UVM、形式検証などに使う **21 リポジトリ**をまとめて管理します。各ツールのソースは元のリポジトリにあり、ここから版の確認、同期、依存順のビルド、コードと文書の読み取り専用レビューを行えます。

報告には規格や仕様の節番号と自作の最小例を添えてください。[Issue の種類を選ぶ](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [投稿時の注意](AI_POLICY.ja.md#商用シミュレータおよびその他の商用edaツールの取り扱い)

## 現在の状況

2026-12-30 現在、[管理台帳](manifest.toml)の 21 件のうち **19 件**が[基準版 `2026.12.3`](manifest.lock.json) に記録されています。`kirima-db` と `kirima-lint` は未収録です。この基準版は未検証で、組み合わせの動作保証はありません。

| 項目 | 状況 |
|---|---|
| Phase 1 | 全 21 件の基準版の記録と初回のコード・文書レビューが進行中。[手順](docs/roadmap.md#最初の全件レビュー) · [関連 Issue #19](https://github.com/kurochan001/kirima-meta/issues/19) |
| Phase 2a | `meta.py pins`、[単体テストの CI](.github/workflows/unit.yml)、[Linux 環境](env/Dockerfile)、[最小の回帰テスト](#最小の回帰テスト) を利用可能 |

## 管理リポジトリの状況

[6時間ごとに確認](https://github.com/kurochan001/kirima-meta/actions/workflows/update-repository-status.yml)し、内容が変わったときに更新します。未解決の Issue のうち、`bug` ラベル付きの件数を Bug 欄に示します。どちらも PR を除き、数字から一覧を開けます。

[AI 方針の合格条件と自動検査の限界](docs/ai-policy.md#ai-方針の合格条件) · [表の集計方法](docs/usage.md#リポジトリ状況表)

<!-- repository-status:start -->
最終更新 2026-12-31 19:59 UTC

20 リポジトリで未解決の Issue **58 件**（うち Bug **5 件**）

| リポジトリ | 未解決 | Bug | 最新 SHA | 更新日 (UTC) | 公開版 | CI | AI 方針 | 基準版との差 |
|---|---:|---:|---|---|---|---|---|---:|
| [slang](https://github.com/kurochan001/slang) | 無効 | 無効 | [b143a320](https://github.com/kurochan001/slang/commit/b143a32024a26a16db5b421a8bc4736d271ae30f) | 2026-12-31 | — | — | [🟢 合格](https://github.com/kurochan001/slang/actions/runs/52956207391) | +6 |
| [kirimasim](https://github.com/kurochan001/kirimasim) | [24](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [ba3ac92a](https://github.com/kurochan001/kirimasim/commit/ba3ac92a1bf53382cd2ba72ad0336c95d40e13d1) | 2026-12-31 | [v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) | [🟢 合格](https://github.com/kurochan001/kirimasim/actions/runs/52953299381) | [🟢 合格](https://github.com/kurochan001/kirimasim/actions/runs/52953299425) | +22 |
| [kirima-lint](https://github.com/kurochan001/kirima-lint) | [1](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [311d8a1b](https://github.com/kurochan001/kirima-lint/commit/311d8a1b950863a483702d636c1260843675876a) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirima-lint/actions/runs/52956207496) | [🟢 合格](https://github.com/kurochan001/kirima-lint/actions/runs/52956207385) | 未収録 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | [1](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [7c84adfe](https://github.com/kurochan001/kirimaspice/commit/7c84adfe675edef0506dd88106bfdd05e919edf7) | 2026-12-31 | [v0.0.6](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.6) | [🟢 合格](https://github.com/kurochan001/kirimaspice/actions/runs/52973826584) | [🟢 合格](https://github.com/kurochan001/kirimaspice/actions/runs/52973826466) | +99 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | [1](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [dac61e38](https://github.com/kurochan001/kirimasim-ams/commit/dac61e3858587f8f998ea2ddb62a68808a8898ad) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-ams/actions/runs/52957658501) | [🟢 合格](https://github.com/kurochan001/kirimasim-ams/actions/runs/52957658514) | +6 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | [1](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [89717ea1](https://github.com/kurochan001/kirimasim-fmi/commit/89717ea1306094c789d9c54b035fb5fd9c43258b) | 2026-12-31 | — | [🔴 失敗](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52956213037) | [🟢 合格](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52956213105) | +6 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | [4](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [1245b1a6](https://github.com/kurochan001/kirimasim-regress/commit/1245b1a60436b78e3bf337f394321f9cc5849bc9) | 2026-12-31 | [v0.1.0](https://github.com/kurochan001/kirimasim-regress/releases/tag/v0.1.0) | [🟢 合格](https://github.com/kurochan001/kirimasim-regress/actions/runs/52968250736) | [🟢 合格](https://github.com/kurochan001/kirimasim-regress/actions/runs/52968250783) | +41 |
| [kirima-db](https://github.com/kurochan001/kirima-db) | [5](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [f63a42f8](https://github.com/kurochan001/kirima-db/commit/f63a42f8ada315ab176bd36047e51a96472a99b1) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirima-db/actions/runs/52956583452) | [🟢 合格](https://github.com/kurochan001/kirima-db/actions/runs/52956583609) | 未収録 |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | [1](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [aa35287f](https://github.com/kurochan001/kirimasim-unr/commit/aa35287f7e859558607df6a5b29c80a534af545a) | 2026-12-31 | — | — | [🟢 合格](https://github.com/kurochan001/kirimasim-unr/actions/runs/52956213173) | +8 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | [6](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [ecfba786](https://github.com/kurochan001/kirimasim-tests/commit/ecfba786c4a87dff14d461fb000d92884d2edd96) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-tests/actions/runs/52961589405) | [🟢 合格](https://github.com/kurochan001/kirimasim-tests/actions/runs/52961589365) | +17 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [cc07bf64](https://github.com/kurochan001/kirimasim-uvm-tests/commit/cc07bf641d064b895ce38ce71a12e47d77465e2b) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52956219312) | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52956219301) | +17 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | [7](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [51825af1](https://github.com/kurochan001/lsi-verification-handbook/commit/51825af1da9a60316ea4d1a7bcf5bb78c1f4d3e9) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52956220664) | [🟢 合格](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52956220601) | +7 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | [1](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [a403b990](https://github.com/kurochan001/kirimasim-bench/commit/a403b9901759e3acdd058ea9bf346be38c215eb5) | 2026-12-31 | — | [🔴 失敗](https://github.com/kurochan001/kirimasim-bench/actions/runs/52957609091) | [🟢 合格](https://github.com/kurochan001/kirimasim-bench/actions/runs/52957609002) | +6 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | [2](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [dd639681](https://github.com/kurochan001/kirimasim-formal/commit/dd639681d33512bde6359253f8a7bdf73141c724) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-formal/actions/runs/52956222926) | [🟢 合格](https://github.com/kurochan001/kirimasim-formal/actions/runs/52956222791) | +38 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [442a14bc](https://github.com/kurochan001/kirimasim-formal-native/commit/442a14bc54b947b3c97ed45b834feb04df8958b1) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52956225167) | [🟢 合格](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52956225225) | +16 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [472cd287](https://github.com/kurochan001/kirimasim-formal-tests/commit/472cd2870ee031991971e36c5abbc9a1ef7eeef7) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52956227345) | [🟢 合格](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52956227315) | +24 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | [2](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [aa61b108](https://github.com/kurochan001/kirima-uvm/commit/aa61b10845c5aa6dc19bb4e4d51761ddf1b5c998) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirima-uvm/actions/runs/52956229544) | [🟢 合格](https://github.com/kurochan001/kirima-uvm/actions/runs/52956229569) | +6 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | [1](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [815dd68a](https://github.com/kurochan001/kirimasim-uvm-template/commit/815dd68aad0f4cb80d6de794093b3d8b64ba9555) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52969241245) | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52969241211) | +22 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | [1](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [3702485c](https://github.com/kurochan001/kirimasim-vscode/commit/3702485c3667a5ddff7551bec6cba7c36c3f84fa) | 2026-12-31 | [v0.1.0](https://github.com/kurochan001/kirimasim-vscode/releases/tag/v0.1.0) | [🟢 合格](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52957605750) | [🟢 合格](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52957605737) | +33 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [0c475061](https://github.com/kurochan001/kirimasim-uvm-builder/commit/0c47506153e4876ed7e070e41a543b56800827d1) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52956733823) | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52956733875) | +8 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [4bb5481c](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/4bb5481cd59fb13ca2aeb978d14712426fbe6e3f) | 2026-12-31 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52966410692) | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52966410632) | +9 |
<!-- repository-status:end -->

CI と AI 方針は追従先の最新コミットに対する push 時の検査結果です。基準版との差は追加コミット数（分岐時は基準版側の件数も併記）です。— は該当する公開版や検査がないことを示します。

## はじめかた

### 必要なもの

管理 CLI は Python 3.12 以上の標準ライブラリと Git で動きます。[既定の設定](nodes.toml)は macOS arm64 用です。環境が異なる場合は[ノードの設定](docs/usage.md#はじめかた)を先に行ってください。 [共通のバージョン要件](docs/runtime-requirements.md)を参照してください。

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
