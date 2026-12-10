# kirima-meta

kirima シリーズ（kirimasim、kirimaspice、kirimasim-ams ほか）を横断して管理するメタリポジトリです。リポジトリ間で動作が確認できた組み合わせ（Known Good）の管理、境界の結合検証、マルチエージェントによる横断開発と定期レビューの司令塔を担います。仕様は [SPEC.md](SPEC.md) にあります。

## 公開範囲と安全上の注意

本リポジトリは kirima シリーズの統合管理用です。各子リポジトリのライセンスはそれぞれのリポジトリで確認してください。本リポジトリは、kirimasim と同じ Apache License 2.0 with LLVM Exceptions（`Apache-2.0 WITH LLVM-exception`）を採用します。

個人環境の設定、認証情報、実行ログは公開対象外です。外部のエージェント CLI を実行すると、入力したソースや根拠データがサービスに送信されることがあります。第三者のコードや PR は信頼済みのものとして実行しないでください。詳細は [SECURITY.md](SECURITY.md) を参照してください。

## 現在の段階（Phase 1）

| 区分 | 内容 |
|---|---|
| 実装済み | `meta.py` の `doctor` / `sync` / `status` / `build` / `lock --baseline`、`collect-diff.py`、`dispatch.py` の `approve` / `run` / `review`、`worker_exec.py`（local / claude のみ、`review` / `docs-check`） |
| 未実装 | `meta.py verify` / `cleanup`、ssh ノードと codex / opencode アダプタ、`implement` モード、`check-slang-upstream.py`、`aggregate-metrics.py`（SPEC.md 12 章の Phase 2 以降） |

## 定期レビューの使い方（Phase 1）

1. 根拠データと Task Packet を作って確認します（エージェントは起動しません）。

   ```bash
   python3 scripts/dispatch.py review --since <タグ|SHA|日付> --dry-run
   ```

2. 本実行すると、全リポジトリに読み取り専用の claude レビューが投入され、`runs/<run_id>/` に summary と Report が残ります。

   ```bash
   python3 scripts/dispatch.py review --since <タグ|SHA|日付>
   ```

3. 各 Result Report の `findings` を突き合わせ、横断サマリの下書きを Git 管理外の `reviews/private/` に記録します。人間が公開可能な情報だけに整理したものを `reviews/logs/YYYY-MM.md` に記録します。`runs/` は summary を含めすべて Git 管理外です。

   期間差分だけが必要なら `collect-diff.py` 単体でも実行できます（`--since`、`--repo`、`--out`）。

## 必要なもの

- Python 3.11 以上（標準ライブラリだけで動きます）
- Git
- CMake（`build = "cmake"` のリポジトリをビルドする場合）

## はじめかた

1. 公開用の `nodes.toml` を `nodes.local.toml` にコピーし、必要に応じて `workspace_root`、ノード、SSH 設定を変更します。ローカル設定は Git 管理外で、存在すれば公開用設定全体を置き換えます。ローカルノードの `~/` は自分のホームに展開されます。SSH ノードは接続先の絶対パスを指定します。`workspace_root` は kirima-meta の外で、どの Git リポジトリの中でもない場所にします。

   ```bash
   cp -n nodes.toml nodes.local.toml
   ```

   既定の mac-main 設定で動かす場合はコピー不要です。
2. ノードを点検します。

   ```bash
   python3 scripts/meta.py doctor
   ```

3. 各リポジトリの最新を取得します。slang はタグを付けたコミットに合わせます。

   ```bash
   python3 scripts/meta.py sync --latest --ref slang=kirimasim-8970e0b1-1
   ```

4. 状態を確認します。

   ```bash
   python3 scripts/meta.py status
   ```

5. ビルド内容を確認してからビルドします。

   ```bash
   python3 scripts/meta.py build --dry-run
   python3 scripts/meta.py build
   ```

6. 現在の組み合わせを、未検証の基準として記録します（端末での確認入力が必要です）。表示された手順で PR にします。

   ```bash
   python3 scripts/meta.py lock --baseline --suite-version 2026.12.0
   ```

## コマンド

| コマンド | 内容 |
|---|---|
| `doctor [--node N] [--json]` | 全ノードの Python・Git・CMake・各 CLI・workspace_root の配置・空き容量を点検し、`runs/doctor/` に記録します。ssh ノードには点検用プローブを送ります |
| `sync (--locked \| --latest) [--repo R] [--ref R=REF] [--fetch-upstream]` | 基準 clone（`<workspace_root>/repos/<repo>`）を clone / fetch し、指定の SHA に合わせます。未コミットの変更がある clone は変更しません |
| `status [--fetch] [--json]` | lock の SHA、HEAD、追従ブランチの先端、未検証コミット数、I/F バージョンの整合を表示します |
| `build [--repo R] [--jobs N] [--dry-run] [--keep-going]` | 依存順にビルドします。出力先は `<workspace_root>/build/<os>-<arch>/<repo>` です |
| `lock --baseline --suite-version V` | 現在の HEAD を未検証の基準として `manifest.lock.json` に書きます。検証済みの lock は上書きしません |

