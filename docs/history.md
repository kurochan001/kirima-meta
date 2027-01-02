# kirima-meta の変更履歴

[English](history.en.md) · [現在の README](../README.ja.md) · [操作ガイド](usage.md) · [ロードマップ](roadmap.md)

過去の README に記載していた対象数、基準版、実装状況を、`main` に反映された日付の新しい順にまとめました。当時の手順を確認するには表の「README」を開いてください。現在の同期方法は[操作ガイド](usage.md#はじめかた)にあります。

## 管理対象と基準版の推移

| 日付 | 主な変更 | 管理対象 | 基準版（収録数） | 当時の資料 |
|---|---|---:|---|---|
| 2027-01-02 | 実用性評価のサンプル kirimasim-riscv-soc を 22 件目として追加。次の基準版で収録 | 22 | [`2027.01.0`](https://github.com/kurochan001/kirima-meta/blob/1336534ab07e20dad234c7dcc377dbc53f3fafd3/manifest.lock.json) (21) | [README](https://github.com/kurochan001/kirima-meta/blob/1336534ab07e20dad234c7dcc377dbc53f3fafd3/README.ja.md) |
| 2027-01-01 | kirima-db と kirima-lint を含む 21 件の基準版 `2027.01.0` を記録 | 21 | [`2027.01.0`](https://github.com/kurochan001/kirima-meta/blob/a75f8ef9b5bbd1ec58385b63059a0dda1ad0f654/manifest.lock.json) (21) | [README](https://github.com/kurochan001/kirima-meta/blob/a75f8ef9b5bbd1ec58385b63059a0dda1ad0f654/README.ja.md) |
| 2026-12-30 | kirima-lint を 21 件目として追加。kirima-db と kirima-lint は次の基準版で収録 | 21 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/1fed03bfa86a25a8e71ad798819f6f061a48ae8d/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/1fed03bfa86a25a8e71ad798819f6f061a48ae8d/README.ja.md) |
| 2026-12-30 | 変更履歴と操作ガイドを分離し、kirima-db M1c を構成図に反映 | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/60572ae3b4ff7cab9acaae3989237158ca450557/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/60572ae3b4ff7cab9acaae3989237158ca450557/README.ja.md) |
| 2026-12-30 | 依存先の固定版を照合する `pins`、単体テスト CI、Linux 環境、`regress_min` を追加 | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/2205a0572a2b6351732fedaedb0f4d1d12ebb4b9/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/2205a0572a2b6351732fedaedb0f4d1d12ebb4b9/README.ja.md) |
| 2026-12-30 | kirima-meta の `main` への通常の直接 push を許可。エージェントは人の依頼時のみ実行 | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/1e7d909ef746cb1ae917a7463eb2601301179b18/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/1e7d909ef746cb1ae917a7463eb2601301179b18/README.ja.md) |
| 2026-12-30 | 実行データベース kirima-db を追加（[#18](https://github.com/kurochan001/kirima-meta/pull/18)） | 20 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/5aa7f5b229fc368b027bc15ac951eccdcde0541c/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/5aa7f5b229fc368b027bc15ac951eccdcde0541c/README.ja.md) |
| 2026-12-30 | DDR4 検証の kirimasim-uvm-ddr を含む版を記録 | 19 | [`2026.12.3`](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.lock.json) (19) | [README](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/README.ja.md) |
| 2026-12-27 | UVM 案件キットを生成する kirimasim-uvm-builder を含む版を記録 | 18 | [`2026.12.2`](https://github.com/kurochan001/kirima-meta/blob/6f4ea1473c6852a0336979c882890cbe940ccd0e/manifest.lock.json) (18) | [README](https://github.com/kurochan001/kirima-meta/blob/6f4ea1473c6852a0336979c882890cbe940ccd0e/README.ja.md) |
| 2026-12-27 | フォーマル検証、UVM、VS Code の 6 件を追加 | 17 | [`2026.12.1`](https://github.com/kurochan001/kirima-meta/blob/fd1ac94e246124292f196a069f3f28ad0ede2c0d/manifest.lock.json) (11) | [README](https://github.com/kurochan001/kirima-meta/blob/fd1ac94e246124292f196a069f3f28ad0ede2c0d/README.ja.md) |
| 2026-12-13 | カバレッジ分析の kirimasim-unr を含む版を記録 | 11 | [`2026.12.1`](https://github.com/kurochan001/kirima-meta/blob/b0da79695d9199122cf5a9d8840fe8ccd28cb1c6/manifest.lock.json) (11) | [README](https://github.com/kurochan001/kirima-meta/blob/b0da79695d9199122cf5a9d8840fe8ccd28cb1c6/README.ja.md) |
| 2026-12-10 | 初回公開。台帳、同期、ビルド、ローカルのレビューを提供 | 10 | [`2026.12.0`](https://github.com/kurochan001/kirima-meta/blob/73439e4082d2359e792a07902896053b74eb8adc/manifest.lock.json) (10) | [README](https://github.com/kurochan001/kirima-meta/blob/73439e4082d2359e792a07902896053b74eb8adc/README.md) |

表の基準版はすべて未検証です。台帳への追加と基準版の記録は別々に行うため、両者の件数が異なる時期があります。[仕様の改訂履歴](../SPEC.md#改訂履歴)

## 旧 README の実行データベースの説明

[当時の構成図](https://github.com/kurochan001/kirima-meta/blob/2205a0572a2b6351732fedaedb0f4d1d12ebb4b9/docs/diagrams/related-repositories.svg)には、M1b で使えた 2 通りの取り込みを載せていました。`kirima-db make` は kirimasim の単独実行の結果を読み、`kirima-db regress` は kirimasim-regress の回帰結果から試行ごとに `.ksdb` を作成します。[現在の構成図](../README.ja.md#全体構成)には、M1c で加わった形式検証と UNR の結果の取り込みも載せています。

## 2026.12.2 から 2026.12.3 への変更

DDR が 1 件加わり、既存の 9 件が更新され、9 件は同じ版を維持しました。kirima-db はどちらにも含まれません。表の SHA は先頭 8 文字です。

| リポジトリ | 2026.12.3 | 2026.12.2 |
|---|---|---|
| slang | `9ab65473` (`kirimasim-93c005b9-15`) | `03ba7172` (`kirimasim-93c005b9-14`) |
| kirimasim | `7bcf3120` | `8b889348` |
| kirimaspice | `f8c608d7` | `80f78845` |
| kirimasim-ams | `533031e3` | 変更なし |
| kirimasim-fmi | `d5ee92c9` | 変更なし |
| kirimasim-regress | `33024fa0` | 変更なし |
| kirimasim-unr | `cf3d3e5e` | 変更なし |
| kirimasim-formal | `7f1b31b3` | 変更なし |
| kirimasim-formal-native | `ea9a90ea` | `138922bf` |
| kirimasim-formal-tests | `c9e3f43b` | 変更なし |
| kirimasim-tests | `6b210529` | `376fa94f` |
| kirimasim-uvm-tests | `d0658e66` | `d70d4cfe` |
| kirima-uvm | `4ca20fd9` | 変更なし |
| kirimasim-uvm-template | `acbef59d` | `fae6a85e` |
| kirimasim-uvm-builder | `00df755e` | 変更なし |
| kirimasim-uvm-ddr | `3f59f81e` | 新規 |
| kirimasim-vscode | `b90b03bb` | `4330615b` |
| kirimasim-bench | `4dcde25a` | 変更なし |
| lsi-verification-handbook | `affc0b2e` | `0461961b` |

## 以前の調査で参照した版

2026-12-24 の一覧には、当時の slang フォーク `kirimasim-93c005b9-5` の 58 パッチ、kirimasim の変更履歴の 0.7.2 と当時の最新タグ `v0.7.1`、kirimaspice `v0.0.1` を記載していました。[当時のパッチ台帳](https://github.com/kurochan001/kirima-meta/blob/60572ae3b4ff7cab9acaae3989237158ca450557/tracking/slang-patches.toml)と[現在の台帳](../tracking/slang-patches.toml)で追加分を確認できます。新しい版は[リポジトリ一覧](repositories.md#一覧)で確認してください。

## 各リポジトリの記述の更新

対象が 17 になって古くなる記述は、2026-12-24 に各リポジトリの `main` で日英とも直しました。

| リポジトリ | 直した記述 | コミット |
|---|---|---|
| kirimasim | README の管理対象の数、フォーマル検証・UVM・VS Code の 6 リポジトリの表、構成図 | [ed5e3c2f](https://github.com/kurochan001/kirimasim/commit/ed5e3c2f) |
| kirimasim-formal | README と構成図の管理範囲 | [7f1b31b](https://github.com/kurochan001/kirimasim-formal/commit/7f1b31b) |
| kirimasim-formal-native | 登録済みの記録、kirimasim と slang の固定版が違うこと、構成図 | [0590be8](https://github.com/kurochan001/kirimasim-formal-native/commit/0590be8) |
| kirimasim-formal-tests | `docs/related-repositories`、`docs/spec`、構成図の kirima-meta との関係 | [c9e3f43](https://github.com/kurochan001/kirimasim-formal-tests/commit/c9e3f43) |
| kirimasim-unr | README と構成図の管理範囲。構成図に検証器の行を追加 | [cf3d3e5](https://github.com/kurochan001/kirimasim-unr/commit/cf3d3e5) |
| kirimasim-uvm-template | 計画 0.36 と引き継ぎに登録の決定を記録 | [9258676](https://github.com/kurochan001/kirimasim-uvm-template/commit/9258676) |
