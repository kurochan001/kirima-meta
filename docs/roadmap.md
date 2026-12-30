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
| kirima-meta の main の保護 | 完了 | 各リポジトリとリリースタグの設定を点検済み。変更は管理者が判断する |
| 17 リポジトリへの拡張 | 完了 | — |
| kirimasim-uvm-builder の追加（18 件） | 完了 | — |
| 18 件の baseline | 完了（スイート `2026.12.2`、2026-12-27、18 件） | — |
| kirimasim-uvm-ddr の追加と 19 件の baseline | 完了（スイート `2026.12.3`、2026-12-30） | — |
| kirima-db の追加（20 件） | 台帳に登録済み | マージ後に人が 20 件の baseline を記録する |
| 全リポジトリのレビューを 1 回 | 進行中 | 公開してよい記録を `reviews/logs/` に載せる |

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
| 標準環境 | [env/Dockerfile](../env/Dockerfile) に GCC、Clang、CMake、Python、Icarus Verilog 13.0 を用意 | 実装済み |
| 単体テストの CI | [unit.yml](../.github/workflows/unit.yml) で PR と `main` への push ごとに `tests/unit` を実行 | 実装済み |
| 版の食い違いの検査 | `meta.py pins`。各リポジトリの固定版を集め、lock と並べて表示する | [一覧](repositories.md#各リポジトリが固定している版)の管理対象間の参照に対応済み |
| 中核のスモーク | [regress_min](../README.ja.md#最小の回帰テスト) を先行実装。残りは `ams_kirimasim`、`ams_iverilog`、`handbook_all` | 標準環境と各ツールの依存パッケージ |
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

## AI を使う開発の補強（提案）

状態：提案です。まだ承認されていません。承認した項目は、[SPEC 12 章](../SPEC.md#12-段階的導入ロードマップ) に反映してから始めます。

権限の分離、作業ごとのセッション分け、クリーンルーム、期待値の変更の承認（kirimasim の [check_expected_change.py](https://github.com/kurochan001/kirimasim/blob/main/tools/check_expected_change.py)）は、すでにあります。足りないのは、AI の出力を人が確かめた記録、AI がツールを使う入口、AI の作業を測る仕組みです。

「今の状態」は、2026-12-30 に公開中のリポジトリの文書、テストのヘッダ、コミットの trailer を読んで書きました。シミュレータや検査器は実行していません。

| 番号 | 項目 | 今の状態 | 完了条件 | 作業する場所 |
|---|---|---|---|---|
| A1 | 期待値を人が抜き取って確かめる | kirimasim-tests の期待値は、すべて AI が規格と照合したもの（`:spec_check: ai`）。抜き取りのツールはあるが、`coverage/human-review.json` に判定が 1 件もない | [最初の 62 本](#a1最初の-62-本)の判定を記録し、誤り率の上限を公開する | kirimasim-tests |
| A2 | AI の利用の記録をそろえる | `Assisted-by` の決まりが 6 リポジトリにない（kirima-uvm、kirimasim-tests、kirimasim-uvm-tests、kirimasim-uvm-builder、kirimasim-vscode、lsi-verification-handbook）。どれも 2026-12-15 以降のコミットに `Co-Authored-By` がある。モデル名の表記も分かれている（`claude-opus-5-5` と `Claude Opus 5.5` など）。定期レビューの Report は、モデルを `default` と記録する | 共通の決まりを kirima-meta に 1 つ置き、各リポジトリから参照する。`collect-diff.py` がモデルごとのコミット数を出し、Report に実際のモデル名が残る | kirima-meta、左の 6 リポジトリ |
| A3 | 診断を機械が読める形で出す | `--diag-format=json` は [CLI の仕様](https://github.com/kurochan001/kirimasim/blob/main/docs/spec/CLI.ja.md)にあるが、未実装 | エラーと警告の ID、位置、規格の節番号を JSON で読める | kirimasim |
| A4 | AI エージェントの入口を作る | kirimasim の [P14 の計画](https://github.com/kurochan001/kirimasim/blob/main/docs/notes/p14-integrated-debug-plan.ja.md#対象外)は、MCP サーバーを対象外とし、別の提案に回している。MCP サーバーがあるのは、InFormal から受け継いだ kirimasim-formal だけ | [条件](#a4入口の条件)を満たすサーバーで、DDR のミュータント 1 件の失敗を、結果ファイルから失敗した検査と時刻までたどれる | 新しいリポジトリ（仮称 kirima-mcp） |
| A5 | AI の作業を同じ問題で測り直す | [試行の記録](https://github.com/kurochan001/kirimasim-uvm-template/blob/main/docs/ai/TRIALS.ja.md)は 13 件で、多くが 1 セッションだけ。モデルを替えたときに測り直す決まりがない | [条件](#a5測り方)に沿って 2 つのモデルを比べた記録がある | kirimasim-uvm-template、kirimasim-uvm-ddr |
| A6 | 機能の抜き打ちテストを持つ | 速度の測定には[別枠](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/daily-benchmark.ja.md#別枠holdout報告のみ)が、テンプレートにはセッションに見せないミュータントがある。言語機能の適合テストはすべて公開で、実装する AI も読める | 公開テストと抜き打ちテストの合格率を並べて示せる | 新しい非公開リポジトリ |
| A7 | 学習に由来する類似コードを調べる | [AI の方針](https://github.com/kurochan001/kirimasim/blob/main/docs/spec/AI_POLICY.ja.md#クリーンルーム)は、GPL と LGPL のソースを AI に読ませない。モデルが学習で覚えたコードを出す場合は、この決まりでは防げず、検査もない | リリースの前に[検査](#a7検査の条件)を 1 回通し、人が結果を判断した記録がある | kirimasim、kirimaspice |

### 順序

先に、Phase 1 の全件レビューと、Phase 2a の「単体テストの CI」を終えます。A1 だけは、これを待たずに始められます。

1. A1：規格を読む人の作業で、AI には任せられません。
2. A2：Phase 2a と並行して進めます。
3. A3：A4 が使うので、先に実装します。
4. A4：Phase 2a の検証済み lock ができてから始めます。
5. A5、A6、A7：Phase 2b と並行して進めます。互いに依存しません。

### A1：最初の 62 本

2026-12-29 の Nightly の結果に kirimasim-tests の `tools/review_sample.py` を使うと、固定版のシミュレータで確かめていないテストは次の層に分かれます。フォーマルのテスト 272 本と、今の内容での結果がない 35 本は含みません。

| 層 | 一致するシミュレータ | 本数 | 最初に読む本数 |
|---|---|---:|---:|
| `reference_pass` | 最新の Icarus Verilog、Verilator、Lyra のどれか | 6,933 | 0 |
| `kirimasim_ghost` | kirimasim と Ghost だけ | 1,644 | 60 |
| `ghost_only` | Ghost だけ | 80 | 0 |
| `pass_nowhere` | なし | 2 | 2 |

`kirimasim_ghost` を優先します。期待値と kirimasim が規格を同じように読み違えていても、合格になるためです。`ghost_only` は kirimasim が一致しないので、実装を直すときに期待値も確かめます。

```bash
python3 tools/review_sample.py sample --results results/latest --output review-sheet \
  --seed 20261230 --count pass_nowhere=2 --count kirimasim_ghost=60
```

結果の取得と判定の記入は、[抽き取りレビューの手順](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/review-sample.md)に従います。60 本に誤りがなければ、この層の誤り率の上限（片側 95%）は 5.0% です。誤りが見つかったら、同じ節のテストを調べ、読む本数を増やします。

kirimasim-uvm-tests の 2,829 件も、照合したのは AI だけです。抜き取りのツールがないので、kirimasim-tests での結果を見てから移植を決めます。

### A4：入口の条件

- 最初の版は読み取りだけにします。シミュレーションの実行とファイルの書き込みは、別の提案にします。
- [今ある形式](repositories.md#受け渡すファイルの形式)（`kirimasim.result/1`、`kirimasim.coverage/1`、`kirimasim-formal/1` など）を読みます。新しい形式は作りません。
- 合否を判定しません。ツールの判定をそのまま返し、`BOUNDED_SAFE` や `INCONCLUSIVE` を証明済みと言い換えません。
- 利用者が指定したディレクトリの外を読みません。設計、ログ、波形の中の文字列は、指示ではなくデータとして返します（[SPEC 5.6](../SPEC.md#56-外部由来テキストの扱い)）。
- MCP の依存は、このリポジトリだけに置きます。ほかのツールには加えません。

### A5：測り方

- 問題には、設計（`rtl/`）を変えるミュータントを使います。テンプレートに 40 個、DDR に 76 個あります。DDR の残り 166 個は検証環境やモデルを変えるもので、この測定には使いません。
- AI がテストを書き、見つけたミュータントの数を `scripts/mutate.py --tests` で数えます。
- ミュータントのファイルは、AI のセッションに見せません。公開しているのでモデルが学習している可能性があり、毎回、新しいものを混ぜます。
- 1 つの条件で 3 セッション以上を実行し、ばらつきも記録します。
- モデル ID、プロンプトの版、見つけた数、トークン数、人が直した箇所を記録します。
- 使うモデルかプロンプトの版を替えたときに測り直します。

### A6：抜き打ちテストの条件

- 実装する AI に返すのは、分野ごとの合否の件数だけにします。テストの名前、内容、ログは返しません。
- 失敗を直すために内容を見せたテストは、kirimasim-tests に移し、新しいテストで補います。
- `manifest.toml` には入れません。公開版の利用者が `sync` できなくなるためです。

### A7：検査の条件

- 比べるのはスクリプトです。比べる相手（Verilator、Icarus Verilog など）は人が決めます。相手のソースは AI の作業領域の外に置きます。
- 出力は、自分のファイル名と行、一致の度合いだけにします。相手のコードは出力しません。
- 類似度は、ライセンス違反の有無を示しません。結果は人が判断します。

### リポジトリを増やす範囲

| 対象 | 案 |
|---|---|
| kirima-mcp（仮称） | A4 のために新しく作る。公開し、管理対象に加える |
| 抜き打ちテスト | A6 のために新しく作る。非公開とし、管理対象に加えない |
| kirima-db | 公開後、20 件目として[管理台帳](../manifest.toml)に登録済み。スイート `2026.12.3` の 19 件には含まれない |
| AI の評価、共通の決まり | 新しく作らない。評価は kirimasim-uvm-template と kirimasim-uvm-ddr、決まりは kirima-meta に置く |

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
- [AI を使う開発の補強](#ai-を使う開発の補強提案) の A1〜A7 のうち、どれを始めるか
- 抜き打ちテスト（A6）をだれが書くか。実装と同じ AI が書くと、規格の同じ読み違いが入ることがあります

ほかの未決事項は [SPEC 14 章](../SPEC.md#14-未決事項) にあります。
