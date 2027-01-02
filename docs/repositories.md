# 管理対象リポジトリの一覧と連携

[English](repositories.en.md) · [README](../README.ja.md) · [ロードマップ](roadmap.md) · [統合仕様書](../SPEC.md)

2026-12-30 の一覧に、2027-01-01 の基準版と kirima-lint の状況、2027-01-02 に加えた kirimasim-riscv-soc と kirimasim-lec を反映しました。[管理台帳](../manifest.toml)で追従するブランチの資料をもとに、現在の段階と次の課題を示します。各プロジェクトの開発状況と、[基準版に記録したコミット](#現在の-lock-との差)は別に確認してください。[以前の調査と基準版の変更履歴](history.md)

## 全体構成

![kirima-meta が管理する 23 リポジトリと、上流の slang・InFormal の関係](diagrams/related-repositories.svg)

管理対象は `kirima` で始まる 21 件と、`kurochan001/slang`、`lsi-verification-handbook` の計 23 件です。

## 一覧

| 分野 | リポジトリ | 役割 | 調査時点の段階 | 次の段階 |
|---|---|---|---|---|
| フロントエンド | [slang](https://github.com/kurochan001/slang) | 上流 slang のフォーク | 上流 `93c005b9` に独自パッチ 88 件（タグ `kirimasim-93c005b9-15`） | [kirimasim の台帳](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/docs/notes/slang-patches.ja.md)と[転記版](../tracking/slang-patches.toml)の差を確認 |
| 中核 | [kirimasim](https://github.com/kurochan001/kirimasim) | SystemVerilog シミュレータ | [v0.7.5](https://github.com/kurochan001/kirimasim/releases/tag/v0.7.5) を公開。P0〜P7、P15、P16 を完了 | P17 の配列・構造体と P18 のテストベンチ高速化 |
| 中核 | [kirimaspice](https://github.com/kurochan001/kirimaspice) | SPICE 回路シミュレータ | [v0.0.5](https://github.com/kurochan001/kirimaspice/releases/tag/v0.0.5) を公開。過渡解析の一時停止と再開に対応 | [TODO](https://github.com/kurochan001/kirimaspice/blob/main/TODO.ja.md) の素子モデルと互換性 |
| 静的検査 | [kirima-lint](https://github.com/kurochan001/kirima-lint) | RTL やテストベンチで意図と違う動作を招く記述を実行前に指摘する | [CLI](https://github.com/kurochan001/kirima-lint/blob/483382fa3447a78faeeae4c9eb28bfe1bced698c/docs/PLAN.ja.md) を実装。[29 項目の検査状況](https://github.com/kurochan001/kirima-lint/blob/483382fa3447a78faeeae4c9eb28bfe1bced698c/docs/PITFALLS.ja.md) | 共通ビルドへの組み込みを検討 |
| 混在信号 | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams) | kirimaspice との VPI ブリッジ | M1〜M5 を完了 | M6（土台と 0.1.0）が進行中 |
| 混在信号 | [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | FMI 3 の協調シミュレーションマスター | M0 を完了（モックのみ） | M1（FMU ファイルの読み込み） |
| 回帰 | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress) | 検証計画の実行と Excel 報告書 | M0〜M8 を実装。kirimasim の機能カバレッジ集計にも対応 | [起動失敗時の集計](https://github.com/kurochan001/kirimasim-regress/issues/6)とチェックポイント連携 |
| 実行データベース | [kirima-db](https://github.com/kurochan001/kirima-db) | 保存済みの結果と証拠を `.ksdb` にまとめる | 単独実行（M1a）、回帰（M1b）、[形式検証と UNR（M1c）](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.ja.md#形式検証の結果を取り込む) の取り込みに対応 | [`--runs` の探索](https://github.com/kurochan001/kirima-db/issues/1)と[基準版への収録](https://github.com/kurochan001/kirima-meta/issues/19) |
| カバレッジ | [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | 未達のカバレッジ点の分類 | U0〜U3c、U4a（レジスタのトグル） | U4b（式・条件）、U4c（FSM） |
| フォーマル | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal) | InFormal のフォーク。有界モデル検査の CLI | P1 を完了 | P2（多ビットと同期 FIFO） |
| フォーマル | [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native) | slang と Z3 による独自の検査器 | P1.1 を完了。P2 の例題を検証し、P3 と k 帰納法（試験機能）を実装中 | P3 の対応範囲の拡張 |
| フォーマル | [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | 2 つの検査器の共通仕様と試験 | 共通仕様 0.2。通常の 13 試験群 | 共通仕様 0.3 案 |
| フォーマル | [kirimasim-lec](https://github.com/kurochan001/kirimasim-lec) | RTL とゲートネットリストの論理等価性を調べるツール | 比較は未実装。判定エンジンの土台（AIG、模擬、全列挙）と[乱択試験](https://github.com/kurochan001/kirimasim-lec/blob/e9a38af7538e98d62a87b93e5ac53d5fe1b87cc0/docs/development-plan.ja.md#e2判定エンジン)ができた | CaDiCaL の接続と SAT スイーピング |
| 適合テスト | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests) | IEEE 1800-2023 の適合テスト | 収録本数と要求カバレッジを [Nightly](https://github.com/kurochan001/kirimasim-tests/blob/results/README.ja.md) で更新 | 人による期待値の照合 |
| 適合テスト | [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests) | IEEE 1800.2-2020 の適合テスト | 2,829 件。M4 を進行中 | 範囲と分母の承認 |
| UVM | [kirima-uvm](https://github.com/kurochan001/kirima-uvm) | Accellera UVM 2020.3.2 をもとにした UVM ライブラリ | 互換モードと修正モードを提供。修正モードは 2,829 件中 2,620 件が一致（同プロジェクトの評価） | 残る差異の調査と互換モードの高速化 |
| UVM | [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template) | UVM 検証環境のテンプレート | `v0.0.0` をプレリリース。M9 の実装を公開 | M9 の完了確認と 0.1.0 の準備 |
| UVM | [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder) | ブラウザだけで UVM 案件のキット（ZIP）を作るオフラインのページ | ブラウザでの生成、テンプレートとの連携、画面の自動試験を実装。タグはまだない | VS Code での通し試験（Linux、macOS、WSL2） |
| 実用性評価 | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | DDR4 メモリコントローラの UVM 検証を通じて kirimasim シリーズの課題を洗い出すサンプル | [D6](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/HANDOFF.ja.md) 進行中。カバレッジとランダムな通信 | D7 以降で外部 DRAM モデルとの接続やチップトップでの検証へ |
| 実用性評価 | [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc) | RISC-V の SoC で FreeRTOS、xv6、Linux を動かし、CPU と OS の規模でシリーズを試すサンプル | Ibex の [M0〜M6](https://github.com/kurochan001/kirimasim-riscv-soc/blob/4dea778c7c480638c773c8510759f66cb26542a3/docs/IBEX.ja.md) と CVA6 の [M7a-1〜7](https://github.com/kurochan001/kirimasim-riscv-soc/blob/4dea778c7c480638c773c8510759f66cb26542a3/docs/CVA6.ja.md) を確認。xv6 と Linux はシェルの応答が未確認（Linux はカーネルの先頭命令まで） | [M8 のタイマー試験](https://github.com/kurochan001/kirimasim-riscv-soc/blob/4dea778c7c480638c773c8510759f66cb26542a3/docs/PLAN.ja.md#linux) |
| 操作画面 | [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | VS Code 拡張 | `v0.1.0` を公開。V0〜V2 を受け入れ | 統合デバッグ（kirimasim の P14） |
| 測定 | [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench) | シミュレータの速度とメモリの比較 | W1〜W4 に実行手順あり。W3 は UVM の 7 ケース | 計測のやり直しと結果の公開 |
| 手引き | [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | LSI 検証の手引きと動く RTL の例 | [kirimasim の事例](https://github.com/kurochan001/lsi-verification-handbook/blob/main/docs/case-study-kirimasim/README.ja.md)と RTL の例を公開 | [回帰テストとの連携](usage.md#最小の回帰テスト) |

`kirima-db` の M1c は [`6cdd2f1a`](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/USER_MANUAL.ja.md#形式検証の結果を取り込む) の手順で確認できます。`formal --report` は検査器や回帰の報告を、`formal --unr` は完了した解析のディレクトリを読み取ります。保存に成功しても、証明の成否や到達不能の判断は元の報告で確認します。

### DDR4 の検証で見つかった課題

kirimasim-uvm-ddr では、AXI4 ポートを持つ `ddr_mc` を題材に、実務に近い条件でツールが使えるかを確かめます。たとえば、DRAM モデルへの大量書き込みにかかる時間を測り、開いている行を狙う制約を自然に記述できるかを調べています。[ツールに足りないこと](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.ja.md#ツールに足りないこと)から、再現条件、回避策、関連する Issue をたどれます。

## 依存関係とビルド順

![manifest.toml の depends_on から求めた 5 段のビルド順](diagrams/build-order.svg)

`meta.py build` は、依存するリポジトリを先に処理します。同じ順位はリポジトリ名の順です。[仕様](../SPEC.md#41-バージョンビルド整合性管理)

| `build` | `meta.py build` の動作 | 対象 |
|---|---|---|
| `cmake` | CMake で構成してビルドする | slang、kirimasim、kirimaspice、kirimasim-ams、kirimasim-formal-native |
| `python` | `compileall` で構文だけ確かめる | kirimasim-fmi、kirimasim-regress、kirima-db、kirimasim-unr、kirimasim-formal-tests、kirimasim-uvm-template、kirimasim-uvm-builder、kirimasim-uvm-ddr、kirimasim-riscv-soc |
| `none` | 何もしない | kirima-lint、kirimasim-formal、kirimasim-lec、kirima-uvm、kirimasim-vscode、kirimasim-tests、kirimasim-uvm-tests、kirimasim-bench、lsi-verification-handbook |

- kirima-lint の [CMake 設定](https://github.com/kurochan001/kirima-lint/blob/483382fa3447a78faeeae4c9eb28bfe1bced698c/CMakeLists.txt) は slang `9ab65473` を直接取得します。管理台帳では P0 のままなので、`meta.py build` と共通スモークの対象外です。
- kirima-db の `make`、`regress`、`formal` は保存済みの出力を読みます。`formal` は検査器や kirimasim-unr を起動しないので、ビルド順は変わりません。`meta.py build` は Python の構文だけを確認します。Python と C++ の読み手の比較には C++20 コンパイラと zlib が必要です。
- kirimasim-formal は Rust 1.100.0 と単体の CaDiCaL が必要です。CaDiCaL がなくてもコンパイルは通り、使えない検査器ができるため、既定のビルドには入れていません。Phase 2b の `formal_min` で環境ごと用意します。
- kirimasim-lec は C++26 でビルドし、CMake 3.30 以上と、GCC 14 以上か Clang 19 以上が必要です。[env/Dockerfile](../env/Dockerfile) が使う Ubuntu 24.04 の標準の版では足りないため、既定のビルドには入れていません。
- kirimasim-vscode の `npm ci` は、基準 clone の中に `node_modules` を作ります。Phase 2b の `vscode_check` では、専用の worktree で実行します。
- kirimasim-uvm-builder の `make standalone` は、リポジトリの中の `dist/standalone.html` を作り直します。基準 clone を書き換えないよう、`compileall` だけにしています。
- kirimasim-uvm-ddr は kirimasim-uvm-template から作成済みです。検証には kirimasim、regress、unr、2 つのフォーマル検査器を使います。テンプレートの再取得は不要です。kirimasim-vscode は回路図の再生成に使います。`meta.py build` では Python の構文だけを確認し、シミュレーションや回帰は実行しません。
- kirimasim-riscv-soc は、`KIRIMASIM` か PATH にある kirimasim で RTL を実行します。`make ci` は kirimasim を使わずに、文書と単体テストを検査します。外部の CPU RTL は実行時に取得し、リポジトリには含みません。xv6 と Linux の起動は長時間の試験として案件側で実行し、`meta.py build` では Python の構文だけを確認します。
- kirimasim-formal-native の既定のビルドは、slang と Z3 をソースからビルドするので時間がかかります。

## 受け渡すファイルの形式

表中の短縮名は `kirimasim-` を省いたものです。JSON と TOML の形式名を実装やマニュアルと照合しました。kirima-db の形式検証と UNR の行には M1c の取り込みを含めています。

| 形式 | 書く側 | 読む側 |
|---|---|---|
| `kirimasim.result/1` | kirimasim | kirima-db、regress、unr、uvm-template、uvm-ddr、vscode |
| `kirimasim.coverage/1` | kirimasim | kirima-db（添付）、unr、uvm-template、uvm-ddr、vscode、lsi-verification-handbook |
| `kirimasim.introspect/1` | kirimasim | kirima-db、unr、uvm-template、uvm-ddr、vscode |
| `kirimasim-unr.targets/1` | kirimasim（`unr-targets`）、unr の試作ツール、uvm-ddr | unr、uvm-template |
| `kirimasim-formal/1` | kirimasim-formal、kirimasim-formal-native | kirima-db、formal-tests、unr、uvm-template、uvm-ddr、vscode |
| `kirimasim-regress.formal/1` | unr、uvm-template、uvm-ddr | kirima-db、regress |
| `kirimasim-regress.results/1`、`.regression/1` | regress | kirima-db、uvm-template、uvm-ddr、vscode |
| `kirimasim-unr.report/1`、`.points/1`、`.manifest/1` | unr | kirima-db、vscode |
| `kirimasim-uvm-template.create/1` | uvm-template | vscode、uvm-builder |
| `kirimasim-uvm-template.project/1`（TOML） | uvm-template | vscode、uvm-builder、uvm-ddr |
| `kirimasim-uvm-template.sim/1`（TOML） | uvm-template、uvm-builder | uvm-template、uvm-ddr |

形式のほかに、VPI、kirimaspice の C API、コマンドの引数と終了値も境界です。

![重点監視する 9 つの境界と、対応するスモークテスト](diagrams/interfaces.svg)

境界ごとの検査項目は [SPEC 2.2](../SPEC.md#22-重点監視する-9-つの境界) にあります。

## 各リポジトリが固定している版

スイート `2027.01.0` のソースで、各リポジトリが指定する依存先の版を確認しました。これらの版は kirima-meta の lock と異なる場合があります。

| 固定する側 | 相手 | 版 | 決めている場所 |
|---|---|---|---|
| kirimasim | slang | `kirimasim-93c005b9-15`（`9ab65473`） | `cmake/Dependencies.cmake` |
| kirimasim-formal-native | slang | `kirimasim-8970e0b1-1`（`1340a98f`） | `CMakeLists.txt` |
| kirimasim-formal-native | formal-tests | `43058a89` | `.github/workflows/native.yml` |
| kirimasim-formal-tests | slang | `1340a98f` | `versions.json` |
| kirimasim-formal-tests | kirimasim | `2772e55f` | `versions.json` |
| kirimasim-formal-tests | formal、formal-native | `97fcdeb5`、`2d85e596` | `versions.json` |
| kirimasim-lec | CaDiCaL | 3.0.1（`c6073042`。`meta.py pins` の対象外） | `CMakeLists.txt` |
| kirimasim-ams | kirimasim | `v0.5.0`（`ec31382c`）。Nightly は `main` | `.github/workflows/ci.yml`、`nightly.yml` |
| kirimasim-ams | kirimaspice | `60c52d5b`。Nightly は `main` | 同上 |
| kirimasim-bench | kirimasim | `v0.7.1`（`e7a1e0c8`） | `simulators/lock.toml` |
| kirimasim-uvm-template | kirimasim | `v0.7.4`（`52b90da9`） | `tools.lock.json` |
| kirimasim-uvm-template | formal、formal-native | `5cca4536`、`1cecfc14` | `tools.lock.json` |
| kirimasim-uvm-template | regress、unr、vscode | `ee3f6afd`、`c29566a7`、`19292db8` | `tools.lock.json` |
| kirimasim-uvm-builder | kirimasim-uvm-template | `1f7377a7` | `.github/workflows/ci.yml` |
| kirimasim-uvm-builder | kirimasim | `v0.7.1`（配布バイナリ） | 同上 |
| kirimasim-uvm-ddr | kirimasim | `v0.7.5`（`632a8c0b`） | `tools.lock.json` |
| kirimasim-uvm-ddr | formal、formal-native | `5cca4536`、`1cecfc14` | `tools.lock.json` |
| kirimasim-uvm-ddr | regress、unr、vscode | `ee3f6afd`、`c29566a7`、`4330615b` | `tools.lock.json` |
| kirimasim-riscv-soc | kirimasim-bench | `b7fa8025`（Ibex RTL 一覧の出典。`meta.py pins` の対象外） | `rtl/ibex/sources.toml` |
| kirimasim-uvm-tests、kirima-uvm、kirimasim-uvm-template、kirimasim-uvm-builder、kirimasim-uvm-ddr | Accellera UVM | 2020.3.2 | `third_party/uvm.lock`、`tools.lock.json` など |
| kirimasim-riscv-soc | Accellera UVM | 2020.3.1（`78c06547`） | `tools/uvm_source.py` |

この表から、次の食い違いが分かります。

- slang が 2 つの版に分かれています。 kirimasim は 2026-12-17 の上流を基底にした版へ移りましたが、kirimasim-formal-native は前の版のままです。既存の kirimasim のビルドを使う手順（`KIRIMASIM_BUILD`）は、slang の SHA が一致しないと設定時に止まります。
- 表には kirimasim の固定版が 5 つあります。`v0.5.0`、`2772e55f`、`v0.7.1`、`v0.7.4` と、DDR が使う `v0.7.5` です。
- 2 つの検査器の版が、formal-tests と uvm-template で違います。 共通試験に合格した版と、テンプレートが使う版が同じではありません。
- Accellera UVM は、2020.3.2 と、kirimasim-riscv-soc が使う 2020.3.1 に分かれています。

kirimasim-riscv-soc は kirimasim の版を固定せず、`KIRIMASIM` か PATH にある実行ファイルを使います。2027-01-01 の実行記録では 0.7.5 でした。

版の違いは、それだけでは誤りではありません。検証済みの組み合わせを決めるには、同じ版の組で結合テストを通す必要があります。[`meta.py pins`](../README.ja.md#依存先の固定版を確認する) で、表のうち管理対象どうしの参照を lock と照合できます。外部の Accellera UVM は対象外です。[ロードマップ](roadmap.md#phase-2a中核の結合検証)

## 現在の lock との差

[スイート `2027.01.0`](../manifest.lock.json) は、slang フォークとほかの 20 件の版を記録した未検証の基準版です。前回の 19 件を維持し、kirima-db と kirima-lint を加えました。

記録した 21 件の再現には `python3 scripts/meta.py sync --locked --ref kirimasim-riscv-soc=origin/main --ref kirimasim-lec=origin/main` を使います。2027-01-02 に加えた kirimasim-riscv-soc と kirimasim-lec は基準版にないため、`--ref` で `main` の最新版を取得します。作業ツリーの状態は `python3 scripts/meta.py status` で確認します。

各リポジトリが指定する依存ツールの版はそのままです。たとえば、DDR の `tools.lock.json` は kirimasim `v0.7.5`（`632a8c0b`）を指定しています。今回の baseline は、それより 125 コミット先の `7bcf3120` を記録しています。

| リポジトリ | 基準版の SHA |
|---|---|
| slang | `9ab65473` (`kirimasim-93c005b9-15`) |
| kirimasim | `7bcf3120` |
| kirimaspice | `f8c608d7` |
| kirimasim-ams | `533031e3` |
| kirimasim-fmi | `d5ee92c9` |
| kirimasim-regress | `33024fa0` |
| kirima-lint | `483382fa` |
| kirima-db | `7a672557` |
| kirimasim-unr | `cf3d3e5e` |
| kirimasim-formal | `7f1b31b3` |
| kirimasim-formal-native | `ea9a90ea` |
| kirimasim-formal-tests | `c9e3f43b` |
| kirimasim-tests | `6b210529` |
| kirimasim-uvm-tests | `d0658e66` |
| kirima-uvm | `4ca20fd9` |
| kirimasim-uvm-template | `acbef59d` |
| kirimasim-uvm-builder | `00df755e` |
| kirimasim-uvm-ddr | `3f59f81e` |
| kirimasim-vscode | `b90b03bb` |
| kirimasim-bench | `4dcde25a` |
| lsi-verification-handbook | `affc0b2e` |
| kirimasim-riscv-soc | 未収録（2027-01-02 の `main` は `4dea778c`） |
| kirimasim-lec | 未収録（2027-01-02 の `main` は `e9a38af7`） |

最新の差は `python3 scripts/meta.py status --fetch` で確かめられます。新しい baseline の作り方は[ロードマップ](roadmap.md#新しい-baseline-を記録する手順)にあります。

## 指示ファイルと自動検査

[SPEC 5.2](../SPEC.md#52-指示ファイルの統一4-ツール共通) は `AGENTS.md` を正本とする構成を標準としています。すべての追従先に `AGENTS.md` と [AI 方針の CI](ai-policy.md) があります。Phase 2c までに、ビルド・テスト手順と境界ごとの制約の記載を点検します。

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
| kirima-db | ○ | ○ | ○ | 週次（macOS） |
| kirimasim-uvm-ddr | ○ | ○ | ○ | 毎日（`NIGHTLY=on`）、週次（`KIRIMASIM_MAIN=on`） |
| kirimasim-riscv-soc | ○ | ○ | ○ | — |
| kirima-lint | ○ | — | ○ | — |
| kirimasim-unr | ○ | ○ | 方針のみ | — |
| kirimasim-formal | ○ | — | ○ | 週次（上流の確認） |
| kirimasim-formal-native | ○ | ○ | ○ | — |
| kirimasim-formal-tests | ○ | ○ | ○ | — |
| kirimasim-lec | ○ | ○ | ○ | — |
| kirimasim-vscode | ○ | ○ | ○ | — |
| lsi-verification-handbook | ○ | ○ | ○ | 毎日 |
| kirimasim-tests | ○ | — | ○ | 毎日、週次（速度） |
| kirimasim-uvm-tests | ○ | — | ○ | 毎日、週次 |
| kirima-uvm | ○ | — | ○ | — |
| slang | ○ | — | 上流の検査と方針 | — |

- kirimasim-formal は、上流の検査が `CLAUDE.md` を追跡対象外とするため、決まりを `HANDOFF.md` に置いています。
- kirimasim-unr は、方針を GitHub Actions で、ツール本体を手元の `check.sh` で検査します。

## リポジトリを追加・変更するとき

1. [manifest.toml](../manifest.toml) に `[repos.<名前>]` を加える。`depends_on` には、実行やビルドで使うリポジトリを書く。
2. [README](../README.ja.md)、[SPEC 2.1](../SPEC.md#21-管理対象一覧)、[AGENTS.md](../AGENTS.md)、この文書の一覧と、`docs/diagrams/` の構成図・ビルド順の図を日英とも直す。
3. 必要なら `agents/config.toml` に、実装やレビューを任せるノードの条件を加える。
4. [AI 方針の導入手順](ai-policy.md)に沿い、上流と固有の規定、日英の方針、README の開示、エージェントと寄稿者の手順、コミット検査の範囲を確認する。対象の版を確認してから採用を記録する。
5. `python3 -m unittest discover -s tests/unit` を実行する。一覧と図に manifest のリポジトリ名が抜けていると、`test_docs_cover_manifest.py` が失敗する。
6. 台帳の変更を `main` に反映した後、人が[新しい基準版を記録](roadmap.md#新しい-baseline-を記録する手順)する。日英の README、操作ガイド、一覧、仕様書、引き継ぎ、ロードマップと図を確認し、古い版についての記録を[変更履歴](history.md)へ移す。
