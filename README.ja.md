# kirima-meta

[English](README.md)

[リポジトリの一覧と連携](docs/repositories.md) · [ロードマップ](docs/roadmap.md) · [AI を使う検証の評価案](docs/ai-verification-review.md) · [統合仕様書](SPEC.md) · [引き継ぎ](HANDOFF.md) · [セキュリティ](SECURITY.md)

[![Python 3.11 以上](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](#必要なもの)
[![既定ノードは macOS arm64](https://img.shields.io/badge/default%20node-macOS%20arm64-000000?logo=apple&logoColor=white)](nodes.toml)
[![読み取り専用レビューは Claude Code と Codex CLI に対応](https://img.shields.io/badge/review-Claude%20Code%20%2B%20Codex-0f766e)](#定期レビューの使い方)
[![管理対象は 20 リポジトリ](https://img.shields.io/badge/repositories-20-19564e)](docs/repositories.md)
[![ライセンスは Apache-2.0 WITH LLVM-exception](https://img.shields.io/badge/license-Apache--2.0%20WITH%20LLVM--exception-blue)](LICENSE)

kirima シリーズ 20 リポジトリのリビジョン、ビルド、横断レビューを管理するメタリポジトリです。SystemVerilog と SPICE のシミュレータ、ミックスドシグナルのブリッジ、フォーマル検証、実行データベース、UVM、UVM 案件キットの生成、VS Code 拡張までを扱います。現在はローカルで基準構成の再現と読み取り専用レビューができます。結合検証と Known Good の確定は今後の導入項目です。 [ロードマップ](docs/roadmap.md)

## 全体構成

![kirima-meta が管理する 20 リポジトリの構成図。kirima-db は kirimasim の実行結果と kirimasim-regress の回帰結果を取り込む。](docs/diagrams/related-repositories.svg)

青緑の枠が `kirima-meta` の管理範囲です。矢印は各ツールが何を使うかを示します。図の右下では、`kirima-db make` が `kirimasim` の実行結果を、`kirima-db regress` が `kirimasim-regress` の回帰結果を読み込みます。

| 分野 | リポジトリ | できること |
|---|---|---|
| 中核 | [kirimasim](https://github.com/kurochan001/kirimasim)、[kirimaspice](https://github.com/kurochan001/kirimaspice)、[slang のフォーク](https://github.com/kurochan001/slang) | SystemVerilog と SPICE のシミュレーション |
| 混在信号・協調 | [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams)、[kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi) | デジタルとアナログの接続、FMI 3 の協調シミュレーション |
| 回帰とカバレッジ | [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress)、[kirimasim-unr](https://github.com/kurochan001/kirimasim-unr) | 検証計画の実行と報告、未達カバレッジの分類 |
| 実行データベース | [kirima-db](https://github.com/kurochan001/kirima-db) | 実行結果・波形・カバレッジを試行ごとの `.ksdb` にまとめて失敗の原因を調べる |
| フォーマル検証 | [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal)、[kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native)、[kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests) | 方式の違う 2 つの有界モデル検査器と、共通の試験 |
| UVM と操作画面 | [kirima-uvm](https://github.com/kurochan001/kirima-uvm)、[kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template)、[kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder)、[kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode) | UVM ライブラリ、検証環境のテンプレート、ブラウザで作る UVM 案件キット、VS Code での実行と結果の比較 |
| 実用性評価 | [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr) | AXI4 ポートを持つ DDR4 メモリコントローラを実務に近い UVM 環境で検証し、kirimasim シリーズの[不具合・不足機能・性能上の課題](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/ddr/PLAN.ja.md#ツールに足りないこと)を洗い出す |
| テスト・測定・手引き | [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests)、[kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests)、[kirimasim-bench](https://github.com/kurochan001/kirimasim-bench)、[lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook) | 規格の適合テスト、性能の比較、動く RTL の例 |

各リポジトリの段階、固定している版、受け渡すファイルの形式は [リポジトリの一覧と連携](docs/repositories.md) にあります。

## 計画

![Phase 1 から Phase 3 までの 5 段階。Phase 1 で kirima-db を追加。20 件の基準版の記録と全件レビューが残る。](docs/diagrams/roadmap.svg)

次は kirima-db を含む 20 件の baseline を記録し、全件の読み取り専用レビューを行います。その後、中核から順に結合検証を入れます。 [作業の順序と完了条件](docs/roadmap.md)

## 公開範囲と安全上の注意

本リポジトリは kirima シリーズの統合管理用です。各子リポジトリのライセンスはそれぞれのリポジトリで確認してください。本リポジトリは、kirimasim と同じ Apache License 2.0 with LLVM Exceptions（`Apache-2.0 WITH LLVM-exception`）を採用します。

個人環境の設定、認証情報、実行ログは公開対象外です。外部のエージェント CLI を実行すると、入力したソースや根拠データがサービスに送信されることがあります。第三者のコードや PR は信頼済みのものとして実行しないでください。詳細は [SECURITY.md](SECURITY.md) を参照してください。

## 実装状況

| やりたいこと | 現在使える範囲 | 入口 |
|---|---|---|
| 実行環境を点検する | ローカルノードと設定済み SSH ノードのツール、配置、空き容量を確認 | `meta.py doctor` |
| 基準構成を再現してビルドする | ローカルで同期、SHA と I/F 宣言の照合、依存順ビルド | `meta.py sync` / `status` / `build` |
| コードと文書を点検する | ローカルで Claude Code または Codex CLI による読み取り専用レビュー | `dispatch.py review` / `run` |
| 未検証の基準を記録する | 人間が端末で確認し、基準 clone の SHA と必要なタグを記録 | `meta.py lock --baseline` |
| 結合検証と実装を自動化する | Phase 2 以降で導入する `pins`、`verify`、`cleanup`、SSH 経由のタスク実行、`implement`、週次 CI | [ロードマップ](docs/roadmap.md) |

スイート `2026.12.3` は、2026-12-30 に `kirimasim-uvm-ddr` を含む 19 リポジトリの版を記録した未検証の baseline です（`baseline: true`）。`kirima-db` はまだ記録されていません。Known Good の確定にはマージ後の結合検証が必要です。 [現在の lock](manifest.lock.json) · [lock の仕様](SPEC.md#92-manifestlockjson)

## 定期レビューの使い方

![基準 clone から資料を作り、実行許可後に読み取り専用レビューを実行して、結果を人間が確認する流れ](docs/diagrams/review-flow.svg)

1. ドライランで根拠データと Task Packet を作成します。`--since` にはタグ、ブランチ、SHA、日付を指定できます。全リポジトリが既定の対象です。`--repo kirimasim` のように絞り込めます。

   ```bash
   python3 scripts/dispatch.py review --since 2026-11-01 --kind all --dry-run
   ```

2. `evidence/` と `tasks/` を確認し、対象のソースや根拠データを外部サービスに渡せることを人間が確認します。実行許可を得てから、表示された Run ID を指定して、確認した Task Packet を実行します。

   ```bash
   python3 scripts/dispatch.py run review-YYYYMMDD-HHMMSS
   ```

3. `summary.md` で全体を確認し、各 Result Report の `status` と `findings` を読みます。横断サマリの下書きは `reviews/private/` に置き、公開可と確認した記録を `reviews/logs/YYYY-MM.md` に載せます。

| `--kind` | 生成するタスク | `agents/config.toml` の backend 設定 |
|---|---|---|
| `code`（既定） | ソースコードレビュー（`review`） | `defaults.review_backend` |
| `docs` | ドキュメント点検（`docs-check`） | `defaults.docs_review_backend` |
| `all` | 各リポジトリに両方を生成 | 上記の設定を種類ごとに適用 |

| 保存先（`runs/<run_id>/` 以下） | 確認するもの |
|---|---|
| `evidence/<repo>/<platform>/` | 期間内のコミットと変更ファイル、TODO / FIXME、ローカルの Markdown リンク切れ（`diff.json`） |
| `tasks/<task_id>.toml` | 対象リポジトリ、採取時の HEAD を固定した `base_ref`、採取元のノード、backend、読み取り専用権限 |
| `reports/<task_id>.json` | 実行結果の `status`、所見の `findings`、事後検査、トークン使用量 |
| `summary.md` と `logs/` | タスク一覧と試行の概要、エージェント CLI の生ログ |

`runs/` は summary を含めて Git 管理外です。実行許可を得た対象の資料を採取してその場で実行する場合は、`dispatch.py review` から `--dry-run` を外します。

### Codex CLI を選ぶ

コードレビューとドキュメント点検は、どちらも既定の backend が `claude` です。Codex CLI を使う場合は、対象ノードの `available_backends` に `codex` を含め、定期レビューでは上の backend 設定を `"codex"` にします。個別の Task Packet では `[executor]` の `backend` に `"codex"` を指定します。

Codex CLI は ChatGPT ログインを使います。通常の Codex 環境に `rules/*.rules` がある場合は、それらのファイルがないレビュー専用の `CODEX_HOME` を使い、`codex login` と `dispatch.py` の両方に同じ `CODEX_HOME` を指定します。実行ルールはサンドボックス外の操作を許可できるため、worker がルールを検出すると起動を止めます。 [Codex の実行ルール](https://learn.chatgpt.com/docs/agent-configuration/rules)

## 必要なもの

- Python 3.11 以上（標準ライブラリだけで動きます）
- Git
- CMake（`build = "cmake"` のリポジトリをビルドする場合）
- Claude Code または Codex CLI（読み取り専用レビューを本実行する場合）

## はじめかた

1. 実行環境に合わせて `nodes.toml` を `nodes.local.toml` にコピーし、`workspace_root`、プラットフォーム、インストール済みの `available_backends` を設定します。`nodes.local.toml` は Git 管理外で、公開用設定全体を置き換えます。`workspace_root` はすべての Git リポジトリの外に置きます。SSH ノードを点検する場合は、接続先の絶対パスを使います。

   ```bash
   cp -n nodes.toml nodes.local.toml
   ```

   既定の mac-main 設定で動かす場合はコピー不要です。

2. ノードを点検します。

   ```bash
   python3 scripts/meta.py doctor
   ```

3. 人間が基準 clone を同期します。20 件の baseline を記録するまでは、既存の 19 件を記録済みの版に合わせ、`kirima-db` だけは `origin/main` を使います。`sync --locked` だけでは `kirima-db` の記録がなくエラーになります。

   ```bash
   python3 scripts/meta.py sync --locked --ref kirima-db=origin/main
   ```

   追従先ブランチの最新構成を調べるときは `--latest` を選びます。次の例では slang を指定タグに合わせます。

   ```bash
   python3 scripts/meta.py sync --latest --ref slang=kirimasim-93c005b9-15
   ```

4. 現在の HEAD、lock、ローカルにあるリモート追跡 ref を比較します。I/F の表示では manifest の `provides` / `requires` 宣言を照合します。

   ```bash
   python3 scripts/meta.py status
   ```

5. ビルド内容を確認してからビルドします。依存する側は後になります。対象とビルド方法は [依存関係とビルド順](docs/repositories.md#依存関係とビルド順) にあります。

   ```bash
   python3 scripts/meta.py build --dry-run
   python3 scripts/meta.py build
   ```

6. 新しい未検証の基準を記録するときは、人間が対話端末で `meta.py lock --baseline --suite-version <新しいバージョン>` を実行し、表示されたブランチと PR の手順に従います。

## コマンド

| コマンド | 内容 |
|---|---|
| `doctor [--node N] [--json]` | 全ノードの Python・Git・CMake・各 CLI・workspace_root の配置・空き容量を点検し、`runs/doctor/` に記録します。ssh ノードには点検用プローブを送ります |
| `sync (--locked \| --latest) [--repo R] [--ref R=REF] [--fetch-upstream]` | 基準 clone（`<workspace_root>/repos/<repo>`）を clone / fetch し、指定の SHA に合わせます。未コミットの変更がある clone は変更しません |
| `status [--fetch] [--json]` | lock と HEAD、ローカルの追従先、I/F 宣言の整合を表示します。`--fetch` は `origin` から追従先を更新します。取得に失敗した場合はローカルの情報を表示し、非ゼロの終了コードを返します |
| `build [--repo R] [--jobs N] [--dry-run] [--keep-going]` | 依存順にビルドします。出力先は `<workspace_root>/build/<os>-<arch>/<repo>` です |
| `lock --baseline --suite-version V` | 現在の HEAD を未検証の基準として `manifest.lock.json` に書きます。検証済みの lock は上書きしません |

オーケストレーション（local で claude / codex の `review` / `docs-check` を実行）

`worker_exec.py` と `dispatch.py run` / `review` は、テストやバージョン固定のために `--claude-bin` / `--codex-bin` で CLI のパスを指定できます。

| コマンド | 内容 |
|---|---|
| `dispatch.py approve <run_id>` | `runs/<run_id>/contract.md` のハッシュを表示し、端末で先頭 8 文字を入力させて承認を記録します。エージェントからは実行できません |
| `dispatch.py run <run_id>` | `runs/<run_id>/tasks/*.toml` を DAG 順に実行し、Report と summary を集約します |
| `dispatch.py review --since REF [--kind code\|docs\|all] [--repo R] [--dry-run]` | 対象を選んで根拠データと Task Packet を作成します。本実行では読み取り専用レビューと結果の集約まで行います |
| `worker_exec.py --packet P --report R` | ノード側のランナー。dispatch.py から呼ばれます（単体では使いません） |
| `collect-diff.py --since REF [--repo R] [--out DIR] [--json]` | 基準 clone の期間差分、TODO / FIXME、リンク切れを採取します。標準出力の JSON は対象が1件ならオブジェクト、複数なら配列です。`--out` を指定するとリポジトリごとにファイルを書きます |

終了コードは SPEC.md 10.3 に従います（0：成功、10：点検・ビルドの失敗、20：運用ルール違反、30：中断、40：ノード・ネットワークのエラー、50：設定の不正や想定外のエラー）。

## ファイル構成

| パス | 内容 |
|---|---|
| `SPEC.md` / `SPEC.en.md` | 統合仕様書（日・英） |
| `AGENTS.md` / `CLAUDE.md` | エージェント向けのルール（`CLAUDE.md` は `AGENTS.md` を取り込む） |
| `.claude/settings.json` | Claude Code の権限設定（lock・approve・PR マージなどを禁止） |
| `manifest.toml` | 管理対象リポジトリの定義（人が編集） |
| `manifest.lock.json` | 基準構成の SHA と検証情報。現在は未検証 baseline を記録 |
| `nodes.toml` | 公開用の実行ノード定義例 |
| `nodes.local.toml` | 個人環境の定義（任意、Git 管理外） |
| `agents/config.toml` | エージェント実行の既定値とセキュリティ設定 |
| `agents/adapters/` | backend ごとの起動コマンドと成否判定（claude / codex、base は共通インターフェース） |
| `agents/transports/` | 実行場所の差を吸収する層（local のみ実装） |
| `agents/prompts/` | 親・子エージェントへの指示テンプレート |
| `docs/repositories.md` | 管理対象の段階、固定している版、受け渡すファイルの形式 |
| `docs/roadmap.md` | 段階ごとの作業、baseline の手順、決めること |
| `docs/ai-verification-review.md` | AI が作ったテストの検出力と診断精度の評価案、DDR の実験手順 |
| `docs/diagrams/` | README、SPEC、docs が参照する SVG 図（日・英） |
| `reviews/` | 定期レビューのチェックリスト ([コード](reviews/code-checklist.md)、[ドキュメント](reviews/docs-checklist.md)) |
| `reviews/logs/` | 人間が公開可否を確認した定期レビューの記録（`YYYY-MM.md`） |
| `reviews/private/` / `runs/` | レビューの下書き・実行記録（Git 管理外） |
| `tracking/slang-patches.toml` | slang 独自パッチの台帳 |
| `scripts/meta.py` | 統合管理 CLI |
| `scripts/dispatch.py` / `scripts/worker_exec.py` | オーケストレータとノード側ランナー |
| `scripts/collect-diff.py` | 期間差分の集約 |
| `scripts/lib/` | 共通モジュール（manifest、nodes、agentcfg、gitutil、probe、packet、collectdiff、redact、human、exitcodes） |
| `tests/unit/` | 単体テストと、ダミーリポジトリでの通しテスト |

## テスト

```bash
python3 -m unittest discover -s tests/unit
```

## ライセンス

本リポジトリのオリジナルのコード・文書は、別途記載のない限り [Apache License 2.0 with LLVM Exceptions](LICENSE)（`Apache-2.0 WITH LLVM-exception`）で提供されます。各管理対象リポジトリおよび第三者の成果物には、それぞれのライセンスが適用されます。
