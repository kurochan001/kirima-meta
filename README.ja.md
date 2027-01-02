# kirima-meta

コード、テスト、文書の作成とレビューに AI を利用しています。仕様と変更の採否は人が決めます。[AI 開発方針](AI_POLICY.ja.md)

[English](README.md)

[操作ガイド](docs/usage.md) · [リポジトリ一覧](docs/repositories.md) · [ロードマップ](docs/roadmap.md) · [変更履歴](docs/history.md) · [管理対象 23 件の方針 1.1 と CI](docs/ai-policy.md)

[![Unit tests](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml/badge.svg?branch=main)](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)
[![Python 3.12 以上](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](#必要なもの)
[![既定ノードは macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![読み取り専用レビューは Claude Code と Codex CLI に対応](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#定期レビューの使い方)
[![管理対象は 23 リポジトリ](https://img.shields.io/badge/repositories-23-19564e)](docs/repositories.md)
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

kirima-meta は、SystemVerilog、SPICE、UVM、形式検証などに使う **23 リポジトリ**をまとめて管理します。各ツールのソースは元のリポジトリにあり、ここから版の確認、同期、依存順のビルド、コードと文書の読み取り専用レビューを行えます。

報告には規格や仕様の節番号と自作の最小例を添えてください。[Issue の種類を選ぶ](https://github.com/kurochan001/kirima-meta/issues/new/choose) · [投稿時の注意](AI_POLICY.ja.md#商用シミュレータおよびその他の商用edaツールの取り扱い)

## 現在の状況

[基準版 `2027.01.0`](manifest.lock.json) は、[管理台帳](manifest.toml)の 23 件のうち、**21 件**のリビジョンを記録しています。初回レビューの対象を再現するための構成です。2027-01-02 に加えた kirimasim-riscv-soc と kirimasim-lec は、次の基準版で収録します。結合検証は完了していません。

| 項目 | 状況 |
|---|---|
| Phase 1 | 21 件の基準版を記録済み（kirimasim-riscv-soc と kirimasim-lec は次の基準版で収録）。初回のコード・文書レビューが進行中。[手順](docs/roadmap.md#最初の全件レビュー) · [関連 Issue #19](https://github.com/kurochan001/kirima-meta/issues/19) |
| Phase 2a | `meta.py pins`、[単体テストの CI](.github/workflows/unit.yml)、[Linux 環境](env/Dockerfile)、[最小の回帰テスト](#最小の回帰テスト) を利用可能 |

## 管理リポジトリの状況

[6時間ごとに確認](https://github.com/kurochan001/kirima-meta/actions/workflows/update-repository-status.yml)し、内容が変わったときに更新します。未解決の Issue のうち、`bug` ラベル付きの件数を Bug 欄に示します。どちらも PR を除き、数字から一覧を開けます。

[AI 方針の合格条件と自動検査の限界](docs/ai-policy.md#ai-方針の合格条件) · [表の集計方法](docs/usage.md#リポジトリ状況表)

<!-- repository-status:start -->
最終更新 2027-01-02 06:44 UTC

22 リポジトリで未解決の Issue **49 件**（うち Bug **3 件**）

AI 方針の検査：23 リポジトリすべて 🟢 合格

| リポジトリ | 未解決 | Bug | 最新 SHA | 更新日 (UTC) | 公開版 | CI | Nightly | 基準版との差 |
|---|---:|---:|---|---|---|---|---|---:|
| [slang](https://github.com/kurochan001/slang) | 無効 | 無効 | [0c4a0836](https://github.com/kurochan001/slang/commit/0c4a08369b33b9f40447a9b667f1122f60522ac4) | 2027-01-01 | — | — | — | +8 |
| [kirimasim](https://github.com/kurochan001/kirimasim) | [19](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [c281ce03](https://github.com/kurochan001/kirimasim/commit/c281ce033956a5e19904e294a6904098b857a3a6) | 2027-01-02 | [v0.7.6](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.6) | [🟡 実行中](https://github.com/kurochan001/kirimasim/actions/runs/53250985966) | [🟠 中断](https://github.com/kurochan001/kirimasim/actions/runs/53217839861) 01-01 | +51 |
| [kirima-lint](https://github.com/kurochan001/kirima-lint) | [1](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-lint/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [d1abedcc](https://github.com/kurochan001/kirima-lint/commit/d1abedcc05213a26c7aa54cf376892fb061d3032) | 2027-01-02 | — | [🟡 実行中](https://github.com/kurochan001/kirima-lint/actions/runs/53260262279) | — | +32 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice) | [0](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimaspice/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [19ac83c8](https://github.com/kurochan001/kirimaspice/commit/19ac83c829e741f4331e6bf7054f457cda55e571) | 2027-01-02 | [v0.0.6](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.6) | [🟢 合格](https://github.com/kurochan001/kirimaspice/actions/runs/53256312732) | [🟢 合格](https://github.com/kurochan001/kirimaspice/actions/runs/53216957873) 01-01 | +136 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | [1](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-ams/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [43b7f1d5](https://github.com/kurochan001/kirimasim-ams/commit/43b7f1d52ec0e45044f1698fe929bef0ab7194af) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-ams/actions/runs/53066202255) | [🔴 失敗](https://github.com/kurochan001/kirimasim-ams/actions/runs/53226094493) 01-02 | +8 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | [1](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-fmi/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [21cc20fd](https://github.com/kurochan001/kirimasim-fmi/commit/21cc20fde7adb4cd1ccfecbe3f0de0ba27dbfc02) | 2027-01-01 | — | [🔴 失敗](https://github.com/kurochan001/kirimasim-fmi/actions/runs/53065214838) | — | +8 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | [0](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-regress/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [5d1536e2](https://github.com/kurochan001/kirimasim-regress/commit/5d1536e2f02b07da66c40bd1dd0413d017dd95dc) | 2027-01-01 | [v0.1.0](https://github.com/kurochan001/kirimasim-regress/releases/tag/v0.1.0) | [🟢 合格](https://github.com/kurochan001/kirimasim-regress/actions/runs/53091031602) | — | +107 |
| [kirima-db](https://github.com/kurochan001/kirima-db) | [5](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirima-db/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [65d5a036](https://github.com/kurochan001/kirima-db/commit/65d5a036ac623ae456bb7e6072bb0aac2fb33c5e) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirima-db/actions/runs/53065208840) | — | +25 |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | [2](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-unr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [7cd0027c](https://github.com/kurochan001/kirimasim-unr/commit/7cd0027ca05a483d768d54be9ec715ce9b473667) | 2027-01-01 | — | — | — | +11 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | [5](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [abb2a68f](https://github.com/kurochan001/kirimasim-tests/commit/abb2a68fee4f34d56aa28942909766991d36ed12) | 2027-01-02 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-tests/actions/runs/53225102786) | [🟢 合格](https://github.com/kurochan001/kirimasim-tests/actions/runs/53225244057) 01-02 | +22 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | [1](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [801e229d](https://github.com/kurochan001/kirimasim-uvm-tests/commit/801e229d38be1baf1316bdf72c49604f139ee6c3) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53138965346) | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/53209349541) 01-01 | +23 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | [6](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/lsi-verification-handbook/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [81480a8a](https://github.com/kurochan001/lsi-verification-handbook/commit/81480a8a83a6ce6660d64795eb1ca3ef5bddae85) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/53145193807) | [🟢 合格](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/53218684520) 01-01 | +11 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | [2](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-bench/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [d7f87979](https://github.com/kurochan001/kirimasim-bench/commit/d7f87979fc46e8da34c8f2d5829cb507e3c0c137) | 2027-01-01 | — | [🔴 失敗](https://github.com/kurochan001/kirimasim-bench/actions/runs/53065277743) | — | +9 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | [2](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen) | [1](https://github.com/kurochan001/kirimasim-formal/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [0191ef29](https://github.com/kurochan001/kirimasim-formal/commit/0191ef29fd99a7664382962029be10d9a042c6d2) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-formal/actions/runs/53065215097) | — | +41 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-native/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [53a09319](https://github.com/kurochan001/kirimasim-formal-native/commit/53a093192449bf4f9884d19cdf17d32e09c01b77) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/53065215641) | — | +19 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-formal-tests/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [88848a9e](https://github.com/kurochan001/kirimasim-formal-tests/commit/88848a9ee311709b66500d273586b8f6f8f50b9e) | 2027-01-01 | — | — | — | +27 |
| [kirimasim-lec](https://github.com/kurochan001/kirimasim-lec) | [0](https://github.com/kurochan001/kirimasim-lec/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-lec/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [e9a38af7](https://github.com/kurochan001/kirimasim-lec/commit/e9a38af7538e98d62a87b93e5ac53d5fe1b87cc0) | 2027-01-02 | — | [🟡 待機中](https://github.com/kurochan001/kirimasim-lec/actions/runs/53283217298) | — | 未収録 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirima-uvm/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [ea64f614](https://github.com/kurochan001/kirima-uvm/commit/ea64f614826a57aedfca7a62e0f690b1ccb32e29) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirima-uvm/actions/runs/53136053093) | — | +12 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-template/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [560d47cf](https://github.com/kurochan001/kirimasim-uvm-template/commit/560d47cf46e8723b152ce98564b1e285263ec348) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/53117164621) | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/53211761831) 01-01 | +80 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | [1](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-vscode/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [6bc26652](https://github.com/kurochan001/kirimasim-vscode/commit/6bc26652577654469a5c520b3a144976efcd227c) | 2027-01-01 | [v0.1.0](https://github.com/kurochan001/kirimasim-vscode/releases/tag/v0.1.0) | [🟢 合格](https://github.com/kurochan001/kirimasim-vscode/actions/runs/53066576529) | — | +36 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-builder/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [677cbd0d](https://github.com/kurochan001/kirimasim-uvm-builder/commit/677cbd0d17f40aec75dc6147f20ccf4b498b3f57) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/53065220832) | — | +11 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-uvm-ddr/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [6fb86044](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/6fb86044ababbdbfd36dc9e150e9c5ebe689586c) | 2027-01-01 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/53065278074) | [⚪ 対象外](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/53211602597) 01-01 | +12 |
| [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc) | [3](https://github.com/kurochan001/kirimasim-riscv-soc/issues?q=is%3Aissue+is%3Aopen) | [0](https://github.com/kurochan001/kirimasim-riscv-soc/issues?q=is%3Aissue+is%3Aopen+label%3Abug) | [1b6c1810](https://github.com/kurochan001/kirimasim-riscv-soc/commit/1b6c1810cb14a0a75cb757e86de162c49fcec6f4) | 2027-01-02 | — | [🟢 合格](https://github.com/kurochan001/kirimasim-riscv-soc/actions/runs/53259949965) | — | 未収録 |
<!-- repository-status:end -->

表の各行の CI と、表の上の AI 方針の行は、追従先の最新コミットに対する push 時の検査結果です。AI 方針は、合格以外のリポジトリだけを実行へのリンク付きで示します。Nightly は `nightly.yml` を追従ブランチで最後に定期実行した結果と、その実行日（UTC）で、最新コミットでの結果とは限りません。— は該当する公開版や検査がないことを示します。

基準版との差は、[基準版](manifest.lock.json)に記録したコミットから、追従ブランチの最新コミットまでに増えたコミット数です。基準版は、`meta.py lock --baseline` で記録した各リポジトリのコミットの組み合わせです。`+12` は 12 件進んでいること、`0` は基準版と同じコミットであることを示します。`+5 / −2` は履歴が分かれ、基準版の側にしかないコミットが 2 件あることを示します。未収録は、まだ基準版に入っていないリポジトリです。最新のコミットで次の基準版を記録すると、すべて `0` に戻ります。

## はじめかた

### 必要なもの

管理 CLI は Python 3.12 以上の標準ライブラリと Git で動きます。[既定の設定](nodes.toml)は macOS arm64 用です。環境が異なる場合は[ノードの設定](docs/usage.md#はじめかた)を先に行ってください。 [共通のバージョン要件](docs/runtime-requirements.md)を参照してください。

kirima-meta のルートで次を実行します。`sync --locked` は作業用ディレクトリに 23 件の基準 clone を作成・更新し、基準版にある 21 件を記録された版にそろえます。基準版にまだない kirimasim-riscv-soc と kirimasim-lec は、`--ref` で `main` の最新版を取得します。

```bash
python3 scripts/meta.py doctor
python3 scripts/meta.py sync --locked --ref kirimasim-riscv-soc=origin/main --ref kirimasim-lec=origin/main
python3 scripts/meta.py status
python3 scripts/meta.py pins
python3 scripts/meta.py build --dry-run
```

この 2 件を含む基準版を記録した後は、`--ref` を外します。`status` で各リポジトリの `HEAD` と記録された版が一致することを確認します。[同期とビルドの手順](docs/usage.md#はじめかた) · [コマンド一覧](docs/usage.md#コマンド)

個人設定、認証情報、実行ログは公開しないでください。取得したコードを実行する前に、[安全上の注意](SECURITY.md)を確認してください。

## 全体構成

![23 リポジトリの関係。kirima-lint はslang を使って RTL とテストベンチを静的に検査。kirima-db は単独実行、回帰、形式検証と UNR の結果を読み取る](docs/diagrams/related-repositories.svg)

青緑の枠内が管理対象です。矢印は、各ツールが何を利用するかを示します。右下の [kirima-db M1c](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.ja.md#形式検証の結果を取り込む) では、`make` で単独実行、`regress` で回帰、`formal` で形式検証と UNR の保存済み結果を取り込めます。[受け渡すファイルの形式](docs/repositories.md#受け渡すファイルの形式)

| 分野 | リポジトリ | できること |
|---|---|---|
| 中核 | [kirimasim](https://github.com/kurochan001/kirimasim)、[kirimaspice](https://github.com/kurochan001/kirimaspice)、[slang のフォーク](https://github.com/kurochan001/slang) | SystemVerilog と SPICE のシミュレーション |
| 静的検査 | [kirima-lint](https://github.com/kurochan001/kirima-lint) | [CLI](https://github.com/kurochan001/kirima-lint/blob/483382fa3447a78faeeae4c9eb28bfe1bced698c/README.ja.md) で RTL とテストベンチを静的に検査。基準版は slang `9ab65473` を使用 |
| 混在信号・協調 | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams)、[kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | デジタルとアナログの接続、FMI 3 の協調シミュレーション |
| 回帰とカバレッジ | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress)、[kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | 検証計画の実行と報告、未達カバレッジの分類 |
| 実行データベース | [kirima-db](https://github.com/kurochan001/kirima-db) | 単独実行・回帰・形式検証・UNR の結果を `.ksdb` に保存し、失敗の原因を調べる |
| フォーマル検証 | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal)、[kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native)、[kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | 方式の違う 2 つの有界モデル検査器と、共通の試験 |
| 等価性検証 | [kirimasim-lec](https://github.com/kurochan001/kirimasim-lec) | RTL とゲートネットリストの論理等価性を調べるツール。判定エンジンを開発中で、設計の比較はまだできない |
| UVM と操作画面 | [kirima-uvm](https://github.com/kurochan001/kirima-uvm)、[kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template)、[kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder)、[kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | UVM ライブラリ、検証環境のテンプレート、ブラウザで作る UVM 案件キット、VS Code での実行と結果の比較 |
| 実用性評価 | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | AXI4 ポートを持つ DDR4 メモリコントローラを実務に近い UVM 環境で検証し、kirimasim シリーズの[不具合・不足機能・性能上の課題](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.ja.md#ツールに足りないこと)を洗い出す |
| 実用性評価 | [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc) | Ibex（RV32）で FreeRTOS、CVA6（RV64）で xv6 と Linux を kirimasim 上で動かし、CPU と OS の規模でシリーズを試す |
| テスト・測定・手引き | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests)、[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests)、[kirimasim-bench](https://github.com/kurochan001/kirimasim-bench)、[lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | 規格の適合テスト、性能の比較、動く RTL の例 |

## 依存先の固定版を確認する

`status` は各 clone の HEAD と基準版を比較します。`pins` は各ツールが依存先に指定した版を読みます。たとえば、`python3 scripts/meta.py pins --repo kirimasim-ams` でブリッジが使うシミュレータの版を確認できます。[結果の読み方](docs/usage.md#依存先の固定版を確認する)

## 定期レビューの使い方

`python3 scripts/dispatch.py review --repo kirimasim --since v0.7.5 --kind all --dry-run` でコードと文書の点検資料を作れます。外部 CLI は起動しません。本実行の前に、対象のソースや資料を外部サービスへ送信できることを人が確認します。[レビュー手順](docs/usage.md#定期レビューの使い方) · [Codex CLI の設定](docs/usage.md#codex-cli-を選ぶ) · [公開範囲と安全上の注意](SECURITY.md)

## テスト

`python3 -m unittest discover -s tests/unit` で単体テストを実行します。GitHub Actions では PR と `main` への push 時に Linux と macOS で実行します。[最新の実行結果](https://github.com/kurochan001/kirima-meta/actions/workflows/unit.yml)

`python3 scripts/check_ai_policy.py --shared` で日英の方針と参照を確認できます。管理対象では 21 件で計 88 の Issue フォームを利用できます。slang は Issues が無効です。[AI 方針の CI](.github/workflows/ai-policy.yml) では新規コミットのトレーラーも検査します。

### 最小の回帰テスト

[`regress_min`](tests/smoke/regress_min/run.py) はハンドブックの Icarus 用テストを先頭から 1 件実行し、合否と Excel 報告書を確認します。`--all-icarus` で Icarus 用の全件を選択できます。[環境の準備と実行例](docs/usage.md#最小の回帰テスト)

## 関連資料

[統合仕様書](SPEC.md) · [AI を使う検証の評価案](docs/ai-verification-review.md) · [開発の引き継ぎ](HANDOFF.md) · [ファイル構成](docs/usage.md#ファイル構成)

## ライセンス

本リポジトリ独自のコードと文書には、別記のない限り [Apache License 2.0 with LLVM Exceptions](LICENSE) が適用されます。管理対象のライセンスは各リポジトリで確認してください。
