# kirima-meta のロードマップ

[English](roadmap.en.md) · [README](../README.ja.md) · [リポジトリの一覧と連携](repositories.md) · [統合仕様書](../SPEC.md)

2026-12-30 時点の計画です。段階の定義と完了条件は [SPEC 12 章](../SPEC.md#12-段階的導入ロードマップ) を正とし、ここには作業の順序と、始める前に要るものを書きます。日付は約束していません。

![Phase 1 から Phase 3 までの 5 段階。Phase 1 は進行中](diagrams/roadmap.svg)

## 計画を見直した理由

当初の 11 件にフォーマル検証、UVM、VS Code の 6 件を追加し、2026-12-27 に kirimasim-uvm-builder を加えました。2026-12-30 に実用性評価のサンプル kirimasim-uvm-ddr を追加し、続いて実行データベース kirima-db を加えました。管理対象は計 20 件です。

- 結合テストの対象が、シミュレータと混在信号に加えて、検査器、カバレッジ分析、UVM ライブラリ、検証環境に広がりました。必要なツールも Rust、CaDiCaL、Z3、Node.js が増えています。
- Phase 2 に全部を入れると、最初の検証済み lock までが遠くなります。そこで Phase 2 を 3 つに分け、今ある 11 リポジトリの中核を先に検証します。
- 各リポジトリが固定している版が分かれてきました。特に slang は 2 つの版に分かれています。版の食い違いの検査を、結合テストと同じ段階に入れます。[今の食い違い](repositories.md#各リポジトリが固定している版)

## Phase 1：台帳・診断・レビュー

状態：進行中です。

| 項目 | 状態 | 残っていること |
|---|---|---|
| 台帳、同期、ビルド、baseline | 完了 | — |
| Claude Code と Codex CLI の読み取り専用レビュー | 完了 | — |
| kirima-meta の main の保護 | 完了 | 各リポジトリとリリースタグの設定は未確認 |
| 17 リポジトリへの拡張 | 完了 | — |
| kirimasim-uvm-builder の追加（18 件） | 完了 | — |
| 18 件の baseline | 完了（スイート `2026.12.2`、2026-12-27、18 件） | — |
| kirimasim-uvm-ddr の追加と 19 件の baseline | 完了（スイート `2026.12.3`、2026-12-30） | — |
| kirima-db の追加（20 件） | 台帳に登録済み | マージ後に人が 20 件の baseline を記録する |
| 全リポジトリのレビューを 1 回 | 未着手 | 公開してよい記録を `reviews/logs/` に載せる |

### 新しい baseline を記録する手順

管理対象を変えたときなど、新しい baseline が必要になったら人が手元で実行します。エージェントは `lock` を実行しません。2026-12-30 にスイート `2026.12.3` を記録しました。

```bash
python3 scripts/meta.py doctor
python3 scripts/meta.py sync --latest
python3 scripts/meta.py status
python3 scripts/meta.py build --dry-run
python3 scripts/meta.py lock --baseline --suite-version <次の版>
```

- slang は、`manifest.toml` のブランチ `kirimasim/93c005b9` の先頭がタグの付いたコミットであることを確かめます。2026-12-30 は、先頭がタグ `kirimasim-93c005b9-15` と同じでした。先頭が進んでいたら、`--ref slang=<タグ>` でタグに合わせます。

### 最初の全件レビュー

対象が 20 件になり、`--kind all` では 40 タスクになります。使用量を見ながら、分野ごとに分けて実行します。

| 回 | 対象 | 主に見ること |
|---:|---|---|
| 1 | slang、kirimasim、kirimasim-formal-native | フロントエンドの版と差分 |
| 2 | kirimaspice、kirimasim-ams、kirimasim-fmi | C API、VPI、時刻同期 |
| 3 | kirimasim-formal、kirimasim-formal-tests、kirimasim-unr | 判定の意味と終了値、`kirimasim-formal/1` |
| 4 | kirimasim-regress、kirima-db、kirimasim-uvm-template、kirimasim-uvm-builder、kirimasim-vscode | 結果とカバレッジの形式、回帰の各試行と `.ksdb` の対応、`dv.py create` の契約の読み書き |
| 5 | kirima-uvm、kirimasim-tests、kirimasim-uvm-tests、kirimasim-bench、lsi-verification-handbook | 期待値の根拠、件数の表記、手順の再現性 |
| 6 | kirimasim-uvm-ddr | DDR4 検証で見つかった不具合や性能上の課題の再現条件、回避策、各ツールの Issue との対応 |

## Phase 2a：中核の結合検証

最初の検証済み lock を作る段階です。

| 項目 | 内容 | 先に要るもの |
|---|---|---|
| 標準環境 | `env/Dockerfile`。GCC / Clang、CMake、Python、Icarus Verilog | — |
| 単体テストの CI | kirima-meta の `tests/unit` を PR ごとに実行 | — |
| 版の食い違いの検査 | `meta.py pins`。各リポジトリの固定版を集め、lock と並べて表示する | 読むファイルの一覧（[今の表](repositories.md#各リポジトリが固定している版)） |
| 中核のスモーク | `ams_kirimasim`、`ams_iverilog`、`regress_min`、`handbook_all` | 標準環境 |
| 検証と lock | `meta.py verify`、`lock --verified-run`、`cleanup`。lock に、通過したスモークの名前を記録する項目を加える | 中核のスモーク |
| Locked の CI | manifest と lock を変える PR で結合ビルドとスモーク | 検証と lock |

完了条件：Linux と macOS で中核のスモークを通し、検証済みの lock を 1 つ作ること。追加した領域の 9 リポジトリは SHA だけを記録し、どのスモークで確かめたかを lock から読めるようにします。

## Phase 2b：追加した領域への拡大

スモークには、各リポジトリにすでにある検査をそのまま使います。kirima-meta に期待値を書き写しません。

| スモーク | 使う検査 | 合格の条件 | 追加で要る環境 |
|---|---|---|---|
| `formal_min` | kirimasim-formal-tests の `./check.sh`（7 条件、42 実行） | 判定、証拠 26 件、反例の再生 6 組が期待どおり | Rust 1.100.0、CaDiCaL、Tcl 8.6、Z3 |
| `unr_min` | kirimasim-unr の `./check.sh`（`KIRIMASIM`、`FORK`、`NATIVE` を指定） | 到達例の再生まで合格 | `formal_min` と同じ |
| `uvm_min` | kirimasim-uvm-tests の短いセット（31 件） | 公式版と、Kirima UVM の互換モードで判定が同じ | Accellera UVM 2020.3.2（別途取得） |
| `template_smoke` | kirimasim-uvm-template の `dv.py doctor` と `dv.py sim --test t_smoke` | `pass t_smoke` と表示 | 同上 |
| `vscode_check` | kirimasim-vscode の `npm ci` と `./check.sh` | 合格 | Node.js 24 |

ほかに、slang 上流の週次監視（`check-slang-upstream.py`）と、`main` の先頭どうしの週次結合検証を入れます。kirimasim-formal は、自分の週次ワークフローで InFormal の更新を確認しているので、kirima-meta では重ねて監視しません。

完了条件：20 リポジトリを含む検証済みの lock を作ること。

## Phase 2c：実装の協調

- SSH でのタスク実行、Codex CLI の `implement`、OpenCode アダプタ
- 1 つのリポジトリでの実装を安定させてから、複数リポジトリの DAG 実行と自動修復へ進む
- `AGENTS.md` がないリポジトリの整備（[今の状況](repositories.md#指示ファイルと自動検査)）
- 定期レビューの Issue 起票

完了条件：kirimaspice → kirimasim-ams の 2 段で、実装、結合スモーク、PR、マージ後の検証、lock までを 1 周できること。

## Phase 3：品質の推移・FMI

- 適合率と性能の集計、退行の判定。kirimasim-tests と kirimasim-uvm-tests は毎晩の結果を `results` ブランチに公開しているので、そこから読む
- `fmi_min`。kirimasim-ams の M14〜M16 が FMU を作り、kirimasim-fmi の M5 がそれを動かしてから有効にする
- antigravity アダプタ、patch-relay、横断 ADR の運用

完了条件：月次の集計で退行の判定が誤報なく動き、antigravity によるドキュメントレビューを 1 回通せること。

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

残りは、kirimasim の `docs/COMPATIBILITY` にある基準版です。新しい lock の後に直します。

kirimasim の README と構成図は、kirimasim-uvm-builder、kirimasim-uvm-ddr、kirima-db の追加を踏まえて kirimasim 側で確認します。kirima-meta からは書き込みません。

## 決めること

- slang の版をそろえるか。kirimasim-formal-native を `kirimasim-93c005b9-15` へ移すか、2 つの版を続けるか
- kirimaspice の C API に版の番号を置くか。今の `transient.h` には版を表すマクロも関数もなく、`capi = "1"` は `manifest.toml` の宣言だけです
- `uvm_min` で使う Accellera UVM の取得を、CI で自動にするか、手元に置いたものを使うか
- 20 リポジトリの必須プラットフォーム。kirimasim-formal の README が確認済みとしているのは Linux x86-64 だけです

ほかの未決事項は [SPEC 14 章](../SPEC.md#14-未決事項) にあります。
