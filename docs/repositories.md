# 管理対象リポジトリの一覧と連携

[English](repositories.en.md) · [README](../README.ja.md) · [ロードマップ](roadmap.md) · [統合仕様書](../SPEC.md)

2026-12-24 に、各リポジトリの `main` を読んで書きました。kirimasim-uvm-builder は 2026-12-27 に読みました。段階や件数は各リポジトリの README と計画書によるもので、kirima-meta で実行して確かめた結果ではありません。正本は、対象の一覧が [manifest.toml](../manifest.toml)、各ツールの段階がそれぞれのリポジトリです。

## 全体構成

![kirima-meta が管理する 18 リポジトリと、上流の slang・InFormal の関係](diagrams/related-repositories.svg)

kurochan001 の公開リポジトリのうち、kirima-meta 自身を除く 18 件すべてを管理します（2026-12-27 時点）。`kirima` で始まる 16 件と、`kurochan001/slang`、`lsi-verification-handbook` です。

## 一覧

| 分野 | リポジトリ | 役割 | 現在の段階 | 次の段階 |
|---|---|---|---|---|
| フロントエンド | [slang](https://github.com/kurochan001/slang) | 上流 slang のフォーク | 上流 `93c005b9` に独自パッチ 58 件（タグ `kirimasim-93c005b9-5`） | 上流への報告（55 件を保留中） |
| 中核 | [kirimasim](https://github.com/kurochan001/kirimasim) | SystemVerilog シミュレータ | P0〜P7 を完了。README の最新版は 0.7.2 | P15（同期 RTL の高速化）と P16（アサーションと言語の残り）が進行中 |
| 中核 | [kirimaspice](https://github.com/kurochan001/kirimaspice) | SPICE 回路シミュレータ | v0.0.1 を公開 | [TODO](https://github.com/kurochan001/kirimaspice/blob/main/TODO.ja.md) の素子モデルと互換性 |
| 混在信号 | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | kirimaspice との VPI ブリッジ | M1〜M5 を完了 | M6（土台と 0.1.0）が進行中 |
| 混在信号 | [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 の協調シミュレーションマスター | M0 を完了（モックのみ） | M1（FMU ファイルの読み込み） |
| 回帰 | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | 検証計画の実行と Excel 報告書 | M1 を受け入れ、M2〜M8 を実装（M3b の kirimasim 対応は待ち） | kirimasim の機能カバレッジ対応 |
| カバレッジ | [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | 未達のカバレッジ点の分類 | U0〜U3c、U4a（レジスタのトグル） | U4b（式・条件）、U4c（FSM） |
| フォーマル | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | InFormal のフォーク。有界モデル検査の CLI | P1 を完了 | P2（多ビットと同期 FIFO） |
| フォーマル | [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | slang と Z3 による独自の検査器 | P1.1 を完了。P2 の例題を検証し、P3 と k 帰納法（試験機能）を実装中 | P3 の対応範囲の拡張 |
| フォーマル | [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | 2 つの検査器の共通仕様と試験 | 共通仕様 0.2。通常の 13 試験群 | 共通仕様 0.3 案 |
| 適合テスト | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | IEEE 1800-2023 の適合テスト | 23,135 本（2026-12-17 の図） | 人による期待値の照合 |
| 適合テスト | [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | IEEE 1800.2-2020 の適合テスト | 2,829 件。M4 を進行中 | 範囲と分母の承認 |
| UVM | [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | Accellera UVM 2020.3.2 をもとにした UVM ライブラリ | C0（モードの切り替え）を完了。修正モードは M1 と、M2 の MASK・ABORT を修正 | 互換モードの高速化（C1〜C3）と M2 の残り |
| UVM | [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | UVM 検証環境のテンプレート | 0.0.0（プレリリース）。M0〜M8 は GitHub での試行 2 件を除いて終了 | M9 の終わりに 0.1.0 |
| UVM | [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | ブラウザだけで UVM 案件のキット（ZIP）を作るオフラインのページ | ブラウザでの生成、テンプレートとの連携、画面の自動試験を実装。タグはまだない | VS Code での通し試験（Linux、macOS、WSL2） |
| 操作画面 | [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | VS Code 拡張 | V0〜V2 を受け入れ | 統合デバッグ（kirimasim の P14） |
| 測定 | [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | シミュレータの速度とメモリの比較 | M1 の仕組みと 5 種のシミュレータ。公開した計測結果はまだない | 計測のやり直し |
| 手引き | [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | LSI 検証の手引きと動く RTL の例 | 公開中 | — |

kirimasim 0.7.2 は変更履歴に 2026-12-24 の日付で載っていますが、調べた時点でタグ `v0.7.2` はなく、最新のタグは `v0.7.1` でした。

## 依存関係とビルド順

![manifest.toml の depends_on から求めた 5 段のビルド順](diagrams/build-order.svg)

`meta.py build` は、依存するリポジトリを先に処理します。同じ順位はリポジトリ名の順です。[仕様](../SPEC.md#41-バージョンビルド整合性管理)

| `build` | `meta.py build` の動作 | 対象 |
|---|---|---|
| `cmake` | CMake で構成してビルドする | slang、kirimasim、kirimaspice、kirimasim-ams、kirimasim-formal-native |
| `python` | `compileall` で構文だけ確かめる | kirimasim-fmi、kirimasim-regress、kirimasim-unr、kirimasim-formal-tests、kirimasim-uvm-template、kirimasim-uvm-builder |
| `none` | 何もしない | kirimasim-formal、kirima-uvm、kirimasim-vscode、kirimasim-tests、kirimasim-uvm-tests、kirimasim-bench、lsi-verification-handbook |

- kirimasim-formal は Rust 1.100.0 と単体の CaDiCaL が必要です。CaDiCaL がなくてもコンパイルは通り、使えない検査器ができるため、既定のビルドには入れていません。Phase 2b の `formal_min` で環境ごと用意します。
- kirimasim-vscode の `npm ci` は、基準 clone の中に `node_modules` を作ります。Phase 2b の `vscode_check` では、専用の worktree で実行します。
- kirimasim-uvm-builder の `make standalone` は、リポジトリの中の `dist/standalone.html` を作り直します。基準 clone を書き換えないよう、`compileall` だけにしています。
- kirimasim-formal-native の既定のビルドは、slang と Z3 をソースからビルドするので時間がかかります。

## 受け渡すファイルの形式

リポジトリの間では、名前と版の付いた JSON（一部は TOML）を受け渡します。形式を変えると読む側が止まるので、横断レビューではこの表を基準にします。書く側と読む側は、各リポジトリのコードにある形式名を検索して調べました（テストを除く）。

| 形式 | 書く側 | 読む側 |
|---|---|---|
| `kirimasim.result/1` | kirimasim | regress、unr、uvm-template、vscode |
| `kirimasim.coverage/1` | kirimasim | unr、uvm-template、vscode、lsi-verification-handbook |
| `kirimasim.introspect/1` | kirimasim | unr、uvm-template、vscode |
| `kirimasim-unr.targets/1` | kirimasim（`unr-targets`）、unr の試作ツール | unr、uvm-template |
| `kirimasim-formal/1` | kirimasim-formal、kirimasim-formal-native | formal-tests、unr、uvm-template、vscode |
| `kirimasim-regress.formal/1` | unr、uvm-template | regress |
| `kirimasim-regress.results/1`、`.regression/1` | regress | uvm-template、vscode |
| `kirimasim-unr.report/1`、`.points/1`、`.manifest/1` | unr | vscode |
| `kirimasim-uvm-template.create/1` | uvm-template | vscode、uvm-builder |
| `kirimasim-uvm-template.project/1`（TOML） | uvm-template | vscode、uvm-builder |
| `kirimasim-uvm-template.sim/1`（TOML） | uvm-template、uvm-builder | uvm-template |

形式のほかに、VPI、kirimaspice の C API、コマンドの引数と終了値も境界です。

![重点監視する 9 つの境界と、対応するスモークテスト](diagrams/interfaces.svg)

境界ごとの検査項目は [SPEC 2.2](../SPEC.md#22-重点監視する-9-つの境界) にあります。

## 各リポジトリが固定している版

各リポジトリは、使う相手の版をそれぞれ決めています。kirima-meta の lock とは別に決まるので、食い違いが起こります。

| 固定する側 | 相手 | 版 | 決めている場所 |
|---|---|---|---|
| kirimasim | slang | `kirimasim-93c005b9-5`（`56f69139`） | `cmake/Dependencies.cmake` |
| kirimasim-formal-native | slang | `kirimasim-8970e0b1-1`（`1340a98f`） | `CMakeLists.txt` |
| kirimasim-formal-native | formal-tests | `43058a89` | `.github/workflows/native.yml` |
| kirimasim-formal-tests | kirimasim | `2772e55f` | `versions.json` |
| kirimasim-formal-tests | formal、formal-native | `97fcdeb5`、`2d85e596` | `versions.json` |
| kirimasim-ams | kirimasim | `v0.5.0`（`ec31382c`）。Nightly は `main` | `.github/workflows/ci.yml`、`nightly.yml` |
| kirimasim-ams | kirimaspice | `60c52d5b`。Nightly は `main` | 同上 |
| kirimasim-bench | kirimasim | `v0.6.1`（`fe2d808d`） | `simulators/lock.toml` |
| kirimasim-uvm-template | kirimasim | `v0.7.1`（`e7a1e0c8`） | `tools.lock.json` |
| kirimasim-uvm-template | formal、formal-native | `5cca4536`、`1cecfc14` | `tools.lock.json` |
| kirimasim-uvm-template | regress、unr、vscode | `ee3f6afd`、`c29566a7`、`19292db8` | `tools.lock.json` |
| kirimasim-uvm-builder | kirimasim-uvm-template | `1f7377a7` | `.github/workflows/ci.yml` |
| kirimasim-uvm-builder | kirimasim | `v0.7.1`（配布バイナリ） | 同上 |
| kirimasim-uvm-tests、kirima-uvm、kirimasim-uvm-template、kirimasim-uvm-builder | Accellera UVM | 2020.3.2 | `third_party/uvm.lock`、`tools.lock.json` など |

この表から、次の食い違いが分かります。

- slang が 2 つの版に分かれています。 kirimasim は 2026-12-17 の上流を基底にした版へ移りましたが、kirimasim-formal-native は前の版のままです。既存の kirimasim のビルドを使う手順（`KIRIMASIM_BUILD`）は、slang の SHA が一致しないと設定時に止まります。
- kirimasim の版が 4 つに分かれています。 CI で固定している版は `v0.5.0`、`v0.6.1`、`2772e55f`、`v0.7.1` です。
- 2 つの検査器の版が、formal-tests と uvm-template で違います。 共通試験に合格した版と、テンプレートが使う版が同じではありません。

版の違いは、それだけでは誤りではありません。検証済みの組み合わせを決めるには、同じ版の組で結合テストを通す必要があります。版を集めて並べる検査は、Phase 2a の `meta.py pins` として計画しています。[ロードマップ](roadmap.md#phase-2a中核の結合検証)

## 現在の lock との差

スイート `2026.12.1` は 11 リポジトリを記録した、未検証の baseline です。追加した 7 リポジトリの記録はまだありません。

| リポジトリ | lock | 2026-12-24 の `main` | 差（コミット数） |
|---|---|---|---:|
| slang | `kirimasim-8970e0b1-1` | `kirimasim-93c005b9-5` | 基底が違う |
| kirimasim | `2fc029a5` | `1a0fe8ab` | 835 |
| kirimaspice | `7db2292d` | `da6d0feb` | 245 |
| kirimasim-uvm-tests | `ba8736a2` | `8af47fc7` | 159 |
| kirimasim-unr | `45876d97` | `d7987d87` | 109 |
| kirimasim-tests | `c1bfecce` | `92f5cbe6` | 49 |
| kirimasim-bench | `0ac85b59` | `972fc398` | 32 |
| kirimasim-regress | `3d72b5d9` | `ee3f6afd` | 7 |
| kirimasim-ams、kirimasim-fmi、lsi-verification-handbook | — | lock と同じ | 0 |
| kirimasim-formal | 記録なし | `5cca4536` | — |
| kirimasim-formal-native | 記録なし | `1746812b` | — |
| kirimasim-formal-tests | 記録なし | `3ea7dbf6` | — |
| kirima-uvm | 記録なし | `b690bd44` | — |
| kirimasim-uvm-template | 記録なし | `1c39c8a3` | — |
| kirimasim-vscode | 記録なし | `cbd4c20c` | — |
| kirimasim-uvm-builder | 記録なし | `00df755e`（2026-12-27 に確認） | — |

最新の差は `python3 scripts/meta.py status --fetch` で確かめられます。新しい baseline の作り方は[ロードマップ](roadmap.md#新しい-baseline-を記録する手順)にあります。

## 指示ファイルと自動検査

[SPEC 5.2](../SPEC.md#52-指示ファイルの統一4-ツール共通) は、`AGENTS.md` を正本にする構成を標準としています。実装を任せる Phase 2c までに、不足をそろえます。

| リポジトリ | `AGENTS.md` | `CLAUDE.md` | push・PR の CI | 定期実行 |
|---|:---:|:---:|:---:|---|
| kirimasim | ○ | ○ | ○ | 毎日 |
| kirimaspice | ○ | ○ | ○ | 毎日 |
| kirimasim-ams | ○ | ○ | ○ | 毎日 |
| kirimasim-fmi | ○ | ○ | ○ | — |
| kirimasim-regress | ○ | ○ | ○ | — |
| kirimasim-bench | ○ | ○ | ○ | — |
| kirimasim-uvm-template | ○ | ○ | ○ | 毎日、週次（kirimasim の `main`） |
| kirimasim-uvm-builder | ○ | — | ○ | — |
| kirimasim-unr | — | ○ | — | — |
| kirimasim-formal | — | — | ○ | 週次（上流の確認） |
| kirimasim-formal-native | — | ○ | ○ | — |
| kirimasim-formal-tests | — | ○ | ○ | — |
| kirimasim-vscode | — | ○ | ○ | — |
| lsi-verification-handbook | — | ○ | ○ | 毎日 |
| kirimasim-tests | — | — | ○ | 毎日、週次（速度） |
| kirimasim-uvm-tests | — | — | ○ | 毎日、週次 |
| kirima-uvm | — | — | ○ | — |
| slang | — | — | 上流のまま | — |

- kirimasim-formal は、上流の検査が `CLAUDE.md` を追跡対象外とするため、決まりを `HANDOFF.md` に置いています。
- kirimasim-unr には GitHub Actions がなく、手元の `check.sh` で確かめています。

## リポジトリを追加・変更するとき

1. [manifest.toml](../manifest.toml) に `[repos.<名前>]` を加える。`depends_on` には、実行やビルドで使うリポジトリを書く。
2. [README](../README.ja.md)、[SPEC 2.1](../SPEC.md#21-管理対象一覧)、[AGENTS.md](../AGENTS.md)、この文書の一覧と、`docs/diagrams/` の構成図・ビルド順の図を日英とも直す。
3. 必要なら `agents/config.toml` に、実装やレビューを任せるノードの条件を加える。
4. `python3 -m unittest discover -s tests/unit` を実行する。一覧と図に manifest のリポジトリ名が抜けていると、`test_docs_cover_manifest.py` が失敗する。
5. マージの後、人が `meta.py sync --latest` と `meta.py lock --baseline` で新しい baseline を記録する。