オーケストレーション（Phase 1 は local / claude の `review` / `docs-check` のみ）:

| コマンド | 内容 |
|---|---|
| `dispatch.py approve <run_id>` | `runs/<run_id>/contract.md` のハッシュを表示し、端末で先頭 8 文字を入力させて承認を記録します。エージェントからは実行できません |
| `dispatch.py run <run_id>` | `runs/<run_id>/tasks/*.toml` を DAG 順に実行し、Report と summary を集約します |
| `dispatch.py review --since REF [--kind code\|docs\|all] [--dry-run]` | 根拠データ（期間差分、TODO / FIXME、リンク切れ）を採取し、全リポジトリへ読み取り専用レビューを投入します |
| `worker_exec.py --packet P --report R` | ノード側のランナー。dispatch.py から呼ばれます（単体では使いません） |
| `collect-diff.py --since REF [--repo R] [--out DIR]` | 基準 clone に対する期間差分（コミット一覧、変更ファイル、TODO / FIXME の増減、リンク切れ）を集めます。読み取り専用 |

終了コードは SPEC.md 10.3 に従います（0：成功、10：点検・ビルドの失敗、20：運用ルール違反、30：中断、40：ノード・ネットワークのエラー、50：設定の不正や想定外のエラー）。

## ファイル構成

| パス | 内容 |
|---|---|
| `SPEC.md` | 統合仕様書 |
| `AGENTS.md` / `CLAUDE.md` | エージェント向けのルール（`CLAUDE.md` は `AGENTS.md` を取り込む） |
| `.claude/settings.json` | Claude Code の権限設定（lock・approve・PR マージなどを禁止） |
| `manifest.toml` | 管理対象リポジトリの定義（人が編集） |
| `manifest.lock.json` | Known Good の SHA（`meta.py lock` だけが書く。最初は存在しません） |
| `nodes.toml` | 公開用の実行ノード定義例 |
| `nodes.local.toml` | 個人環境の定義（任意、Git 管理外） |
| `agents/config.toml` | エージェント実行の既定値とセキュリティ設定 |
| `agents/adapters/` | backend ごとの起動コマンドと成否判定（claude のみ実装、base は共通インターフェース） |
| `agents/transports/` | 実行場所の差を吸収する層（local のみ実装） |
| `agents/prompts/` | 親・子エージェントへの指示テンプレート |
| `reviews/code-checklist.md` / `docs-checklist.md` | 定期レビューのチェックリスト |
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

## SPEC.md 1.2 との違い（Phase 1 の実装で決めたこと）

次の点は、次の改訂で SPEC.md に反映します。

- `meta.py build` の出力先を基準 clone の外（`<workspace_root>/build/<os>-<arch>/<repo>`）にしました。基準 clone を汚さないためです。依存のインストール先は `<workspace_root>/prefix/base/<os>-<arch>` です。
- doctor の記録先を `runs/doctor/<時刻>.json` にしました。`.gitignore` の `/runs/` で Git 管理外になります。
- `manifest.lock.json` に、未検証の基準かどうかを示す `baseline` を追加しました。
- `sync` に、特定のリポジトリを任意のタグ・ブランチ・SHA に合わせる `--ref REPO=REF` を追加しました。
- `manifest.toml` に、既定のビルド手順を上書きする `build_commands`（任意）を追加しました。
- Phase 1 の `dispatch.py review` の根拠データは、読み取り専用で採取できるもの（期間差分、TODO / FIXME の増減、Markdown のリンク切れ）に限ります。ビルドログ・警告数・テスト結果・`--help` 出力の採取は Phase 2 でビルド連携とともに実装します（SPEC.md 4.3）。
- `worker_exec.py` と `dispatch.py run` / `review` には `--claude-bin` があり、claude CLI のパスを明示できます（テストとバージョン固定のため）。

## ライセンス

本リポジトリのオリジナルのコード・文書は、別途記載のない限り [Apache License 2.0 with LLVM Exceptions](LICENSE)（`Apache-2.0 WITH LLVM-exception`）で提供されます。各管理対象リポジトリおよび第三者の成果物には、それぞれのライセンスが適用されます。
