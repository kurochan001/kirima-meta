# kirima-meta の操作ガイド

[English](usage.en.md) · [README](../README.ja.md) · [一覧と連携](repositories.md) · [ロードマップ](roadmap.md) · [変更履歴](history.md)

以下のコマンドは、特記がない限り kirima-meta のルートで実行します。子リポジトリを同期する前に、設定と作業場所を確認してください。

## 必要なもの

- Python 3.12 以上と標準ライブラリ（管理 CLI 用）。結合試験の依存は[テスト](#テスト)を参照
- Git
- CMake（`build = "cmake"` のリポジトリをビルドする場合）
- Claude Code または Codex CLI（読み取り専用レビューを本実行する場合）

## はじめかた

1. 実行環境に合わせて `nodes.toml` を `nodes.local.toml` にコピーし、`workspace_root`、プラットフォーム、インストール済みの `available_backends` を設定します。`nodes.local.toml` は Git 管理外で、公開用設定全体を置き換えます。`workspace_root` はすべての Git リポジトリの外に置きます。上位ディレクトリに `AGENTS.md`、`CLAUDE.md`、`CLAUDE.local.md` がない場所を選びます。SSH ノードを点検する場合は、接続先の絶対パスを使います。

   ```bash
   cp -n nodes.toml nodes.local.toml
   ```

   既定の mac-main 設定で動かす場合はコピー不要です。

2. ノードを点検します。

   ```bash
   python3 scripts/meta.py doctor
   ```

3. 人間が基準 clone を同期します。スイート `2027.01.0` は 23 件のうち 21 件を記録しています。`--locked` だけで全件を同期すると、記録のない kirimasim-riscv-soc と kirimasim-lec で失敗します。次の例では、記録済みの 21 件を基準版に合わせ、この 2 件だけは `main` の最新版を取得します。2 件を含む基準版を記録した後は `--ref` を外します。

   ```bash
   python3 scripts/meta.py sync --locked --ref kirimasim-riscv-soc=origin/main --ref kirimasim-lec=origin/main
   ```

   追従先ブランチの最新構成を調べるときは `--latest` を選びます。次の例は slang だけを現行の lock と同じタグに合わせます。

   ```bash
   python3 scripts/meta.py sync --latest --ref slang=kirimasim-93c005b9-15
   ```

4. 現在の HEAD、lock、ローカルにあるリモート追跡 ref を比較します。I/F の表示では manifest の `provides` / `requires` 宣言を照合します。

   ```bash
   python3 scripts/meta.py status
   ```

5. ビルド内容を確認してからビルドします。依存する側は後になります。対象とビルド方法は [依存関係とビルド順](repositories.md#依存関係とビルド順) にあります。

   ```bash
   python3 scripts/meta.py build --dry-run
   python3 scripts/meta.py build
   ```

6. 新しい構成を記録するときは、人間が対話端末で[基準版の記録手順](roadmap.md#新しい-baseline-を記録する手順)に従います。CLI は PR を作る例を表示します。kirima-meta の通常の変更は [main への直接 push](../AGENTS.md#実行してよいこと) も可能です。

## 依存先の固定版を確認する

```bash
python3 scripts/meta.py pins
python3 scripts/meta.py pins --repo kirimasim-ams --json
```

`--repo` は版を固定している側を指定します。複数回指定できます。[対象ファイル](repositories.md#各リポジトリが固定している版) は基準 clone の HEAD から読み、作業中の変更は含めません。タグは手元でコミットに解決します。通信やリポジトリの変更は行いません。

`match` は lock と一致、`different` は版の違い、`floating` は main 追従、`no-lock` は比較先が未記録、`unresolved` はタグを手元で解決できない場合です。差や比較できない参照は警告で、互換性の判定は結合テストで行います。対象ファイルの読み取り・解析に失敗した場合は、取得できた結果を残して終了コード 10 を返します。JSON には `pins`、`errors`、ノード名、スイートの版を含めます。

## リポジトリ状況表

[Repository status](../.github/workflows/update-repository-status.yml) は毎日 00:17、06:17、12:17、18:17 UTC に起動する設定です。[Actions の画面](https://github.com/kurochan001/kirima-meta/actions/workflows/update-repository-status.yml)から `main` を選んで手動でも実行できます。日英 README の `repository-status:start` と `repository-status:end` の間を同じ取得結果で更新し、差分がある場合だけ両ファイルを対象に通常の push を行います。「最終更新」は表が最後に変化した時刻です。

- [管理台帳](../manifest.toml)に記載した公開リポジトリと追従ブランチを使います。最新 SHA と更新日は先頭コミットの ID とコミット日、公開版は GitHub の最新リリースです。
- 未解決はリポジトリ全体の未解決 Issue 数、Bug はそのうち `bug` ラベルが付いた件数です。PR とクローズ済みの Issue は数えません。ラベルのない報告は未解決の総数にだけ含めます。Issues が無効なリポジトリは合計から除きます。
- CI は同じブランチ・SHA の push に対する各ワークフローの直近の実行を調べます。AI 方針は表の上に 1 行でまとめ、合格以外のリポジトリだけを結果と実行へのリンク付きで示します。実行がなければ「検査なし」とします。通常 CI が複数あれば失敗・中断・待機中などを優先して該当する実行にリンクします。失敗ジョブがなくキャンセルだけが原因の場合は中断とします。
- Nightly は `nightly.yml` だけを対象に、追従ブランチでの最新の定期実行 1 件の結果と実行日（UTC）を示します。そのときのコミットで動くため、最新 SHA と一致するとは限りません。`nightly.yml` がなければ — です。実行の条件を満たさない nightly は ⚪ 対象外になります。ほかの日次・週次・保守用の定期実行は数えません。
- 基準版との差は [lock](../manifest.lock.json) のコミットから追従先までの追加件数です。基準版側にしかないコミットは負の件数で併記します。基準版にないリポジトリは未収録と表示します。基準版の更新や動作確認は行いません。
- 取得に失敗した行は ⚠️ と前回値（初回は `?`）を表示し、合計から除きます。全件失敗時は README を維持してエラー終了します。ほかのリポジトリへの書き込みはありません。

手元では認証済みの GitHub CLI と Python 3.12 以上で `python3 scripts/update_repository_status.py` を実行できます。スクリプトは日英 README だけを更新します。コミットと push はワークフロー内で行います。

## 定期レビューの使い方

![基準 clone から資料を作り、実行許可後に読み取り専用レビューを実行して、結果を人間が確認する流れ](diagrams/review-flow.svg)

[コード](../reviews/code-checklist.md) と [文書](../reviews/docs-checklist.md) に別々の点検表があります。[初回の全件レビュー](roadmap.md#最初の全件レビュー)は 6 回に分けます。以下は 1 件で試す例です。

1. ドライランで根拠データと Task Packet を作成します。`--since` にはタグ、ブランチ、SHA、日付を指定できます。全リポジトリが既定の対象です。`--repo` は複数指定できます。

   ```bash
   python3 scripts/dispatch.py review --repo kirimasim --since v0.7.5 --kind all --dry-run
   ```

2. 表示された `runs/<run_id>/` の下の `evidence/` と `tasks/` を確認し、対象のソースや根拠データを外部サービスに渡せることを人間が確認します。実行許可を得てから、表示された Run ID を指定して、確認した Task Packet を実行します。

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

[セキュリティ上の注意](../SECURITY.md) を確認し、サブスクリプションのログインを使います。ログインの失敗や利用上限に達した場合は、従量課金への切り替えを自動で行いません。

## テスト

[単体テストの CI](../.github/workflows/unit.yml) は PR と `main` への push で実行します。Linux では Python 3.12、macOS では 3.14 を使います。手元では次のコマンドで実行できます。

```bash
python3 -m unittest discover -s tests/unit
```

[Linux の標準環境](../env/Dockerfile) は `docker build -t kirima-meta:phase2a - < env/Dockerfile` で作れます。ビルド中に Icarus Verilog 13.0 で小さな回路をコンパイルし、`vvp` の出力を確認します。子リポジトリの取得と結合テストは別途行います。

### 最小の回帰テスト

[regress_min](../tests/smoke/regress_min/run.py) はハンドブックの登録表と kirimasim-regress の計画生成器を使います。検証用に用意した両リポジトリのコピー、Icarus Verilog（`iverilog` と `vvp`）、kirimasim-regress が必要とする openpyxl 3.1.5 以上 3.2 未満を含む Python 環境を使ってください。子リポジトリのコードを実行するため、認証情報のない隔離環境で行います。

Docker では、`docker build --target regress -t kirima-meta:regress - < env/Dockerfile` で回帰用の Python 環境を追加できます。ハンドブックの Icarus 用の全件を確認するときは `--target handbook` を指定します。この環境ではハンドブックが記録する Icarus 14.0 開発版（`ca6b8d37`）を優先します。いずれも検証対象のソースは別に用意します。

```bash
python3 tests/smoke/regress_min/run.py --regress ./kirimasim-regress --handbook ./lsi-verification-handbook
```

既定では Icarus 用の計画の先頭 1 件を実行し、試験名、合否、Excel 報告書のブックとシートの有無を確認します。`runs/regress-min-*/` に計画と実行結果を残します。`--all-icarus` は同じ計画にある Icarus 用の全件を実行する追加検査です。ほかのツールが必要な RTL 例を含む `handbook_all` は今後実装します。

## コマンド

### 管理 CLI

`python3 scripts/meta.py` に次のサブコマンドを続けます。

| コマンド | 内容 |
|---|---|
| `doctor [--node N] [--json]` | 全ノードの Python・Git・CMake・各 CLI・workspace_root の配置・空き容量を点検し、`runs/doctor/` に記録します。ssh ノードには点検用プローブを送ります |
| `sync (--locked \| --latest) [--repo R] [--ref R=REF] [--fetch-upstream]` | 基準 clone（`<workspace_root>/repos/<repo>`）を clone / fetch し、指定の SHA に合わせます。未コミットの変更がある clone は変更しません |
| `status [--fetch] [--json]` | lock と HEAD、ローカルの追従先、I/F 宣言の整合を表示します。`--fetch` は `origin` から追従先を更新します。取得に失敗した場合はローカルの情報を表示し、非ゼロの終了コードを返します |
| `pins [--repo R] [--json]` | 基準 clone の HEAD が指定する依存先を lock と照合します。[`pins` の出力](#依存先の固定版を確認する) |
| `build [--repo R] [--jobs N] [--dry-run] [--keep-going]` | 依存順にビルドします。出力先は `<workspace_root>/build/<os>-<arch>/<repo>` です |
| `lock --baseline --suite-version V` | 現在の HEAD を未検証の基準として `manifest.lock.json` に書きます。検証済みの lock は上書きしません |

### レビューとタスク実行

`worker_exec.py` と `dispatch.py run` / `review` は、テストやバージョン固定のために `--claude-bin` / `--codex-bin` で CLI のパスを指定できます。

| コマンド | 内容 |
|---|---|
| `dispatch.py approve <run_id>` | `runs/<run_id>/contract.md` のハッシュを表示し、端末で先頭 8 文字を入力させて承認を記録します。エージェントからは実行できません |
| `dispatch.py run <run_id>` | `runs/<run_id>/tasks/*.toml` を DAG 順に実行し、Report と summary を集約します |
| `dispatch.py review --since REF [--kind code\|docs\|all] [--repo R] [--dry-run]` | 対象を選んで根拠データと Task Packet を作成します。本実行では読み取り専用レビューと結果の集約まで行います |
| `worker_exec.py --packet P --report R` | ノード側のランナー。dispatch.py から呼ばれます（単体では使いません） |
| `collect-diff.py --since REF [--repo R] [--out DIR] [--json]` | 基準 clone の期間差分、TODO / FIXME、リンク切れを採取します。標準出力の JSON は対象が1件ならオブジェクト、複数なら配列です。`--out` を指定するとリポジトリごとにファイルを書きます |

[終了コード](../SPEC.md#103-終了コード)は SPEC.md 10.3 に従います（0：成功、10：点検・ビルドの失敗、20：運用ルール違反、30：中断、40：ノード・ネットワークのエラー、50：設定の不正や想定外のエラー）。

## ファイル構成

[AI 開発方針の導入と検査](ai-policy.md)

| パス | 内容 |
|---|---|
| `SPEC.md` / `SPEC.en.md` | 統合仕様書（日・英） |
| `AGENTS.md` / `CLAUDE.md` | エージェント向けのルール（`CLAUDE.md` は `AGENTS.md` を取り込む） |
| `.claude/settings.json` | Claude Code の権限設定（lock・approve・PR マージなどを禁止） |
| `AI_POLICY.md` / `AI_POLICY.ja.md` | AI を使う開発とレビューの共通方針 |
| `scripts/check_ai_policy.py` / `.github/workflows/ai-policy.yml` | 方針への参照とコミットの検査 |
| `scripts/update_repository_status.py` / `.github/workflows/update-repository-status.yml` | 管理対象の状況表を日英 README に反映 |
| `manifest.toml` | 管理対象リポジトリの定義（人が編集） |
| `manifest.lock.json` | 基準構成の SHA と検証情報。現在は未検証 baseline を記録 |
| `nodes.toml` | 公開用の実行ノード定義例 |
| `nodes.local.toml` | 個人環境の定義（任意、Git 管理外） |
| `agents/config.toml` | エージェント実行の既定値とセキュリティ設定 |
| `agents/adapters/` | backend ごとの起動コマンドと成否判定（claude / codex、base は共通インターフェース） |
| `agents/transports/` | 実行場所の差を吸収する層（local のみ実装） |
| `agents/prompts/` | 親・子エージェントへの指示テンプレート |
| `docs/usage.md` | 環境設定、コマンド、レビューとテストの手順 |
| `docs/history.md` | 過去の README と基準版の変更履歴 |
| `docs/repositories.md` | 管理対象の段階、固定している版、受け渡すファイルの形式 |
| `docs/roadmap.md` | 段階ごとの作業、baseline の手順、決めること |
| `docs/ai-verification-review.md` | AI が作ったテストの検出力と診断精度の評価案、DDR の実験手順 |
| `docs/diagrams/` | README、SPEC、docs が参照する SVG 図（日・英） |
| `reviews/` | 定期レビューのチェックリスト ([コード](../reviews/code-checklist.md)、[ドキュメント](../reviews/docs-checklist.md)) |
| `reviews/logs/` | 人間が公開可否を確認した定期レビューの記録（`YYYY-MM.md`） |
| `reviews/private/` / `runs/` | レビューの下書き・実行記録（Git 管理外） |
| `tracking/slang-patches.toml` | slang 独自パッチの台帳（転記日と対象タグはファイル冒頭に記載） |
| `scripts/meta.py` | 統合管理 CLI |
| `scripts/dispatch.py` / `scripts/worker_exec.py` | オーケストレータとノード側ランナー |
| `scripts/collect-diff.py` | 期間差分の集約 |
| `scripts/lib/` | 共通モジュール（manifest、nodes、agentcfg、gitutil、probe、packet、pins、collectdiff、redact、human、exitcodes） |
| `tests/unit/` | 単体テストと、ダミーリポジトリでの通しテスト |
| `env/Dockerfile` / `tests/smoke/regress_min/` | Linux の標準環境と回帰テスト |
| `.github/workflows/unit.yml` | GitHub Actions の単体テスト |
