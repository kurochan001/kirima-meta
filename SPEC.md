# kirima-meta 統合仕様書（SPEC.md）

[English](SPEC.en.md)

| 項目 | 内容 |
|---|---|
| 版 | 1.32 |
| 更新日 | 2027-01-02 |
| 状態 | ドラフト |
| 対象 | kirima-meta リポジトリと、その管理対象リポジトリ群 |

[12 章](#12-段階的導入ロードマップ) の表に現行の対応範囲を示す。分散実行、子リポジトリの実装協調、結合検証を含む設計は段階的に導入する。

## 改訂履歴

| 版 | 日付 | 主な変更 |
|---|---|---|
| 1.1 | — | 4 エージェント対応、macOS / Linux 分散実行を含む全体仕様 |
| 1.2 | 2026-12-09 | 外部 CLI 仕様の事実確認と設計の見直し（下記） |
| 1.3 | 2026-12-10 | 未決事項を解消：slang フォークの独自パッチブランチとタグの命名規則を `kirimasim/<上流短 SHA>` / `kirimasim-<上流短 SHA>-<連番>` に決定（4.4、7.3、9.1、9.2、14 章の例も実態に合わせて更新） |
| 1.4 | 2026-12-10 | 公開準備：個人環境の設定と実行記録を Git 管理外に分離し、公開前レビューを明記（7.2、7.4、8、9.3 章） |
| 1.5 | 2026-12-10 | kirimasim と同じ Apache-2.0 WITH LLVM-exception を採用（LICENSE、14 章） |
| 1.6 | 2026-12-10 | ローカルレビューの SVG、Codex CLI の読み取り専用運用、baseline と現行 CLI の仕様、導入状況を反映 |
| 1.7 | 2026-12-11 | README、仕様書、引き継ぎ、セキュリティ文書、レビュー用チェックリスト、SVG 図を日英対応 |
| 1.8 | 2026-12-13 | kirimasim-unr を管理対象に追加（2.1、9.1、9.2、構成図） |
| 1.9 | 2026-12-13 | 現行の baseline をスイート 2026.12.1（kirimasim-unr を含む 11 リポジトリ）に更新（9.2） |
| 1.10 | 2026-12-13 | Claude Code の読み取り専用レビューを実行者のユーザー設定と MCP から切り離し、`system/init` のツールを検査。チェックリストの埋め込み、根拠データの `--add-dir`、読み取りの拒否の扱いを追加（5.3、7.2、9.4、13） |
| 1.11 | 2026-12-24 | 管理対象を 17 リポジトリに拡張（フォーマル検証、UVM、VS Code の 6 件を追加）。監視する境界を 9 つにし、Phase 2 を 2a〜2c に分割。slang の追従ブランチとパッチ台帳を更新（1、2、4.2、4.4、5.2、5.6、8、9.1、9.2、9.4、9.5、10.1、11、12、14） |
| 1.12 | 2026-12-27 | GitHub のセキュリティ機能（非公開の脆弱性報告、秘密情報のスキャンと push protection、Dependabot alerts）を全リポジトリで有効にする方針と、2026-12-27 時点の状況を追加（7.3） |
| 1.13 | 2026-12-27 | kirimasim-uvm-builder を管理対象に追加し、kirima-meta を除く公開リポジトリ 18 件をすべて管理対象にした（2.1、5.2、7.3、9.1、9.2、12、14、構成図、ビルド順の図） |
| 1.14 | 2026-12-27 | 現行の baseline をスイート 2026.12.2（18 リポジトリすべて）に更新（9.2、12） |
| 1.15 | 2026-12-30 | kirimasim シリーズの実用性を評価するサンプル kirimasim-uvm-ddr を管理対象に追加。管理対象 19 件と現行 baseline 18 件を区別（2.1、5.2、7.3、9.1、9.2、12、14） |
| 1.16 | 2026-12-30 | kirimasim-uvm-ddr を含む 19 件の baseline をスイート 2026.12.3 として記録（9.2、12） |
| 1.17 | 2026-12-30 | 実行データベース kirima-db を追加。管理対象 20 件と現行 baseline 19 件を区別（2.1、5.2、7.3、9.1、9.2、12、14） |
| 1.18 | 2026-12-30 | kirima-meta の main で PR を任意とし、人間の依頼による親エージェントの直接 push を許可。force push と削除の禁止は維持（3.1、5.1、7.1、7.3） |
| 1.19 | 2026-12-30 | 固定版の照合、単体テストの CI、Linux の標準環境、`regress_min` を追加し、設定の点検状況を更新（2.3、4.2、4.6、7.3、10.1、11、12） |
| 1.20 | 2026-12-30 | kirima-db の形式検証・UNR の取り込み（M1c）を反映し、操作ガイドと現状に合わせて参照先を更新（2.1、3、11、12） |
| 1.21 | 2026-12-30 | 静的検査の kirima-lint を追加。管理対象 21 件と現行の基準版 19 件を区別（2.1、5.2、7.3、9.1、9.2、12、14） |
| 1.22 | 2026-12-30 | 共通 AI 開発方針 1.0 と、文書の参照・コミットのトレーラーの検査を追加（5.2、11、12） |
| 1.23 | 2026-12-30 | 共通 AI 開発方針 1.1 に合わせて、商用製品との比較結果を非公開で保持する例外を廃止。実行・比較・内部調査・出力利用と投稿に関する制限を明記（1.2、4.5、7.4、11） |
| 1.24 | 2026-12-30 | 管理対象 21 件への共通方針 1.1 とコミット検査の導入を記録し、指示ファイルの整備状況を更新（5.2、12） |
| 1.25 | 2026-12-30 | GitHub Actions で日英 README の状況表を更新し、未解決 Issue とそのうちの Bug を集計する手順を追加（11） |
| 1.26 | 2026-12-31 | 共通方針の対象を、本プロジェクトの開発・調査・比較・検証に用いる商用シミュレータとその他の商用EDAツールに明確化（1.2、4.5、7.4、11） |
| 1.27 | 2026-12-31 | 管理 CLI と管理対象の Python の最低要件を 3.12 に揃えた。より新しい版を必要とする手順はそのままとする。 |
| 1.29 | 2027-01-01 | kirima-db と kirima-lint を含む 21 件の基準版 `2027.01.0` を記録（2.1、9.2、12） |
| 1.28 | 2027-01-01 | kirima-lint で main への直接 push とリリースタグの新規作成を認める例外を明記（7.3） |
| 1.30 | 2027-01-02 | 実用性評価のサンプル kirimasim-riscv-soc を追加。管理対象 22 件と基準版 `2027.01.0` の 21 件を区別し、追加時のセキュリティ設定を記録（2.1、5.2、7.3、9.1、9.2、12、14） |
| 1.31 | 2027-01-02 | kirimasim-riscv-soc の ruleset を設定し、kirima-lint と同じ PR 任意とタグ作成の例外を記録（7.3） |
| 1.32 | 2027-01-02 | 等価性検証の kirimasim-lec を追加。管理対象 23 件と基準版 `2027.01.0` の 21 件を区別し、追加時のセキュリティ設定を記録（2.1、5.2、7.3、9.1、9.2、12、14） |

### 1.2 での主な変更

1. antigravity アダプタの成否判定を、公式ドキュメントにない `denied_actions` / `finished_reason` から、JSON の `status` と stderr の拒否通知による判定に変更（5.4）
2. コミットと push をエージェントではなく worker_exec が行う設計に変更。エージェントの実行環境から push 用の認証情報を外し、GitHub の ruleset と組み合わせて main とタグを保護（3.1、7.1、7.3）
3. ワークスペースを kirima-meta の外に統一し、worktree のパスに task_id を追加（6.2）
4. manifest を、人が編集する `manifest.toml` と、プログラムが書く `manifest.lock.json` に分離（4.1、9.1、9.2）
5. 終了コードを、Python の既定（未捕捉例外は 1、argparse の引数エラーは 2）と重ならない番号に変更（10.3）
6. 設定名の統一（`antigravity_implement_mode`）と、再試行回数の区別（タスク単位の `max_attempts`、Run 単位の `max_auto_fix_rounds`）
7. manifest の `ref_type` / `ref` を `branch` / `pin` に整理し、`build_order` を廃止して `depends_on` から順序を求める方式に変更
8. Task Packet のパスをプレースホルダにし、権限指定をバックエンドに依存しない `permission` に変更（9.6、9.7）
9. レビューの根拠データ（ビルドログ、警告数、テスト結果、`--help` 出力）を worker_exec が決まった手順で集める方式に変更（4.3）
10. 自然文の禁止事項を、機械で検査する制約と、プロンプトに渡す注意事項に分離
11. Result Report の例を、IEEE 1800 標準の VPI コールバックを変更する例から差し替え
12. タイムアウトを mode 別に分け、エージェントの実行時間と acceptance コマンドの実行時間を別に管理
13. マージ後に Locked スモークを再実行してから lock する手順を追加（`meta.py verify`）
14. contract.md の承認をハッシュで記録し、承認後の改変を検出（9.9）
15. GitHub Actions での隔週実行の実現方法、公開リポジトリでの定期実行の自動停止、self-hosted runner を使わない方針を明記（11 章）
16. 性能計測の手順（専有実行、複数回の中央値）と、商用ツールの結果を公開保存しない方針を追加（4.5）
17. 使用量と CLI バージョンの記録、Run 単位の予算、全 CLI の自動更新停止を追加
18. slang 独自パッチの上流取り込み判定に `git cherry` を使う方法を追加（4.4）
19. Phase 1 を claude アダプタとローカル実行に絞り、antigravity アダプタを Phase 3 へ移動（12 章）
20. 構成図を Mermaid にし、シーケンス図・状態遷移図・境界の対応表・終了コード表を追加
21. エージェント設定ファイル（`.claude/` など）の変更を既定で禁止（7.2）
22. 外部 CLI 仕様の確認状況（13 章）と未決事項（14 章）を追加

## 1. 概要・目的・責務境界

kirima-meta は、kirimasim（SystemVerilog シミュレータ）と kirimaspice（SPICE 回路シミュレータ）を中核とする、複数リポジトリ構成の EDA ツール群を横断して統括するメタリポジトリであり、マルチエージェント開発の司令塔である。名前から sim を外した `kirima-` プレフィックスにすることで、デジタル、アナログ、ミックスドシグナル、FMI 協調シミュレーション、フォーマル検証、UVM ライブラリと検証環境、エディタ拡張を対等に扱う。

### 1.1 目的

- ビルド・バージョン整合性の保証：独立した複数リポジトリの間で、確実にビルドでき連携動作する組み合わせ（Known Good）を単一の台帳で固定し、検証する。
- 定期レビューの仕組み化：ソースコードとドキュメントの定期レビューを、スケジュール起動とマルチエージェント並列実行で継続的に運用する。
- マルチエージェント協調開発：Claude Code / OpenAI Codex CLI / OpenCode / Antigravity CLI（agy）の 4 つを、親（オーケストレータ）と子（ワーカー）に役割分担し、契約ベースで安全に横断開発する。
- macOS / Linux 分散実行：手元の macOS と Linux ビルドマシンを統一インターフェースで束ね、OS の差を吸収しながらビルド・検証・実装を分散実行する。
- 品質・フォーク負債の可視化：規格適合率と実行性能の時系列推移、上流 slang に対するフォーク差分の滞留を継続的に監視する。

### 1.2 非目標（Non-Goals）

kirima-meta の肥大化と循環依存を防ぐため、次の事項は本リポジトリの責務外とする。

- 各ツールのプロダクションソースコード本体の保持
- 各リポジトリ単体で完結する詳細な単体テスト・網羅的リグレッションの実装
- バイナリ成果物・大容量ログの Git 管理（CI Artifact、Release、ローカルの `runs/` で管理する）
- NFS / SMB などの共有ファイルシステムによる、マシン間の作業ディレクトリ共有
- GitHub Actions から手元のノードを直接操作すること（self-hosted runner を含む）
- 本プロジェクトの開発・調査・比較・検証に用いる商用シミュレータやその他の商用EDAツールの実行、比較、リバースエンジニアリング、内部調査、またはそれらの出力の利用

### 1.3 用語

| 用語 | 意味 |
|---|---|
| 親エージェント | kirima-meta 上で動く LLM エージェント。影響分析、契約作成、タスク分割、診断、横断レビューの統合を担当する |
| 子エージェント | 各リポジトリの worktree 上で動く LLM エージェント。編集またはレビューを担当する |
| dispatch.py | 親側の決定論的オーケストレータ。DAG 解決、ノード選定、監視、Report 集約を行う |
| worker_exec.py | 各ノードで動く決定論的ランナー。準備、エージェント起動、事後検査、コミット、同期を行う |
| Run | 一連のタスクのまとまり。`runs/<run_id>/` に記録する |
| Task Packet | 1 タスクの指示書（TOML） |
| Result Report | 1 タスクの結果（JSON） |
| Known Good | 結合検証を通過したリビジョンの組み合わせ。`manifest.lock.json` に記録する |
| Locked / Bleeding-edge | Known Good の再現検証 / 各リポジトリの追従ブランチ最新での検証 |
| ノード | 実行マシン。`nodes.toml` に定義する |
| backend | エージェント CLI の種類（claude / codex / opencode / antigravity） |
| Adapter | backend ごとの起動方法と成否判定の差を吸収する層 |
| Transport | 実行場所（local / ssh）の差を吸収する層 |
| プラットフォーム | os と arch の組（例：`darwin-arm64`、`linux-x86_64`） |

## 2. 管理対象リポジトリと重点監視境界

### 2.1 管理対象一覧

| 分野 | リポジトリ名 | 種別 | 役割 | 主な依存・連携関係 |
|---|---|---|---|---|
| フロントエンド | kurochan001/slang | Fork | SystemVerilog フロントエンド（上流にない修正を含む） | MikePopoloski/slang のフォーク（タグで固定して運用） |
| 中核 | kirimasim | Core | SystemVerilog シミュレータ本体 | kurochan001/slang をフロントエンドとして利用 |
| 中核 | kirimaspice | Core | SPICE 回路シミュレータ | kirimasim-ams から C API 経由で呼び出される |
| 混在信号 | kirimasim-ams | Bridge | ミックスドシグナル VPI ブリッジ | `--vpi` で kirimasim にロード（Icarus Verilog でも動作）。kirimaspice の C API を利用 |
| 混在信号 | kirimasim-fmi | Bridge | FMI 3 協調シミュレーションマスター（Python、現在 M0） | 将来、kirimasim-ams が作る FMU を実行する予定 |
| 静的検査 | kirima-lint | Tool | Verilog / SystemVerilog の RTL とテストベンチを静的に検査 | 台帳では P0。基準版の CLI は slang `9ab65473` を固定する。共通ビルドとスモークは対象外 |
| 検証ツール | kirimasim-regress | Tool | 検証計画の実行と Excel レポート出力 | kirimasim を実行 |
| 実行データベース | kirima-db | Tool | 実行結果、波形、カバレッジ、反例を `.ksdb` に保存する（M1c） | `make` は単独実行、`regress` は回帰、`formal` は形式検証と kirimasim-unr の保存済みの結果を取り込む |
| 検証ツール | kirimasim-unr | Tool | カバレッジの未達点を、到達可能・到達不能・未決着に分類（Python、現在 U4a） | kirimasim の結果ファイルとカバレッジを読み、2 つの検査器で到達例と証明を探す |
| フォーマル | kirimasim-formal | Fork | 同期 RTL の有界モデル検査（Rust、現在 P1） | mayurkubavat/informal のフォーク。svlang と CaDiCaL を利用 |
| フォーマル | kirimasim-formal-native | Tool | 独自の有界モデル検査器（C++、現在 P3） | kurochan001/slang と Z3 を利用 |
| フォーマル | kirimasim-formal-tests | Test | 2 つの検査器の共通仕様と試験 | 2 つの検査器を実行し、反例を kirimasim で再生 |
| フォーマル | kirimasim-lec | Tool | RTL とゲートネットリストの論理等価性検証（C++26、現在 E2） | CaDiCaL を組み込む。ほかのツールとの連携と slang の利用は計画段階 |
| 適合テスト | kirimasim-tests | Test | IEEE 1800-2023 適合テスト群 | kirimasim から実行 |
| 適合テスト | kirimasim-uvm-tests | Test | IEEE 1800.2 UVM 適合テスト群 | kirimasim から実行 |
| UVM | kirima-uvm | Library | Accellera UVM 2020.3.2 をもとにした UVM ライブラリ（互換モードと修正モード） | kirimasim-uvm-tests で公式版と比較 |
| UVM | kirimasim-uvm-template | Template | UVM 検証環境のテンプレート（現在 M9） | kirimasim、regress、unr、2 つの検査器を実行 |
| UVM | kirimasim-uvm-builder | Generator | ブラウザだけで UVM 案件のキット（ZIP）を作るオフラインのページ（JavaScript、Python） | kirimasim-uvm-template で案件を作り、kirimasim で実行するキットを作る。結合試験で 3 つを固定版で動かす |
| 実用性評価 | kirimasim-uvm-ddr | Example | AXI4 ポートを持つ DDR4 コントローラの UVM 検証で、不具合や機能・性能上の課題を洗い出す | kirimasim-uvm-template から作成。kirimasim、regress、unr、2 つのフォーマル検査器を使い、見つけた課題を各ツールの開発にフィードバックする |
| 実用性評価 | kirimasim-riscv-soc | Example | Ibex（RV32）と CVA6（RV64）の SoC で FreeRTOS、xv6、Linux を動かし、CPU と OS の規模で課題を洗い出す | kirimasim で RTL を実行する。ほかのツールとの連携は計画段階 |
| 操作画面 | kirimasim-vscode | Editor | VS Code 拡張（現在 V2） | 各ツールの実行と結果の表示。kirimasim-uvm-template で案件を作成 |
| 手引き | lsi-verification-handbook | Docs | 実行可能な RTL サンプル集・ハンドブック | kirimasim でサンプルを実行 |
| 測定 | kirimasim-bench | Bench | 他シミュレータとの性能比較ベンチマーク | kirimasim を実行 |

![kirima-meta が管理する 23 リポジトリと、上流の slang・InFormal の関係](docs/diagrams/related-repositories.svg)

各リポジトリの段階、固定している版、受け渡すファイルの形式は、[リポジトリの一覧と連携](docs/repositories.md) にまとめる。

### 2.2 重点監視する 9 つの境界

単体リポジトリの CI では検知しにくい次の境界を、kirima-meta の重点監視対象とする。

![9 つの境界と、受け渡すもの、対応するスモークテスト、導入する Phase](docs/diagrams/interfaces.svg)

| 境界 | 対象 | 主な検査項目 | スモークテスト | 実行するワークフロー | 有効化 |
|---|---|---|---|---|---|
| 1. フロントエンド | kirimasim、kirimasim-formal-native ↔ kurochan001/slang（固定タグ）、MikePopoloski/slang（上流） | タグと SHA の整合、使う側どうしの版の違い、上流からの遅れ、独自パッチの取り込み状況 | 結合ビルドの通過、`meta.py pins` | integration-locked、slang-upstream-watch | Phase 1〜2b |
| 2. VPI | kirimasim ↔ kirimasim-ams、Icarus Verilog | `--vpi` ロード、VPI コールバックの互換性 | `ams_kirimasim`、`ams_iverilog` | integration-locked、integration-bleeding | Phase 2a |
| 3. C API | kirimasim-ams ↔ kirimaspice | C API バージョン、ヘッダ、ABI、時刻同期 | `ams_kirimasim`、`ams_iverilog` | integration-locked、integration-bleeding | Phase 2a |
| 4. 実行・検証 | kirimasim ↔ regress / tests / uvm-tests / bench / handbook | CLI オプション、終了コード、`kirimasim.result/1` などの出力形式の後方互換 | `regress_min`、`handbook_all` | integration-locked、integration-bleeding | Phase 2a |
| 5. フォーマル | kirimasim-formal、kirimasim-formal-native ↔ kirimasim-formal-tests | 引数と終了値、`kirimasim-formal/1`、反例の再生 | `formal_min` | integration-locked、integration-bleeding | Phase 2b |
| 6. カバレッジと証拠 | kirimasim、2 つの検査器 ↔ kirimasim-unr | `kirimasim.coverage/1`、`kirimasim-unr.targets/1`、到達例の再生 | `unr_min` | integration-locked、integration-bleeding | Phase 2b |
| 7. UVM ライブラリ | Accellera UVM、kirima-uvm ↔ kirimasim-uvm-tests、kirimasim-uvm-template | UVM の版、パッチの適用、互換モードと公式版の一致 | `uvm_min` | integration-locked | Phase 2b |
| 8. 検証環境 | kirimasim-uvm-template ↔ kirimasim-vscode と、両者が使う各ツール | `tools.lock.json`、`dv.py create` の JSON 契約、保存済みの結果の読み取り | `template_smoke`、`vscode_check` | integration-locked、integration-bleeding | Phase 2b |
| 9. FMI（計画中） | kirimasim-fmi ↔ kirimasim-ams | FMI 3 FMU の生成と制御インターフェース | `fmi_min` | （kirimasim-fmi の M5 まで無効） | Phase 3 |

### 2.3 lock と各リポジトリの固定版

`manifest.lock.json` は、シリーズ全体で一緒に使うリビジョンの組を 1 つ記録する。一方、各リポジトリは CMake、`versions.json`、`tools.lock.json`、CI のワークフローなどで、使う相手の版をそれぞれ固定している。両者は別々に更新されるため、次のように扱う。

- lock の SHA は、各リポジトリが固定している版を書き換えない。lock は「この組で結合検証を行う（行った）」という記録である。
- slang の lock は、kirimasim が固定しているタグに合わせる。kirimasim-formal-native など、ほかの使う側が違う版を固定していてもよいが、違いは [固定している版の一覧](docs/repositories.md#各リポジトリが固定している版) に記録する。
- `meta.py pins` は[一覧](docs/repositories.md#各リポジトリが固定している版)にある管理対象間の参照を、基準 clone の HEAD から取得する（10.1）。`--repo` は固定する側を選ぶ。SHA を直接比較し、タグだけを指定した参照は手元でコミットに解決する。main 追従、lock 未記録、タグ未取得を区別する。版の違いは警告として示し、合否は結合スモークで決める。

## 3. 全体アーキテクチャ

本システムは、親エージェント（判断）、ディスパッチャ（決定論的制御）、Transport 層（実行場所：local / ssh）、Adapter 層（実行エージェント：claude / codex / opencode / antigravity）を互いに独立させて構成する。

### 3.1 設計原則

1. Task Packet の実行では LLM は判断と編集だけを担う。ビルド、検査、コミット、push、同期、承認の記録は決定論的なスクリプトが行う。kirima-meta 自体の更新は 5.1 に従う。
2. 安全性はプロンプトではなく権限で担保する（サンドボックス、認証情報の有無、サーバー側の保護）。プロンプトでの指示は補助とする。
3. Transport と Adapter は独立させ、どの組み合わせでも同じ Task Packet と Result Report を使う。
4. 成否は CLI の終了コードだけで判断せず、Adapter が正規化した構造化結果で判断する。
5. 人間の承認が必要な操作（契約承認、PR マージ、lock）は、エージェントが実行できない形にする。

### 3.2 構成図

#### 現行のローカルレビュー

![基準 clone、ドライラン、実行許可、ローカルの worker、Result Report を結ぶレビューの流れ](docs/diagrams/review-flow.svg)

`dispatch.py review --dry-run` で根拠データと Task Packet を生成する。人間の実行許可後に `dispatch.py run <run_id>` で同じ Packet を使える。対応する backend は Claude Code と Codex CLI である。 [定期レビューの手順](docs/usage.md#定期レビューの使い方)

#### 分散実行と結合検証の設計

```mermaid
flowchart TB
    H["人間<br/>契約承認・PR マージ・lock 承認"]
    P["親エージェント（kirima-meta 上）<br/>影響分析・契約作成・タスク分割・診断"]
    D["dispatch.py<br/>DAG 解決・ノード選定・監視・Report 集約"]
    subgraph NB["Node B: Linux x86_64"]
        WB["worker_exec.py<br/>準備・事後検査・commit・push"]
        AB["Adapter<br/>claude / codex / opencode / agy"]
    end
    subgraph NA["Node A: macOS arm64"]
        WA["worker_exec.py<br/>準備・事後検査・commit・push"]
        AA["Adapter<br/>claude / codex / opencode / agy"]
    end
    G[("GitHub<br/>agent/run_id/task_id ブランチ")]
    I["結合ビルドと境界スモーク<br/>macOS / Linux、kirimasim / Icarus"]
    H -->|承認| P
    P -->|Task Packet| D
    D -->|local| WA
    D -->|ssh| WB
    WA --> AA
    WB --> AB
    WA -->|検査通過後| G
    WB -->|検査通過後| G
    WA -->|Result Report| D
    WB -->|Result Report| D
    G --> I
    I -->|結果| D
    D -->|集約結果| P
```

### 3.3 契約先行開発の流れ

```mermaid
sequenceDiagram
    actor H as 人間
    participant P as 親エージェント
    participant D as dispatch.py
    participant W as worker_exec.py
    participant A as 子エージェント
    participant G as GitHub
    P->>P: 影響分析と contract.md 作成
    P->>H: 契約の承認依頼
    H->>D: dispatch.py approve（契約ハッシュを記録）
    P->>D: dispatch.py run
    loop depends_on_tasks の順（独立タスクは並列）
        D->>W: Task Packet 送付
        W->>W: worktree 作成と依存の準備
        W->>A: プロンプトと Packet（編集のみ許可）
        A-->>W: 編集済みの worktree
        W->>W: 事後検査と acceptance 実行
        W->>G: commit と push（agent ブランチのみ）
        W-->>D: Result Report
    end
    D->>W: 一時マニフェストで結合ビルドと境界スモーク
    alt 失敗かつ自動修復の回数が上限内
        D->>P: 失敗ログとスタックトレース
        P->>D: 修正タスクを追加
    else 失敗かつ上限超過
        D->>H: 自動停止してエスカレーション
    else 成功
        P->>H: 横断 PR サマリ
        H->>G: 各リポジトリの PR をマージ
        H->>D: meta.py verify（マージ後の SHA で再検証）
        H->>D: meta.py lock（manifest.lock.json 更新の PR 作成）
    end
```

### 3.4 タスクの状態遷移

```mermaid
stateDiagram-v2
    [*] --> pending
    pending --> cancelled: 依存タスクが失敗
    pending --> preparing: 依存完了とノード割り当て
    preparing --> running: worktree と依存の準備完了
    preparing --> infra_error: 通信・認証エラー
    running --> checking: エージェント終了
    running --> timed_out: タイムアウト
    running --> infra_error: 通信・認証エラー
    checking --> rejected: ガードレール違反
    checking --> failed: acceptance 失敗
    checking --> syncing: 検査通過
    syncing --> succeeded: push またはパッチ送付の完了
    timed_out --> pending: 試行上限内
    infra_error --> pending: 試行上限内（別ノード可）
    timed_out --> escalated: 試行上限超過
    infra_error --> escalated: 試行上限超過
    rejected --> escalated
    failed --> [*]: 親が修正タスクを判断
    succeeded --> [*]
    cancelled --> [*]
    escalated --> [*]
```

- 同じ Task Packet の再実行（`max_attempts`）は、タイムアウトと通信・認証エラーだけを対象とする。
- acceptance 失敗（`failed`）は同じタスクを再実行せず、親が修正タスクを新しく発行する。この回数は Run 単位の `max_auto_fix_rounds` で制限する。
- ガードレール違反（`rejected`）は自動修復の対象外とし、人間が判断する。

## 4. コア運用・品質管理要件

### 4.1 バージョン・ビルド整合性管理

- `manifest.toml`（人が編集する）：リポジトリの URL、追従ブランチ、固定方式（`pin`）、依存関係、役割、提供・要求する I/F バージョンを定義する。SHA は書かない。
- `manifest.lock.json`（プログラムが書く）は固定 SHA、必要なタグ、スイートバージョン、検証情報を記録する。書き込みは `meta.py lock` が行う。現行の `lock --baseline` は未検証の基準を記録する。各フィールドの意味は 9.2 を参照する。
  - JSON にした理由：Python 標準ライブラリの `tomllib` は読み込み専用で TOML を書けないが、`json` なら標準ライブラリだけで読み書きできる。人が書いた `manifest.toml` のコメントも保たれる。
- ビルド順：`depends_on` からトポロジカルソートで求める。同じ順位はリポジトリ名の順とし、循環があればエラーにする。
- `scripts/meta.py` は、固定リビジョン（`--locked`）または追従ブランチ最新（`--latest`）での同期、依存順ビルド、基準との差の表示を行う。`sync --ref REPO=REF` で個別にタグ・ブランチ・SHA を指定できる。ビルド先は `<workspace_root>/build/<os>-<arch>/<repo>`、依存のインストール先は `<workspace_root>/prefix/base/<os>-<arch>` を既定とする。
- Phase 2 で検証済み lock を作る手順を次に示す。
  1. 各リポジトリの PR をマージする。
  2. `meta.py verify --latest` で、マージ後の SHA を使い、全必須プラットフォームで結合ビルドと境界スモークを実行する。
  3. 通過した Run を指定して `meta.py lock --verified-run <run_id>` を実行する。
  4. lock は kirima-meta に `lock/<suite_version>` ブランチと PR を作る。integration-locked の通過後に人間がマージする。
  - squash merge や rebase merge では、作業ブランチで検証した SHA と main の SHA が変わる。このため手順 2 は省略しない。

### 4.2 結合スモークテスト・互換性マトリクス

- 境界 E2E スモークテスト（`tests/smoke/`）：数分以内に終わる最小構成の結合テストを置く。
  - `ams_kirimasim`：kirimasim + kirimasim-ams + kirimaspice の最小ミックスドシグナル疎通
  - `ams_iverilog`：Icarus Verilog + kirimasim-ams + kirimaspice の互換性疎通
  - [`regress_min`](tests/smoke/regress_min/run.py)：kirimasim-regress がハンドブックの登録表から生成する Icarus 用の計画から 1 件を実行し、試験名と合否、Excel 報告書の出力を確認する
  - `handbook_all`：lsi-verification-handbook 内の実行可能 RTL サンプル全件の回帰実行
  - `formal_min`：kirimasim-formal-tests の最小の試験群（7 条件）による、2 つの検査器と反例再生の疎通
  - `unr_min`：kirimasim-unr の受け入れ試験のうち、kirimasim と 2 つの検査器を使うもの
  - `uvm_min`：kirimasim-uvm-tests の短いセットによる、公式版と kirima-uvm（互換モード）の判定の比較
  - `template_smoke`：kirimasim-uvm-template の `t_smoke` 1 本の実行
  - `vscode_check`：kirimasim-vscode の `check.sh`（専用の worktree で実行）
  - `fmi_min`：kirimasim-fmi による、kirimasim-ams の FMU の実行（kirimasim-fmi の M5 以降で有効化）
- スモークには各リポジトリにある検査を使い、期待値を kirima-meta に書き写さない。
- `meta.py status` は `manifest.toml` の `provides` / `requires` を静的に照合し、不一致を報告する。C API の実動作は Phase 2 の `ams_*` スモークで検証する。
- 2 つの検証モード：
  - Locked：`manifest.lock.json` の固定 SHA での再現性検証
  - Bleeding-edge：各リポジトリの追従ブランチ（`manifest.toml` の `branch`）最新での破壊的変更の早期検知。MikePopoloski/slang 上流の追従は 4.4 で別に扱う。

### 4.3 定期ソースコード・ドキュメントレビュー基盤

- レビュー観点：
  - `reviews/code-checklist.md`：メモリ安全性と未定義動作、C API / VPI 境界の後方互換性、エラー処理規約の統一、コンパイラ警告の増加、未回収の TODO / FIXME、依存関係の肥大化
  - `reviews/docs-checklist.md`：全体構成図と実態の一致、開発フェーズ表記（kirimasim-fmi の M0 など）の更新漏れ、CLI オプション（`--vpi` など）の記述と実装の差、リンク切れ、手順の再現性

`dispatch.py review` は基準 clone を読み取り、`runs/<run_id>/evidence/<repo>/<platform>/` と `tasks/` に資料を保存する。`diff.json` には以下の現行データと採取時の HEAD を記録する。Task Packet の `base_ref` にも同じ HEAD を固定する。エージェントの作業は読み取り専用とする。

| 根拠データ | 採取方法 |
|---|---|
| 期間内のコミット、変更ファイル、差分統計 | `--since` のタグ、ブランチ、SHA または日付から基準 clone の HEAD までを調べる |
| TODO / FIXME | タグ・ブランチ・SHA の指定時は基準と HEAD の件数を比較する。日付指定時は HEAD の件数を記録する |
| Markdown のリンク切れ | 基準 clone 内を参照する相対リンクを確認する |
| 重要差分、ビルドログと警告数、単体テスト結果の要約、CLI の `--help` | Phase 2 の検証連携で採取手順を追加する。警告数は前回 Known Good と比較する |

レビューは手元から起動する。結果の下書きは `reviews/private/` に置き、人間が公開可否を確認した記録を `reviews/logs/YYYY-MM.md` に載せる。レビューを促す隔週・月次の Issue 起票は 11 章の導入計画に従う。

### 4.4 上流 slang フォーク負債の監視

- 独自パッチのブランチとタグの命名規則（2026-12-10 決定）：パッチは、適用時点の上流コミット（短 SHA）を基底にした `kirimasim/<上流短 SHA>` ブランチに積み、pin のたびに `kirimasim-<上流短 SHA>-<連番>` のタグを付ける（例: 基底 `93c005b9` の 5 番目の pin が `kirimasim-93c005b9-5`）。`manifest.toml` の slang の `branch` と `tag_pattern` はこれを追う。pin の更新（別の上流基底へのリベース）では新しい `kirimasim/<SHA>` ブランチができるため、`manifest.toml` の `branch` を人が更新する。
- `scripts/check-slang-upstream.py`（週次）：
  - kurochan001/slang のベースタグと、MikePopoloski/slang の最新タグおよび master との差（behind のコミット数）、新リリースの有無を調べる。
  - `git cherry` で独自パッチと上流コミットの patch-id を照合し、上流に取り込み済みと判定したパッチを `merged-upstream` の候補として Issue に挙げる。上流でレビュー中に内容が変わったパッチは patch-id が一致しないため、最終判断は人間が行う。
  - 独自パッチが変更したファイル（台帳の `files`）を上流が変更した場合は、リベース時の衝突予告として Issue に追記する。
- `tracking/slang-patches.toml`：独自パッチごとに、コミット、概要、変更ファイル、上流 PR、ステータス（`local-only` / `pr-open` / `merged-upstream` / `dropped`）を記録し、取り込み済みパッチの削除棚卸しに使う。正本は kirimasim の `docs/notes/slang-patches.md` で、ピンを更新したら転記する。基底を替えると正本の番号が付け直されるため、`id` は `SLANG-<上流短 SHA>-<正本の番号>` とする。
- kirimasim-formal（InFormal のフォーク）は、自分の週次ワークフローが上流の更新を PR で提案する。kirima-meta では重ねて監視せず、`sync --fetch-upstream` で差を調べられるようにする。

### 4.5 品質・性能メトリクスの時系列トラッキング

- 収集対象：kirimasim-tests（IEEE 1800-2023）、kirimasim-uvm-tests（IEEE 1800.2）、kirimasim-bench、kirimasim-regress の結果から、Pass / Fail / Skip 数、実行時間、ピークメモリを抽出し、`tracking/metrics/` に JSON / CSV で保存する。
- 退行の判定：
  - 適合テストの退行（Pass → Fail）は、検出した時点でアラートを出す。
  - 性能は、同一条件で N 回（既定 5 回）測った中央値が、前回 Known Good の中央値より閾値（既定 +10%）を超えて悪化した場合に、もう一度測り直し、再現したときだけアラートを出す。
- 計測条件：
  - 性能計測タスクは `[placement] exclusive = true` とし、そのノードで他のタスクを同時に動かさない。
  - 計測ノードを固定し、CPU、メモリ、OS のバージョン、コンパイラとそのバージョン、ビルド種別とフラグ、各リポジトリの SHA を結果と一緒に保存する。
- 実行比較は各プロジェクトが認めたオープンソースのツールに限る。[商用シミュレータとその他の商用EDAツール](AI_POLICY.ja.md#商用シミュレータおよびその他の商用edaツールの取り扱い)は実行・比較せず、第三者にも依頼しない。リバースエンジニアリングや内部調査も行わない。出力や診断は、第三者の結果、集計値、匿名化した要約も含め、`tracking/metrics/`、手元の `runs/`、実行データベース、期待値、AI の入力に取り込まない。

### 4.6 ツールチェーンの統一と横断設計記録（ADR）

- `env/Dockerfile` で Linux の標準ビルド・検証環境（GCC / Clang、CMake、Python、Icarus Verilog など。Phase 2b で Rust、CaDiCaL、Z3、Node.js を追加）をコード化し、ローカルと CI の環境差をなくす。
- エージェント CLI のバージョン管理：
  - 全 CLI の自動更新を止める（設定は 9.4 の `[backends.*.env]`）。
  - `meta.py doctor` がノードごとに各 CLI のバージョンを記録し、Result Report にも記録する。
  - CLI の更新はノード単位で意図的に行い、更新後に doctor と読み取り専用レビューを 1 回通してから本運用に戻す。
- 複数リポジトリにまたがるアーキテクチャ方針（VPI 拡張規約、C API のバージョン付け、時刻同期プロトコル、エラーコード規約など）は `docs/adr/` に ADR 形式で記録する。

## 5. マルチエージェント協調仕様

### 5.1 親・子エージェントの責務分離

- 親エージェント（kirima-meta 上で動作）：影響範囲の分析、contract.md の作成、Task Packet の起票、結合テスト結果の診断、横断レビューの統合を担当する。
  - 書き込めるのは kirima-meta の作業ツリーだけとする。子リポジトリの内容は、Result Report、根拠データ、読み取り専用の基準 clone（6.2）から把握する。
  - 人間から push を依頼されたときは、kirima-meta の `main` に直接コミットし、通常の push で反映できる。PR は任意とする。
  - `dispatch.py approve`、`meta.py lock`、PR のマージは実行しない。kirima-meta の `AGENTS.md` に明記したうえで、approve と lock は端末での対話確認（7.2）を必須にする。
- 子エージェント（各リポジトリの worktree 上で動作）：渡された Task Packet と、そのリポジトリの `AGENTS.md` に従って、編集・単体テスト・ドキュメント更新またはレビューを行い、結果を返す。
  - コミットと push はしない（worker_exec が行う）。
  - 他のリポジトリにはアクセスしない。

### 5.2 指示ファイルの統一（4 ツール共通）

kirima-meta には[共通 AI 開発方針](AI_POLICY.ja.md)を適用する。各プロジェクトは採用版と固有規則を自分の方針に記録し、README とエージェント向け手順から参照する。AI が作成を支援した新しい変更には `Assisted-by: <ツール>:<モデルと版>` を付ける。人による判断とレビューは実際に行われた場合だけ記録する。既存の期待値の変更は実装と別のコミットにする。上流の条件、個別の制限と 7.2 の承認ゲートは維持する。[導入と検査](docs/ai-policy.md)

二重管理を避けるため、kirima-meta と全管理対象リポジトリで次の構成を標準とする。

- `AGENTS.md`（正本）：ビルド手順、テストコマンド、コーディング規約、境界 I/F の制約、禁止事項を書く。Codex CLI、OpenCode、Antigravity CLI はこのファイルを読む。
- `CLAUDE.md`（薄いラッパー）：`@AGENTS.md` で正本を取り込み、Claude Code 固有の補足だけを書く。
  - `CLAUDE.md` があるディレクトリでは、Claude Code は `AGENTS.md` を自動では読まない。このため取り込みの行は必須とする。
  - Claude Code v2.1.277 以降は、`CLAUDE.md` がなければ `AGENTS.md` を直接読む。固有の補足が要らないリポジトリでは `CLAUDE.md` を置かなくてよい。
- 管理対象 23 件の追従先すべてに `AGENTS.md` がある。Phase 2c までに、ビルド・テスト手順と境界ごとの制約を点検する。[整備の状況](docs/repositories.md#指示ファイルと自動検査)
- `GEMINI.md`：作らない。Antigravity は `AGENTS.md` を読む（`GEMINI.md` は後方互換のための読み込み）。
- 上位ディレクトリの読み込みに注意する：Claude Code は作業ディレクトリとその上位ディレクトリの `CLAUDE.md` / `AGENTS.md` を読み込み、Antigravity も作業フォルダの上位（リポジトリルートまで）のルールを読む。このため worktree を他のリポジトリの中に置かない（6.2）。

### 5.3 エージェントアダプタ仕様（`agents/adapters/`）

設計上、アダプタは起動コマンドの構築と実行結果の正規化を担う。現行の Claude Code と Codex CLI では `build_command` が引数リストを返し、`worker_exec.py` が環境変数を組み立てる。次のインターフェースは予定する backend も含めた責務を示す。

- `build_command(packet, node)`：起動コマンド（引数リスト）と環境変数を返す。
- `parse_outcome(exit_code, stdout, stderr)`：正規化した結果を返す。
  - `outcome`：`completed` / `error` / `denied` / `timeout` / `interrupted`
  - `raw_status`：CLI 固有の状態値（そのまま記録）
  - `denied_count` / `denied_details`：拒否された操作
  - `usage`：トークン数、推定費用（取れる場合）
  - `duration_seconds`

| 項目 | claude（Claude Code） | codex（Codex CLI） | opencode（OpenCode） | antigravity（agy） |
|---|---|---|---|---|
| 起動 | `claude -p --output-format stream-json --verbose`（implement は `--output-format json`） | `codex exec --json` | `opencode run --format json --dir <worktree>` | `agy -p --output-format json --print-timeout <秒>s` |
| 作業ディレクトリ | 作業ディレクトリを worktree にして起動 | 作業ディレクトリを worktree にして起動 | `--dir` で指定 | 作業ディレクトリを worktree にして起動（専用フラグなし） |
| read-only（review / docs-check） | `--permission-mode dontAsk`、`--tools=Read,Glob,Grep`、`--restricted`、`--strict-mcp-config`、`--no-session-persistence`、根拠データの `--add-dir` | `--sandbox read-only` | `--agent plan` と `OPENCODE_PERMISSION` で edit / bash を deny | `--mode plan` |
| edit-worktree（implement） | `--permission-mode dontAsk` と `--allowedTools`（Read / Edit / Write と許可したビルドコマンド）、`--disallowedTools "Bash(git commit *)" "Bash(git push *)"` | `--sandbox workspace-write` | `--agent build` と `OPENCODE_PERMISSION` で許可範囲を明示 | `--mode accept-edits`（auto は 5.4 の条件を満たすノードのみ） |
| 使用禁止 | `--dangerously-skip-permissions`、`--permission-mode bypassPermissions` | `--dangerously-bypass-approvals-and-sandbox`、`--sandbox danger-full-access` | `--auto` | `--dangerously-skip-permissions` |
| 成否・拒否の判定 | 終了コード、最後の `result` の `permission_denials`、`system/init` で提示されたツールと MCP サーバー | 終了コード、`turn.failed` / `error` イベント | 終了コード、JSON イベント（書式は実機で確認） | `status` と stderr の拒否通知（5.4） |
| 使用量 | JSON の `total_cost_usd` と使用量 | `turn.completed` の `usage` | JSON イベント（実機で確認） | JSON の `usage` |
| 費用の上限 | `--max-budget-usd`（推定値ベース） | なし（Run 予算で管理） | なし（Run 予算で管理） | なし（Run 予算で管理） |
| 自動更新の停止 | `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` | 未確認（バージョン固定で運用） | `OPENCODE_DISABLE_AUTOUPDATE=true` | `AGY_CLI_DISABLE_AUTO_UPDATE=true` |
| 得意な割り当て例 | 親オーケストレータ、設計、横断コードレビュー | 自律的な実装とテスト修正のループ | ローカル LLM や別プロバイダでのクロスレビュー | 長大コンテキストでの横断ドキュメント点検、仕様整合レビュー |

現行の Codex アダプタは `review` と `docs-check` を受け付ける。起動前に `CODEX_HOME`（既定は `~/.codex`）の `rules/` を検査し、`.rules` ファイルがあれば拒否する。`codex login status` で ChatGPT ログインを確認したうえで、`--sandbox read-only` と `--ask-for-approval never` を指定する。`turn.completed` のトークン使用量と最終メッセージを Result Report に記録し、`turn.failed` / `error` は失敗、`file_change` は読み取り専用違反として扱う。 [Codex の非対話実行](https://learn.chatgpt.com/docs/non-interactive-mode) · [Codex の実行ルール](https://learn.chatgpt.com/docs/agent-configuration/rules)

補足：

- codex の `workspace-write` では、書き込み可能範囲の中でも `.git` が読み取り専用になり、ネットワークも既定で無効になる。エージェントにコミットさせない本設計（3.1）と、依存を worker_exec が事前に用意する方式（9.6 の `[workspace]`）は、この制約に合わせたものでもある。
- claude の `dontAsk` は、許可していない操作を確認待ちにせず自動で拒否する。無人実行で確認待ちのまま止まることを防ぐ。
- claude の read-only では、`--restricted` で user / project / local の設定ファイルを読まず、`--strict-mcp-config` と `ENABLE_CLAUDEAI_MCP_SERVERS=false`（9.4）で MCP サーバーと claude.ai のコネクタを読み込まない。実行者の `~/.claude/settings.json`（`verbose`、フック、プラグイン、許可設定）をレビューに持ち込まないためである。worker_exec は JSONL の `system/init` を検査し、提示されたツールが Read / Glob / Grep だけで、MCP サーバーがないことを確かめる。init がない、または想定外のツールがあれば `rejected`（終了コード 20）にする。
- チェックリストは worktree の外にあって claude からは読めないため、本文をプロンプトに埋め込む。根拠データのディレクトリは `--add-dir` で読めるようにする。read-only で Read / Glob / Grep だけが拒否された場合は、境界が守られているので、拒否を `notes_for_parent` に記録してレビューを採用する（2026-12-13 決定）。それ以外のツールの拒否は `rejected` とする。
- opencode の `OPENCODE_PERMISSION` に渡す JSON の書式と、無人実行で `ask` になった操作の扱いは実機で確認し、`ask` が残らないよう allow / deny を明示する。
- クロスチェックの標準ルール：`agents/config.toml` で、実装を担当した backend とは別の backend をレビューの既定にする（例：codex が実装 → claude がレビュー）。

### 5.4 antigravity アダプタ固有の仕様

- 成否判定：
  - JSON の `status` が `SUCCESS` のときだけ成功とする。`ERROR` / `INVALID` は `error`、`CANCELED` / `INTERRUPTED` は `interrupted`、終了時に `WAITING` / `RUNNING` のままなら `timeout` とする。
  - 無人実行で承認が得られない操作は「soft-deny」になり、実行は止まらず終了コード 0 で終わり、通知は stderr に出る。アダプタは stderr を設定済みのパターンで照合し、一致すれば `denied`（終了コード 20）とする。パターンは実機で確認して `agents/config.toml` に置く。
  - v1.1 にあった `denied_actions` / `finished_reason` は公式ドキュメントにないため使わない。
- タイムアウト：
  - `--print-timeout` は worker_exec 側のタイムアウトより `print_timeout_margin_sec` だけ短く設定する。
  - `--print-timeout` に達したときの終了コードは公式ドキュメントに記載がないため、判定は `status` と worker_exec 側のタイムアウトで行う。挙動は実機で確認する。
- 実行モード：
  - implement の既定は `accept-edits` とする。
  - `auto` はターミナルサンドボックスが必要で、business / enterprise アカウントでは使えない。また v1.4.4 以降の `--sandbox` は、サンドボックスが使えない環境では何もせずに無視される。このため `auto` は、doctor が実際に試して使えると判定したノードでだけ `antigravity_implement_mode = "auto"` を許す。
  - Ubuntu 24.04 の AppArmor 設定で `auto` が使えないという v1.1 の記述は、公式ドキュメントでは確認できなかった。OS で決め打ちせず、doctor の実測で判定する。
- 認証：無人実行はキャッシュ済みの認証情報を使うため、各ノードで一度対話セッションでサインインしておく。未認証の無人実行は認証エラーで終了するので、終了コード 40 に対応させる。
- 自動更新：`AGY_CLI_DISABLE_AUTO_UPDATE=true` を常に設定する。
- 作業ディレクトリ：専用のフラグがないため、worker_exec が作業ディレクトリを worktree にして起動する（`--add-dir` は使わない）。

### 5.5 協調開発の実行パターン

境界横断の機能開発（契約先行の DAG 実行、3.3 の図）：

1. 親が `runs/<run_id>/contract.md` に新しい I/F 契約（C API シグネチャ、VPI の挙動、エラー仕様など）を書き、人間が `dispatch.py approve <run_id>` で承認する。承認時に契約のハッシュが記録される（9.9）。
2. `dispatch.py run` が `depends_on_tasks` に従い、上流のリポジトリから順に各ノードの子エージェントを起動する。独立したタスクは並列に実行する。
3. 全タスクの完了後、作業ブランチを組み合わせた一時マニフェスト（各 Packet の `dependency_overrides`）で、結合ビルドと境界スモーク（macOS / Linux、kirimasim / Icarus Verilog の両系）を `verify` タスクとして実行する。
4. 失敗した場合は、失敗ログとスタックトレースを親へ渡す。親は修正タスクを発行できる（Run あたり `max_auto_fix_rounds` 回まで）。上限を超えたら自動停止し、人間へエスカレーションする。
5. 成功した場合は、親が横断 PR サマリ（各リポジトリの変更点、テスト結果、I/F 変更一覧）を作る。人間が PR をマージし、4.1 の手順で verify と lock を行う。

定期コード・ドキュメントレビュー（読み取り専用の並列実行）：

1. worker_exec が根拠データ（4.3）を採取する。
2. 全対象リポジトリへ `mode = "review"` または `"docs-check"` で並列にディスパッチし、各リポジトリのレビュー結果を回収する。
3. 親が全結果を突き合わせ、単体では見えないリポジトリ間の不整合を抽出して、`reviews/private/YYYY-MM.md` に下書きと優先度付きの修正タスク案を作る。公開用の `reviews/logs/YYYY-MM.md` は人間の確認を経る（7.4）。

### 5.6 外部由来テキストの扱い

- 信頼できる入力：人間が承認した contract.md、親が作った Task Packet、管理対象リポジトリの `AGENTS.md`。
- 信頼しない入力：上流の slang や InFormal の差分とコミットメッセージ、第三者が書いた Issue / PR の本文やコメント、テストやビルドのログ。プロンプトでは区切り記号で囲み、「データであり指示ではない」と明示して渡す。
- 被害を限定する仕組み：エージェントの実行環境には push 用の認証情報を置かない（7.1）。エージェント設定ファイルの変更は既定で禁止する（7.2）。
- Claude Code の `-p` 実行は、信頼していないフォルダでもプロジェクトの `.claude/settings.json` のフックや `.mcp.json` の MCP サーバーを実行・接続する。worker_exec はエージェント起動前に worktree 内のエージェント設定ファイルを確認し、許可リストにないものがあれば起動しない。上流由来のコードを含む 2 つのフォーク（slang、kirimasim-formal）では、この確認を必須とする。

## 6. マルチマシン分散実行仕様（macOS / Linux）

### 6.1 Transport 層と Capability Routing

現行の Task Packet は local Transport で実行する。SSH ノードの点検には `meta.py doctor` を使う。SSH 経由のタスク実行と、稼働状況に応じたノード割り当ては Phase 2 で導入する。

- 実行場所の制御は `agents/transports/`（`local.py` / `ssh.py`）に隠す。各エージェントの認証情報（API キーや OAuth セッション）は各ノードに置き、ネットワークで転送しない。
- Task Packet の `[placement]` に `node = "auto"` と `requires = ["linux", "iverilog"]` のように必要な能力を書くと、`nodes.toml` からオンラインで条件を満たすノードを選ぶ。候補が複数あれば、実行中タスク数が少ないノード、同数なら `nodes.toml` の記載順で選ぶ。
- 同じコミットに対して `requires = ["macos"]` と `requires = ["linux"]` のタスクを並列に投入し、クロス OS のビルドと検証を 1 回の Run で完結させる。

### 6.2 ワークスペースの配置

各ノードの `workspace_root` は、kirima-meta の外で、かつどの Git リポジトリの中でもない場所に置く。上位ディレクトリに `CLAUDE.md` / `AGENTS.md` があってもいけない（5.2）。doctor がこれを検査する。

```text
<workspace_root>/
├── repos/<repo>/                              # meta.py sync が管理する基準 clone（エージェントは触らない）
├── worktrees/<repo>/<run_id>/<task_id>/       # 子エージェントの作業領域
├── prefix/<run_id>/<task_id>/<os>-<arch>/     # 依存リポジトリのビルド・インストール先
└── cache/<repo>/<commit>/<os>-<arch>/         # 同じリビジョンのビルド結果のキャッシュ（任意）
```

- パスに task_id を含めるので、リトライや修正タスクが同じ Run の中で衝突しない。
- 同じブランチを 2 つの worktree でチェックアウトすることはできないため、作業ブランチ名にも task_id を含める（`agent/<run_id>/<task_id>`）。

### 6.3 ノード間のコード・成果物同期

- git-branch モード（標準）：worker_exec が事後検査の通過後にコミットし、`git push <remote> HEAD:refs/heads/agent/<run_id>/<task_id>` のように push 先を明示して push する。それ以外の参照への push は行わない。下流ノードは `git fetch` で該当ブランチを取得して依存ビルドを行う。
- patch-relay モード（リモートを経由しない）：リモートへ一時ブランチを push したくない実験タスクでは、上流ノードの `git format-patch` の出力を親経由で下流ノードへ送り、下流の worktree に適用する。

### 6.4 macOS / Linux 混在環境の対策

- 非対話 SSH の PATH：`nodes.toml` の `env_path` をリモート実行時に明示的に設定し、`/opt/homebrew/bin` やユーザーローカルに入れた各 CLI が見つからない問題を防ぐ。
- ランナーの移植性：`meta.py`、`dispatch.py`、`worker_exec.py` は Python 3.12 以上の標準ライブラリ（`tomllib`、`json`、`subprocess`、`pathlib`、`concurrent.futures` など）だけで実装し、GNU / BSD のシェルコマンドの差を避ける。acceptance コマンドもシェルを介さずに実行する（9.6）。
- ビルドディレクトリ：各ノードのビルド出力先は必ず `build/<os>-<arch>/`（`${BUILD_DIR}`）とし、Mach-O と ELF のバイナリを混在させない。
- 大文字・小文字の衝突検査：大文字小文字を区別しない APFS で通ったコードが、区別する ext4 で失敗するのを防ぐ。worker_exec の事後検査で、`#include` のパスと実ファイル名の一致、大文字小文字だけが違うファイル名の衝突を調べる。
- Run の開始前に `meta.py doctor` でノードを点検する。現行の記録先は `runs/doctor/<timestamp>.json` である。SSH ノードには点検用プローブを送る。次の項目には導入予定の検査も含む。
  - SSH 疎通、Python 3.12 以上、Git / CMake のバージョン
  - `available_backends` に列挙した CLI の存在とバージョン。認証状態の一括点検は Phase 2 の項目である。Codex の ChatGPT ログインは worker が起動直前に点検する
  - agy の `auto` モードと `--sandbox` の実効性（Phase 3）
  - `workspace_root` の配置（6.2 の条件）
  - エージェント起動環境から `strip_env` の変数が消えていること
  - 空きディスク容量

## 7. セキュリティ・暴走防止ガードレール

### 7.1 main とタグを守る多層防御

以下は子リポジトリのタスクに対する防御である。kirima-meta の `main` では、書き込み権限を持つ利用者が PR を経ずに通常の push を行える。親エージェントによる push の条件は 5.1 に定める。

| 層 | 内容 | 防げること |
|---|---|---|
| 1. 役割 | エージェントは編集だけを行い、コミットと push は worker_exec が行う。codex では `.git` がサンドボックスで読み取り専用になる | エージェントによる意図しないコミット |
| 2. 認証情報 | エージェント起動時に `strip_env`（`SSH_AUTH_SOCK`、`GH_TOKEN`、`GITHUB_TOKEN` など）を環境から外す | エージェントのシェル操作からの push |
| 3. push 先の限定 | worker_exec は push 先を `refs/heads/agent/<run_id>/<task_id>` に明示して push する | worker のバグによる誤った push |
| 4. サーバー側 | GitHub の ruleset で main とリリースタグを保護する（7.3） | 上記をすり抜けた push（鍵ファイルを直接読まれた場合を含む） |

パスフレーズなしの SSH 鍵がディスクにある場合、ファイルを読めるエージェントから鍵を使われる可能性は残る。その場合の最終防衛線は第 4 層である。

### 7.2 ガードレール一覧

| 項目 | 決定論的な制御（dispatch.py / worker_exec.py で強制） |
|---|---|
| Git 隔離 | 子エージェントは `<workspace_root>/worktrees/<repo>/<run_id>/<task_id>/` の専用ブランチ上だけで動く。コミットと push は worker_exec が行う |
| 変更パスの制限 | `allowed_paths` の外、または `forbidden_paths` に差分が出たら、タスクを失敗（終了コード 20）にし、同期しない |
| エージェント設定ファイルの保護 | `.github/`、`.claude/`、`.codex/`、`.agents/`、`.mcp.json`、`opencode.json`、`AGENTS.md`、`CLAUDE.md`、`GEMINI.md` を既定で `forbidden_paths` に加える。これらを変更するタスクは Task Packet で明示的に許可し、人間がレビューする |
| 読み取り専用の強制 | `mode = "review"` / `"docs-check"` では各アダプタの read-only 設定（5.3）を強制し、終了時に `git status --porcelain --untracked-files=all` が空であることを確認する。claude では、`system/init` で提示されたツールが Read / Glob / Grep だけで、MCP サーバーがないことも確かめる（5.3） |
| 構造化ステータスの検証 | CLI の終了コードだけでなく、正規化した `outcome`、拒否の有無、acceptance コマンドの終了コードを突き合わせて成否を決める。read-only で Read / Glob / Grep だけが拒否された場合は、記録したうえでレビューを採用する（5.3） |
| 契約の改ざん検出 | Task Packet の `contract_sha256` と、承認記録および現在の contract.md のハッシュが一致しない場合は実行しない |
| 時間の上限 | mode 別のエージェント実行時間（review / docs-check：既定 900 秒、implement：既定 2,700 秒）と、acceptance コマンドの実行時間（既定 1,800 秒）を別々に制限する |
| 回数の上限 | 同じタスクの試行回数 `max_attempts`（既定 2）、Run あたりの自動修復回数 `max_auto_fix_rounds`（既定 2）、ノードごとの最大並列数 `max_concurrency` |
| 使用量の上限 | Run あたりの合計トークン数 `run_token_budget` を超えたら新しいタスクを投入しない。claude には `--max-budget-usd` も設定する |
| 人間の承認ゲート | ① 実装前の contract.md 承認（`dispatch.py approve`）、② 各リポジトリの PR マージ、③ マージ後検証を通った構成の lock。① と ③ は端末での対話確認（契約ハッシュや Run ID の先頭を入力させる）を必須にし、非対話の実行からは通らないようにする |
| 監査証跡 | 契約、承認記録、Task Packet、エージェント実行ログ、Result Report、結合テストログ、summary を `runs/<run_id>/` に保存する。summary のトークン等を伏せ字にしても、`runs/` 全体は Git 管理外とする。公開用の記録は人間が別途確認する（7.4） |

### 7.3 GitHub 側の設定

各管理対象リポジトリと kirima-meta で、次の ruleset を設定する。

- kirima-meta の main は PR を任意とし、force push と削除を禁止する。
- 管理対象の main は force push と削除を禁止する。PR は原則必須とし、kirima-lint と kirimasim-riscv-soc では PR を任意として直接 push を認める。
- リリースタグ（`v*`、`kirimasim-*` など）の作成・更新・削除を制限する。kirima-lint と kirimasim-riscv-soc では `v*` と `kirimasim-*` の新規作成を認め、既存タグの更新と削除を禁止する。
- kirima-lint と kirimasim-riscv-soc の例外は GitHub 上の保護ルールに限る。親エージェントによる子リポジトリの main やタグへの push は引き続き禁止する。
- `agent/**`：作成と push を許可（定期的に `meta.py cleanup` で削除する）
- 2026-12-30 に kirima-meta の `Protect main` から PR 必須の条件だけを外した。同日、各管理対象リポジトリのブランチとタグの設定を点検した。
- bypass リストは空にする。所有者を bypass に入れると、所有者の認証情報を使った push が保護をすり抜けるためである。

各管理対象リポジトリと kirima-meta で、次のセキュリティ機能も有効にする。フォーク（slang、kirimasim-formal）も対象とする。

- 非公開の脆弱性報告（private vulnerability reporting）：未修正の脆弱性を公開 Issue に書かずに報告してもらう窓口にする（[SECURITY.md](SECURITY.md)）
- 秘密情報のスキャン（secret scanning）と push protection：履歴に残った認証情報を検出し、認証情報を含む push を止める
- Dependabot alerts：依存パッケージの既知の脆弱性を通知する
- 2026-12-27 の時点で、kirima-meta と当時の管理対象 18 件すべてで上の 3 つが有効だった。修正 PR を自動で作る Dependabot security updates は無効だった。後から追加した kirimasim-uvm-ddr はこの調査の対象外である。
- 2026-12-30 に kirima-db でも上の 3 つが有効であることを確認した。kirima-lint は 2027-01-01 に管理者の承認に基づく整備と再点検を完了した（[#21](https://github.com/kurochan001/kirima-meta/issues/21)）。
- 2027-01-02 に kirimasim-riscv-soc を確認した。secret scanning と push protection は有効だった。無効だった Dependabot alerts と非公開の脆弱性報告は、同日に有効にした。同日、管理者の指示で ruleset `Protect main`（main の force push と削除を禁止）と `Protect release tags`（`v*` と `kirimasim-*` の更新と削除を禁止）を設定した。bypass リストは空である。
- 2027-01-02 に kirimasim-lec を確認した。公開 API で見える範囲では、ruleset は未設定、非公開の脆弱性報告は無効だった。secret scanning、push protection、Dependabot alerts は未確認である。設定は管理者が行う。
- 管理対象にリポジトリを加えるときは、ruleset と合わせてこれらの設定も確認する。確認には `gh api repos/<owner>/<repo>` の `security_and_analysis`、`gh api repos/<owner>/<repo>/private-vulnerability-reporting`、`gh api repos/<owner>/<repo>/vulnerability-alerts`（有効なら 204）を使う。

### 7.4 公開リポジトリでの情報管理

- 4.5 の対象製品の出力や診断は Issue、PR、コメント、Discussions、添付や外部リンクでも受け付けない。引用・転送を避け、規格の節番号と自作の再現例を求める。
- `nodes.toml` は公開用の設定例とし、個人のユーザー名、実際のホスト名、IP アドレス等は書かない。環境固有の設定は Git 管理外の `nodes.local.toml` に置く。
- `runs/`、`reviews/private/`、`HANDOFF.local.md` は公開しない。`reviews/logs/` に載せるのは、機密情報、個人情報、対象となる商用シミュレータやその他の商用EDAツールの出力や診断、未修正の脆弱性情報を含まないことを人間が確認した記録だけとする。
- 公開前には現行ファイルに加え、全ブランチ・タグの履歴、コミットのメールアドレス、Issue / PR、Release / Artifact を確認する。通常の削除コミットや .gitignore では過去の履歴は消えない。
- ガードレールや伏せ字処理は情報漏えいが起きないことを保証するものではない。第三者の変更は確認前に実行せず、外部 LLM に送ってよいデータだけを入力する。詳しくは [SECURITY.md](SECURITY.md) を参照する。

## 8. ディレクトリ構成

現行のファイルと、今後の導入を予定している配置を示す。提供状況は 12 章を参照する。

```text
kirima-meta/
├── README.md                       # 全体構成図、スイート概要、クイックスタート
├── README.ja.md                    # 日本語の README
├── SPEC.md                         # 本仕様書
├── SPEC.en.md                      # 本仕様書の英訳
├── HANDOFF.md                      # 環境に依存しない開発・運用の引き継ぎ
├── HANDOFF.en.md                   # 引き継ぎの英訳
├── SECURITY.md / SECURITY.en.md    # セキュリティと公開前チェック（日・英）
├── AGENTS.md                       # 親エージェント用の正本ルール
├── CLAUDE.md                       # @AGENTS.md の取り込みと Claude Code 固有の補足
├── manifest.toml                   # 管理対象リポジトリの定義（人が編集）
├── manifest.lock.json              # 固定 SHA と検証情報（現在は未検証 baseline）
├── nodes.toml                      # 公開用ノード定義例
├── nodes.local.toml                # 個人環境の定義（任意、Git 管理外）
├── tracking/
│   ├── slang-patches.toml          # kurochan001/slang 独自パッチ台帳
│   └── metrics/                    # 適合率・性能の時系列データ（JSON / CSV）
├── agents/
│   ├── config.toml                 # 既定 backend、上限値、セキュリティ設定、リポジトリ別設定
│   ├── transports/
│   │   ├── base.py                 # Transport 共通インターフェース
│   │   ├── local.py                # 自マシンでの実行
│   │   └── ssh.py                  # SSH でのリモート実行
│   ├── adapters/
│   │   ├── base.py                 # Adapter 共通インターフェースと正規化結果の型
│   │   ├── claude_code.py
│   │   ├── codex.py
│   │   ├── opencode.py
│   │   └── antigravity.py
│   └── prompts/
│       ├── orchestrator.md         # 親用：契約作成、タスク分割、診断
│       ├── worker-implement.md     # 子用：編集、単体テスト、結果の書き方
│       └── worker-review.md        # 子用：読み取り専用レビュー
├── scripts/
│   ├── meta.py                     # 統合 CLI（doctor / sync / build / status / pins / verify / lock / cleanup）
│   ├── dispatch.py                 # 親側：approve / run / review
│   ├── worker_exec.py              # ノード側：準備、エージェント起動、事後検査、コミット、同期
│   ├── collect-diff.py             # 定期レビュー用の期間差分の集約
│   ├── check-slang-upstream.py     # MikePopoloski/slang との差の監視
│   ├── aggregate-metrics.py        # テスト・ベンチ結果の集計と退行判定
│   └── lib/                        # 共通モジュール（manifest、packet、終了コード、伏せ字処理など）
├── tests/
│   └── smoke/
│       ├── ams_kirimasim/          # kirimasim + kirimasim-ams + kirimaspice
│       ├── ams_iverilog/           # Icarus Verilog + kirimasim-ams + kirimaspice
│       ├── regress_min/            # kirimasim-regress の最小実行
│       ├── handbook_all/           # lsi-verification-handbook のサンプル全件
│       ├── formal_min/             # 2 つの検査器と反例再生
│       ├── unr_min/                # 未達カバレッジの分析
│       ├── uvm_min/                # 公式版と kirima-uvm の比較
│       ├── template_smoke/         # kirimasim-uvm-template の t_smoke
│       ├── vscode_check/           # kirimasim-vscode の check.sh
│       └── fmi_min/                # kirimasim-fmi の結合確認（M5 以降で有効化）
├── reviews/
│   ├── code-checklist.md
│   ├── code-checklist.en.md
│   ├── docs-checklist.md
│   ├── docs-checklist.en.md
│   ├── logs/                       # 公開可否を確認した定期レビューの記録（YYYY-MM.md）
│   └── private/                    # レビュー下書き（Git 管理外）
├── docs/
│   ├── repositories.md / .en.md    # 管理対象の段階、固定版、受け渡す形式の一覧
│   ├── roadmap.md / .en.md         # 段階ごとの作業と手順
│   ├── diagrams/                   # README、SPEC、docs で使う日英の SVG 図
│   └── adr/                        # 横断設計決定記録（0001-*.md）
├── env/
│   └── Dockerfile                  # Linux の統一ビルド・検証環境
├── runs/                           # 実行記録（すべて Git 管理外）
└── .github/
    ├── ISSUE_TEMPLATE/
    │   ├── periodic-review.md
    │   └── cross-repo-task.md
    └── workflows/
        ├── integration-locked.yml   # PR 時と週次：Known Good 構成の結合検証
        ├── integration-bleeding.yml # 週次：追従ブランチ最新での破壊的変更の検知
        ├── slang-upstream-watch.yml # 週次：slang 上流の更新チェック
        └── schedule-review.yml      # 週次起動：隔週と月次の判定、定期レビュー Issue の起票
```

`.gitignore` には少なくとも次を入れ、ローカル設定、引き継ぎ、実行記録を Git 管理外にする。

```text
/nodes.local.toml
/HANDOFF.local.md
/runs/
/reviews/private/
```

## 9. 設定・プロトコルデータスキーマ

以下の値はすべて例である。

### 9.1 manifest.toml

各リポジトリの `build_commands`（任意）は、`build` の既定手順を上書きするコマンド文字列の配列である。`${SRC}`、`${BUILD_DIR}`、`${PREFIX}`、`${PLATFORM}`、`${JOBS}` を引数に使える。`meta.py` はコマンド文字列を引数に分割してから変数を展開し、シェルを介さずに実行する。

次は主な書き方の抜粋である。23 リポジトリの現行の定義は [manifest.toml](manifest.toml) を正とする。

```toml
[meta]
schema_version = 2
suite = "kirima"

[repos.slang]
url = "https://github.com/kurochan001/slang.git"
upstream_url = "https://github.com/MikePopoloski/slang.git"
upstream_branch = "master"
role = "frontend"
branch = "kirimasim/93c005b9" # フォークで独自パッチを積むブランチ（Bleeding-edge で使用）
pin = "tag"                    # lock 時にタグとコミットの両方を記録する
tag_pattern = "kirimasim-*"
build = "cmake"

[repos.kirimaspice]
url = "https://github.com/kurochan001/kirimaspice.git"
role = "spice"
branch = "main"
pin = "commit"
build = "cmake"
provides = { capi = "1" }    # C API のメジャーバージョン（status が要求宣言と照合）

[repos.kirimasim-ams]
url = "https://github.com/kurochan001/kirimasim-ams.git"
role = "bridge"
branch = "main"
pin = "commit"
depends_on = ["kirimasim", "kirimaspice"]
compat_simulators = ["kirimasim", "iverilog"]
requires = { "kirimaspice.capi" = "1" }
build = "cmake"

[repos.kirimasim-formal-tests]
url = "https://github.com/kurochan001/kirimasim-formal-tests.git"
role = "conformance-test"
standard = "kirimasim-formal spec 0.2"
branch = "main"
pin = "commit"
depends_on = ["kirimasim", "kirimasim-formal", "kirimasim-formal-native"]
build = "python"
```

| キー | 必須 | 意味 |
|---|:---:|---|
| `url`、`branch` | ○ | 取得元と、`sync --latest` が追うブランチ |
| `pin` | ○ | `commit`、または `tag`（`tag_pattern` が必要） |
| `build` |  | `cmake` / `python` / `none`（既定）。`build_commands` で上書きできる |
| `depends_on` |  | 実行やビルドで使うリポジトリ。ビルド順を決める。循環はエラー |
| `provides` / `requires` |  | I/F のバージョン。`status` が照合する |
| `upstream_url`、`upstream_branch` |  | フォークの上流。`sync --fetch-upstream` で取得する |
| `role`、`status`、`standard`、`compat_simulators`、`smoke_enabled` |  | 説明と、Phase 2 以降で使う属性。`status` は各リポジトリの開発段階 |

表にないキーは、打ち間違いを防ぐためエラーにする。

### 9.2 manifest.lock.json

| 項目 | 未検証 baseline（現行） | 検証済み Known Good（Phase 2） |
|---|---|---|
| 記録コマンド | `lock --baseline --suite-version <ver>` | `lock --verified-run <run_id> --suite-version <ver>` |
| `baseline` | `true` | `false` |
| `verified_by_run` | `null` | マージ後検証を通過した Run ID |
| `verified_platforms` | `[]` | 結合検証を通過したプラットフォーム |
| `repos` | 基準 clone から記録した SHA と、タグ固定のリポジトリのタグ | 同じ形式で検証済みのリビジョンを記録 |

現行の [manifest.lock.json](manifest.lock.json) は、スイート `2027.01.0` の未検証の baseline で、管理対象 23 件のうち 21 件の版を記録している。2027-01-02 に加えた kirimasim-riscv-soc と kirimasim-lec は記録がないため、次の baseline までは `sync --locked --ref kirimasim-riscv-soc=origin/main --ref kirimasim-lec=origin/main` で同期する。 [新しい baseline の手順](docs/roadmap.md#新しい-baseline-を記録する手順)

次は Phase 2 の検証済み lock の例である。`repos` には manifest の全リポジトリが入るが、ここでは 4 件に省略した。

```json
{
  "schema_version": 1,
  "suite_version": "2026.12.0",
  "locked_at": "2026-12-09T12:00:00+09:00",
  "baseline": false,
  "verified_by_run": "20261209-post-merge",
  "verified_platforms": ["darwin-arm64", "linux-x86_64"],
  "repos": {
    "slang": {"tag": "kirimasim-93c005b9-5", "commit": "<40-char-sha>"},
    "kirimasim": {"commit": "<40-char-sha>"},
    "kirimaspice": {"commit": "<40-char-sha>"},
    "kirimasim-ams": {"commit": "<40-char-sha>"}
  }
}
```

### 9.3 nodes.toml

`nodes.local.toml` が存在すれば `nodes.toml` 全体に代わって読み込む。local ノードの `workspace_root` は絶対パスまたは `~/` で始まるパスを指定できる。ssh ノードには接続先の絶対パスを指定する。個人環境の設定は公開しない。

```toml
[meta]
schema_version = 2
default_git_exchange_remote = "origin"

[nodes.mac-main]
os = "darwin"
arch = "arm64"
transport = "local"
workspace_root = "~/kirima-workspaces"   # kirima-meta や他の Git リポジトリの外に置く
available_backends = ["claude", "codex", "opencode", "antigravity"]
antigravity_implement_mode = "accept-edits"       # "accept-edits" | "auto"（auto は doctor が可と判定した場合のみ）
capabilities = ["macos", "clang", "python", "orchestrator"]
max_concurrency = 2

[nodes.linux-build01]
os = "linux"
arch = "x86_64"
transport = "ssh"
ssh_host = "linux-build01"
workspace_root = "/home/dev/kirima-workspaces"
env_path = "/home/dev/.local/bin:/home/dev/.npm-global/bin:/usr/local/bin:/usr/bin:/bin"
available_backends = ["claude", "codex", "opencode", "antigravity"]
antigravity_implement_mode = "accept-edits"
capabilities = ["linux", "gcc", "clang", "iverilog", "spice", "docker", "heavy-regress", "bench"]
max_concurrency = 4
```

### 9.4 agents/config.toml

```toml
[defaults]
orchestrator_backend = "claude"
implement_backend = "codex"
review_backend = "claude"            # 実装と別の backend でクロスレビュー
docs_review_backend = "claude"       # Phase 3 で antigravity へ切り替える予定
artifact_sync = "git-branch"         # "git-branch" | "patch-relay"

[limits]
review_agent_timeout_sec = 900
implement_agent_timeout_sec = 2700
acceptance_timeout_sec = 1800
max_attempts = 2                     # タスク単位：タイムアウトと通信・認証エラー時の試行回数（初回を含む）
max_auto_fix_rounds = 2              # Run 単位：親が修正タスクを発行できる回数
run_token_budget = 5000000           # Run 単位：全エージェントの合計トークン数の上限
claude_max_budget_usd = 5.0          # claude の --max-budget-usd（タスク単位、推定値ベース）

[security]
# エージェント起動時に環境から外す変数（push 用の認証情報など）
strip_env = ["SSH_AUTH_SOCK", "GH_TOKEN", "GITHUB_TOKEN", "GIT_ASKPASS", "SSH_ASKPASS"]
# 起動する backend 以外の API キーも外す
strip_other_backend_keys = true
# 既定で変更を禁止するパス（Task Packet の forbidden_paths に常に追加）
default_forbidden_paths = [
  ".github/", ".claude/", ".codex/", ".agents/",
  ".mcp.json", "opencode.json", "AGENTS.md", "CLAUDE.md", "GEMINI.md",
]

[backends.claude.env]
CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC = "1"
ENABLE_CLAUDEAI_MCP_SERVERS = "false"   # claude.ai のコネクタ（MCP）を読み込まない

[backends.opencode.env]
OPENCODE_DISABLE_AUTOUPDATE = "true"

[backends.antigravity]
output_format = "json"
print_timeout_margin_sec = 60        # worker 側のタイムアウトより短くする
soft_deny_stderr_patterns = []       # 実機で確認した拒否通知の書式を登録する

[backends.antigravity.env]
AGY_CLI_DISABLE_AUTO_UPDATE = "true"

[repos.kirimasim]
implement_requires = ["linux", "clang"]
review_requires = ["macos"]

[repos.kirimasim-ams]
implement_requires = ["linux", "iverilog"]
cross_os_verify = [["linux", "iverilog"], ["macos", "clang"]]

[repos.kirimaspice]
implement_requires = ["linux", "gcc"]

[repos.kirimasim-fmi]
implement_requires = ["python"]

[repos.kirimasim-formal]
implement_requires = ["linux"]

[repos.kirimasim-formal-native]
implement_requires = ["linux", "gcc"]

[repos.lsi-verification-handbook]
implement_backend = "claude"
```

### 9.5 tracking/slang-patches.toml

```toml
[[patch]]
id = "SLANG-93c005b9-01"             # SLANG-<上流短 SHA>-<kirimasim の台帳の番号>
commit = "<40-char-sha>"
summary = "Fix AST handling for ..."
files = ["source/ast/..."]           # check-slang-upstream.py が自動で記入
upstream_pr = "https://github.com/MikePopoloski/slang/pull/xxxx"
status = "pr-open"                   # local-only | pr-open | merged-upstream | dropped
upstream_commit = ""                 # 上流取り込みを確認したら記入
added_at = "2026-10-01"
notes = "上流取り込み済みを確認できたら削除"
```

### 9.6 Task Packet（`runs/<run_id>/tasks/<task_id>.toml`）

```toml
[task]
run_id = "20261209-ams-sync"
task_id = "T02-kirimasim-ams"
target_repo = "kirimasim-ams"
base_ref = "main"
work_branch = "agent/20261209-ams-sync/T02-kirimasim-ams"
depends_on_tasks = ["T01-kirimaspice"]
artifact_sync = "git-branch"         # "git-branch" | "patch-relay"

[placement]
node = "auto"                        # "auto" または明示したノード名
requires = ["linux", "iverilog"]
exclusive = false                    # true ならそのノードで他のタスクを同時に動かさない

[executor]
backend = "codex"                    # "claude" | "codex" | "opencode" | "antigravity" | "none"
model = "default"
mode = "implement"                   # "implement" | "review" | "docs-check" | "verify"
permission = "edit-worktree"         # "edit-worktree" | "read-only"（review / docs-check は read-only を強制）
agent_timeout_sec = 2700
max_attempts = 2

[objective]
summary = "kirimaspice の新しい C API に合わせて VPI ブリッジを更新し、Icarus Verilog 互換も確認する"
contract_doc = "runs/20261209-ams-sync/contract.md"
contract_sha256 = "<64-char-hex>"

[workspace]
# 依存リポジトリの取得元。書かなかったリポジトリは manifest.lock.json の SHA を使う
dependency_overrides = { kirimaspice = "task:T01-kirimaspice" }
network = false                      # 依存の取得は worker_exec が事前に行う

[constraints]
# worker_exec が機械的に検査する
allowed_paths = ["src/", "include/", "tests/", "README.md"]
forbidden_paths = []                 # config.toml の default_forbidden_paths が常に追加される

[guidance]
# プロンプトに渡す注意事項（機械的な検査はしない。検査はスモークテストで行う）
notes = [
  "Icarus Verilog 互換を壊さない（ams_iverilog スモークで検証される）",
  "C API の変更は contract.md の範囲に限る",
]

[acceptance]
timeout_sec = 1800
required_commands = [
  "cmake -B ${BUILD_DIR} -S . -DCMAKE_PREFIX_PATH=${DEPS_PREFIX}",
  "cmake --build ${BUILD_DIR}",
  "ctest --test-dir ${BUILD_DIR} --output-on-failure",
]
```

- `backend = "none"` は `mode = "verify"` 専用で、エージェントを起動せず、依存の準備と acceptance コマンド（結合ビルドとスモーク）だけを行う。
- acceptance コマンドは、プレースホルダを展開したあと `shlex.split` で分割し、シェルを介さずに実行する。パイプやリダイレクトは使えない。
- `network = false` を強制できるのは codex（サンドボックス）だけで、他の backend では許可ツールの設定による努力目標とする。

### 9.7 プレースホルダ

| 名前 | 展開される値 |
|---|---|
| `${WORKTREE}` | `<workspace_root>/worktrees/<repo>/<run_id>/<task_id>` |
| `${BUILD_DIR}` | `build/<os>-<arch>`（worktree からの相対パス） |
| `${DEPS_PREFIX}` | `<workspace_root>/prefix/<run_id>/<task_id>/<os>-<arch>` |
| `${PLATFORM}` | `<os>-<arch>`（例：`linux-x86_64`） |
| `${RUN_ID}` / `${TASK_ID}` | Task Packet の値 |

### 9.8 Result Report（`runs/<run_id>/reports/<task_id>.json`）

```json
{
  "schema_version": 2,
  "run_id": "20261209-ams-sync",
  "task_id": "T02-kirimasim-ams",
  "repo": "kirimasim-ams",
  "node": "linux-build01",
  "platform": "linux-x86_64",
  "attempt": 1,
  "status": "succeeded",
  "exit_code": 0,
  "agent": {
    "backend": "codex",
    "cli_version": "<version>",
    "model": "default",
    "outcome": "completed",
    "raw_status": null,
    "denied_count": 0,
    "denied_details": [],
    "duration_seconds": 812.4,
    "usage": {"input_tokens": 0, "output_tokens": 0, "cost_usd": null}
  },
  "contract_sha256": "<64-char-hex>",
  "branch": "agent/20261209-ams-sync/T02-kirimasim-ams",
  "base_commit": "<40-char-sha>",
  "head_commit": "<40-char-sha>",
  "changed_files": ["src/spice_bridge.cpp", "tests/test_sync.sv"],
  "guardrails": {
    "allowed_paths_ok": true,
    "forbidden_paths_ok": true,
    "case_collision_ok": true,
    "read_only_ok": null,
    "contract_unchanged_ok": true
  },
  "checks": [
    {"cmd": "cmake --build build/linux-x86_64", "exit_code": 0, "duration_seconds": 95.2},
    {"cmd": "ctest --test-dir build/linux-x86_64 --output-on-failure", "exit_code": 0, "duration_seconds": 41.7}
  ],
  "interface_changes": [
    "kirimaspice C API v2 のステップ実行関数（contract.md の C-1）に追従。VPI 側の公開挙動は変更なし"
  ],
  "open_issues": [],
  "notes_for_parent": "ctest は linux-build01 で通過。Icarus 互換は結合段階の ams_iverilog で確認する"
}
```

`status` の値は 3.4 の状態名（`succeeded` / `failed` / `rejected` / `timed_out` / `infra_error` / `cancelled` / `escalated`）を使う。

### 9.9 contract.md の必須項目と承認記録

contract.md には次の項目を書く。

- 契約 ID、対象 Run、関係するリポジトリ
- 変更する I/F の一覧（種別：C API / VPI / CLI / ファイル形式、変更前と変更後、互換性：後方互換 / 破壊的）
- I/F バージョンの変更（例：kirimaspice の `capi` を 1 から 2 へ）
- エラー仕様
- 互換性を確認するスモークテスト
- 範囲外とすること

承認欄は本文に持たない。本文を変えるとハッシュが変わるためである。`dispatch.py approve <run_id>` が `runs/<run_id>/approval.json` に次の形で記録する。

```json
{
  "run_id": "20261209-ams-sync",
  "contract_sha256": "<64-char-hex>",
  "approved_by": "<git user.name>",
  "approved_at": "2026-12-09T12:30:00+09:00"
}
```

## 10. CLI インターフェース仕様

### 10.1 統合管理 CLI（`scripts/meta.py`）

| サブコマンド | 現行の動作 | 主なオプション |
|---|---|---|
| `meta.py doctor` | ローカルと設定済み SSH ノードを点検する | `--node <name>`、`--json` |
| `meta.py sync` | ローカルの基準 clone を clone / fetch / checkout する | `--locked` または `--latest`、`--node <name>`、`--repo <name>`、`--ref REPO=REF`、`--fetch-upstream` |
| `meta.py build` | ローカルで依存順にビルドする。`--repo` で対象を指定した場合は、その対象を依存順に並べて処理する | `--node <name>`、`--repo <name>`、`--jobs <n>`、`--dry-run`、`--keep-going` |
| `meta.py status` | lock、HEAD、ローカルのリモート追跡 ref の差と、manifest の I/F 宣言の整合を表示する。`--fetch` で表示前に追跡先を更新できる | `--node <name>`、`--fetch`、`--json` |
| `meta.py pins` | 固定版と lock の差を警告する（2.3）。差だけなら終了コード 0、対象ファイルを読めない、または解析できないときは 10 | `--node <name>`、`--repo <name>`、`--json` |
| `meta.py lock` | 人間の端末確認後に未検証の基準を記録し、ブランチと PR の作成手順を表示する | `--baseline`、`--suite-version <ver>`、`--node <name>` |

| Phase 2 の予定 | 動作 | 主なオプション |
|---|---|---|
| `meta.py verify` | 全必須プラットフォームで候補リビジョンの結合ビルドと境界スモークを実行する | `--latest` / `--from-run <run_id>` |
| `meta.py build --smoke` | ビルドに境界スモークを組み合わせる | `--smoke` |
| `meta.py lock --verified-run` | 端末での対話確認を経て、検証済み SHA を記録し、`lock/<suite_version>` ブランチと PR を作る | `--verified-run <run_id>`、`--suite-version <ver>` |
| `meta.py cleanup <run_id>` | 全ノードから該当 Run の worktree、prefix、`agent/<run_id>/*` ブランチを削除する | `--remote`、`--dry-run` |

### 10.2 オーケストレーション CLI

| 現行のコマンド | 動作 |
|---|---|
| `dispatch.py approve <run_id>` | contract.md のハッシュを表示し、端末で先頭 8 文字を入力させて承認を記録する（9.9） |
| `dispatch.py run <run_id>` | `runs/<run_id>/tasks/*.toml` を読み込み、契約付きタスクの承認確認、DAG 解決、ローカル実行、Report の集約を行う |
| `dispatch.py review --since REF` | 根拠データを採取し、`--kind code` / `docs` / `all` と `--repo` の指定に従って Task Packet を生成する。`--dry-run` 指定時は資料の生成で終了し、本実行ではタスク投入と結果集約を行う |
| `worker_exec.py --packet <path> --report <path>` | 専用 worktree を作成し、設定ファイルの検査、Claude / Codex の読み取り専用実行、結果の正規化、HEAD と差分の事後検査、Result Report の出力を行う |

`dispatch.py run` / `review` と `worker_exec.py` では `--claude-bin` / `--codex-bin` で CLI のパスを指定できる。`review` / `docs-check` の本実行は、外部サービスに渡す内容を人間が確認してから行う。

Phase 2 の実装タスクに向けた worker の処理順序を次に示す。

1. worktree の作成
2. 依存の準備（`dependency_overrides` を反映）と、エージェント設定ファイルの確認（5.6）
3. Adapter の起動（`backend = "none"` では省略）
4. 結果の正規化とガードレールの事後検査
5. acceptance コマンドの実行
6. コミットと同期（git-branch / patch-relay）
7. Result Report の出力

### 10.3 終了コード

| コード | 意味 | 自動の扱い |
|---|---|---|
| 0 | 正常完了 | 次のタスクへ進む |
| 10 | ビルド・テスト（acceptance）の失敗 | 親へ報告し、親が修正タスクを判断する |
| 20 | ガードレール違反（パス外の変更、read-only 違反、大文字小文字の衝突、エージェントの操作拒否、契約の不一致） | 自動修復しない。人間へエスカレーションする |
| 30 | タイムアウト・中断 | `max_attempts` まで再実行する |
| 40 | ノード通信・認証のエラー | 別ノードへの割り当ても含め、`max_attempts` まで再実行する |
| 50 | 内部エラー（worker_exec の想定外の例外、Task Packet の不正） | 停止し、人間へエスカレーションする |

- 1 と 2 は意図的に使わない。Python は未捕捉の例外で 1、argparse は引数エラーで 2 を返すため、これらが返ったときは 50 として扱う。
- worker_exec は最上位で例外を捕捉し、必ず Result Report を書いてから終了する。成否の正本は Result Report の `status` とし、終了コードは補助とする。
- エージェント CLI が SIGTERM で終了した場合（例：Claude Code は 143）は 30 に対応させる。

## 11. 定期運用・自動化サイクル

[AI 方針の CI](.github/workflows/ai-policy.yml) は `main` への push と PR で日英の方針、商用EDAツールに関する規定の記載と参照を検査し、対象範囲のコミットについて申告されたトレーラーを検査する。未申告の AI 利用、実際の実行履歴や出力の由来は判定できない。[手元の検査](docs/ai-policy.md)

GitHub Actions では単体テスト、AI 方針の検査、[リポジトリ状況表の更新](docs/usage.md#リポジトリ状況表)を行う。残りの自動化は今後追加する。手元での定期レビューは [操作ガイドの手順](docs/usage.md#定期レビューの使い方) で実行する。

| 頻度 | 起動 | 実行場所 | 内容 | 出力・アクション |
|---|---|---|---|---|
| PR と main への push ごと | `pull_request` / `push` | GitHub Actions（Linux と macOS のホストランナー） | `tests/unit` | 単体テストの結果 |
| PR と main への push ごと | `pull_request` / `push` | GitHub Actions（Linux） | `scripts/check_ai_policy.py --shared` と対象の SHA | 方針の参照とトレーラーの検査結果 |
| 6 時間ごと・手動 | `schedule` / `workflow_dispatch` | GitHub Actions（Linux） | 管理台帳の追従先と公開情報を取得。未解決 Issue とそのうちの `bug` ラベル付きの件数を集計 | 差分があるときだけ kirima-meta の main に日英 README をコミット・push。基準版は変更しない |
| PR ごと | manifest.toml / manifest.lock.json の変更 | GitHub Actions（Linux と macOS のホストランナー） | Locked 構成の一括ビルドと境界スモーク | 全通過でマージ可 |
| 週次 | cron | GitHub Actions | Bleeding-edge での結合ビルドとスモーク、ハンドブック実行 | 失敗時に Issue を自動作成 |
| 週次 | cron | GitHub Actions | MikePopoloski/slang の新タグと差の確認、`git cherry` による取り込み判定 | 更新を検知したらフォーク棚卸し Issue に追記 |
| 隔週 | 週次 cron と週番号の判定 | GitHub Actions で Issue 起票、手元で `dispatch.py review` | 定期コードレビュー | クロスレビュー結果の統合、修正タスク案 |
| 月次 | 毎月の cron | GitHub Actions で Issue 起票、手元で `dispatch.py review` | 定期ドキュメントレビュー | 構成図と README の棚卸し、`reviews/logs/` へ記録 |
| 月次 | 手動 | 手元（計測ノードを専有） | 適合率・性能トレンドの集計 | `tracking/metrics/` 更新、退行アラート |
| マイルストーンごと | 手動 | 手元と GitHub Actions | マージ後検証、lock、スイートタグ付与 | 整合スナップショットの確定 |

- GitHub Actions の cron 式は「2 週間ごと」を直接表せない。`schedule-review.yml` は毎週起動し、スクリプトで ISO 週番号の偶数・奇数を判定して隔週の起票を行う。手動実行用に `workflow_dispatch` も用意する。
- 公開リポジトリでは、60 日間リポジトリに活動がないと定期実行のワークフローが自動で無効になる。lock の更新や `reviews/logs/` のコミットで活動を保ち、無効化されていないかを月次で確認する。
- GitHub Actions からは手元のノードに接続しない。公開リポジトリに self-hosted runner を付けると、fork からの PR で任意のコードを実行される危険があるためである。分散実行は手元から起動する。

## 12. 段階的導入ロードマップ

![Phase 1、2a、2b、2c、3 の作業と完了条件。Phase 1 は進行中](docs/diagrams/roadmap.svg)

| 機能 | 実装・導入状況 |
|---|---|
| 23 リポジトリの台帳、ローカル同期・ビルド、baseline | 利用可能。スイート `2027.01.0` に 21 件を記録した（kirimasim-riscv-soc と kirimasim-lec は次の baseline で記録する）。SSH ノードには `doctor` の点検用プローブを送信できる |
| Claude Code の `review` / `docs-check` | local Transport で利用可能 |
| Codex CLI の `review` / `docs-check` | Phase 2c の先行実装。local Transport とテスト用 CLI で通し動作を確認 |
| 版の食い違いの検査、単体テストの CI、Linux の標準環境 | Phase 2a の先行実装。`meta.py pins`、[unit.yml](.github/workflows/unit.yml)、[Dockerfile](env/Dockerfile) |
| 中核の結合スモークのうち `regress_min` | [単独で実行可能](docs/usage.md#最小の回帰テスト) |
| 残りの中核の結合スモーク、検証済み lock、Locked の CI | Phase 2a の導入項目 |
| フォーマル、カバレッジ、UVM、検証環境のスモーク、週次 CI | Phase 2b の導入項目 |
| SSH タスク実行、`implement`、OpenCode | Phase 2c の導入項目 |
| antigravity、patch-relay、品質・性能集計、FMI の結合検証 | Phase 3 の導入項目 |

作業の順序、始める前に要るもの、マージ後の手順は [ロードマップ](docs/roadmap.md) に書く。

### Phase 1：台帳・診断・ローカルでの読み取り専用レビュー

- A2 の[共通 AI 開発方針 1.1 とコミット検査](docs/ai-policy.md)を kirima-meta と管理対象 23 件に導入済み。
- kirima-meta リポジトリの初期化と、README.md / SPEC.md / AGENTS.md / CLAUDE.md / manifest.toml / nodes.toml / agents/config.toml / tracking/slang-patches.toml の整備
- `meta.py` の doctor / sync / status / build と、`lock --baseline`（初回の基準記録）
- `collect-diff.py` と根拠データの採取
- local Transport の `dispatch.py` と `worker_exec.py` で Claude Code の `review` / `docs-check` を実行
- GitHub の ruleset 設定（7.3）
- 管理対象の拡張と、全リポジトリを記録した baseline
- 完了条件：mac-main で全リポジトリの読み取り専用レビューを 1 回通し、`reviews/logs/` に記録できること

### Phase 2a：中核の結合検証

- `env/Dockerfile` と、中核の `tests/smoke/`（ams_kirimasim / ams_iverilog / regress_min / handbook_all）
- `meta.py pins` / `verify` / `cleanup` と、`lock --verified-run`。lock に、通過したスモークの名前を記録する項目を加える
- C API バージョンの検査
- kirima-meta の単体テストと Locked 構成の CI
- 完了条件：中核のスモークを通した検証済みの lock を 1 つ作れること

### Phase 2b：追加した領域への拡大

- `formal_min` / `unr_min` / `uvm_min` / `template_smoke` / `vscode_check` と、必要なツールの環境
- 週次 CI（Bleeding-edge、slang 上流監視）
- 完了条件：23 リポジトリを含む検証済みの lock を作れること

### Phase 2c：実装協調

- ssh Transport、codex アダプタの `implement` 対応、opencode アダプタ。codex の読み取り専用対応は先行実装済み
- 単一リポジトリでの implement を安定させてから、複数リポジトリの DAG 実行、git-branch 同期、自動修復ループを有効化
- `AGENTS.md` の手順と制約の点検、定期レビュー Issue の起票
- 完了条件：kirimaspice → kirimasim-ams の 2 段 DAG で、実装、結合スモーク、PR、マージ後検証、lock までを 1 周できること

### Phase 3：antigravity・品質トレンド・FMI

- antigravity アダプタ（5.4 の実機確認項目を済ませてから）と、`docs_review_backend` の切り替え
- patch-relay モード
- 適合率・性能の集計と退行アラート（4.5 の計測手順）
- kirimasim-fmi の M5 に向けた `fmi_min` の有効化と、横断 ADR の運用定着
- 完了条件：月次の集計で退行判定が誤報なく動き、antigravity によるドキュメントレビューを 1 回通せること

## 13. 外部 CLI 仕様の確認状況（2026-12-09 時点）

本仕様の前提となる外部 CLI の挙動を、公式ドキュメントで確認した結果を示す。「実機で確認」の項目は Phase 導入時に検証し、結果をこの表に反映する。

| 項目 | 状態 | 出典 |
|---|---|---|
| agy の `-p` / `--output-format json` / `--print-timeout`（既定 0 で無制限） | 確認済み | [Antigravity CLI: Headless mode](https://antigravity.google/docs/cli/headless/)、[CLI commands](https://antigravity.google/docs/cli/reference/) |
| agy の JSON の `status` の値（`SUCCESS` / `ERROR` / `CANCELED` / `INTERRUPTED` / `INVALID` / `WAITING` / `RUNNING`）と `usage` | 確認済み | Headless mode |
| agy の `denied_actions` / `finished_reason` | 公式に記載なし（v1.1 の記述を削除） | Headless mode |
| agy の soft-deny（終了コード 0、stderr に通知） | 確認済み | Headless mode |
| agy の soft-deny 通知の stderr 書式 | 記載なし（実機で確認） | — |
| agy の `--print-timeout` 到達時の終了コード | 記載なし（実機で確認） | Headless mode |
| agy の `--mode auto` の条件（サンドボックス必須、business / enterprise 不可）と、`--sandbox` が使えない環境で無視される挙動 | 確認済み | CLI commands |
| agy の作業ディレクトリ指定フラグ | なし（`--add-dir` のみ） | CLI commands |
| `AGY_CLI_DISABLE_AUTO_UPDATE` | 確認済み | [Antigravity CLI: Troubleshooting](https://antigravity.google/docs/cli/troubleshooting) |
| Antigravity の `AGENTS.md` 読み込みと上位フォルダのルール読み込み | 確認済み | [Antigravity: Rules](https://antigravity.google/docs/rules/) |
| Ubuntu 24.04 の AppArmor 設定で `auto` が使えない | 未確認（doctor の実測で判定） | — |
| codex の `--sandbox read-only` / `workspace-write` / `danger-full-access` | 確認済み | [Codex: Agent approvals & security](https://developers.openai.com/codex/agent-approvals-security) |
| codex の `workspace-write` で `.git` が読み取り専用、ネットワークが既定で無効 | 確認済み | Agent approvals & security |
| codex の `exec --json`（JSONL、`turn.completed` の `usage`、`turn.failed`） | 確認済み | [Codex: Non-interactive mode](https://developers.openai.com/codex/noninteractive) |
| codex の自動更新の止め方 | 未確認（バージョン固定で運用） | — |
| opencode の `run` の `--dir` / `--agent` / `--format json` / `--attach` / `--auto` | 確認済み | [OpenCode: CLI](https://opencode.ai/docs/en/cli) |
| `OPENCODE_DISABLE_AUTOUPDATE` / `OPENCODE_PERMISSION` | 確認済み | OpenCode: CLI |
| opencode の JSON イベントの書式と、無人実行での `ask` の扱い | 未確認（実機で確認） | — |
| Claude Code の `--permission-mode`（`plan` / `dontAsk` / `bypassPermissions` など）、`--tools`、`--allowedTools`、`--disallowedTools`、`--max-budget-usd` | 確認済み | [Claude Code: CLI reference](https://code.claude.com/docs/en/cli-reference)、[Permission modes](https://code.claude.com/docs/en/permission-modes) |
| Claude Code の `-p` の JSON 出力（`total_cost_usd`、`permission_denials`）、`.claude/settings.json` のフックを信頼前でも実行する挙動 | 確認済み | [Claude Code: Run programmatically](https://code.claude.com/docs/en/headless) |
| Claude Code の `--restricted`（managed settings と `--settings` だけを読む。v2.1.248 以降）、`--strict-mcp-config`、`--no-session-persistence`（print モードのみ）、`--add-dir`（追加したディレクトリの `CLAUDE.md` は既定で読まない） | 確認済み（2026-12-13） | [Claude Code: CLI reference](https://code.claude.com/docs/en/cli-reference)、[Environment variables](https://code.claude.com/docs/en/env-vars) |
| Claude Code の `--output-format stream-json --verbose`（JSONL。`system/init` にツール、MCP サーバー、プラグイン） | 確認済み（2026-12-13） | [Claude Code: Run programmatically](https://code.claude.com/docs/en/headless) |
| `ENABLE_CLAUDEAI_MCP_SERVERS=false` による claude.ai コネクタの無効化 | 確認済み（2026-12-13） | [Environment variables](https://code.claude.com/docs/en/env-vars)、[Claude Code: MCP](https://code.claude.com/docs/en/mcp) |
| `--output-format json` に `verbose` 設定が加わると、出力がメッセージの配列になる挙動 | 記載なし（2026-12-13 に v2.1.346 の実機で確認） | — |
| `--strict-mcp-config` で claude.ai のコネクタも外れるか | 記載なし（`ENABLE_CLAUDEAI_MCP_SERVERS=false` を併用し、`system/init` で確認） | — |
| Claude Code の `CLAUDE.md` / `AGENTS.md` の読み込み規則（上位ディレクトリを含む、v2.1.277 以降の `AGENTS.md` 直接読み込み） | 確認済み | [Claude Code: Memory](https://code.claude.com/docs/en/memory) |
| `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` による自動更新の停止 | 確認済み | [Claude Code: Environment variables](https://code.claude.com/docs/en/env-vars) |

## 14. 未決事項

- kirimaspice C API のバージョンの付け方（メジャーのみか、メジャーとマイナーか）と、版を表すマクロや関数を置くか。2026-12-24 の `transient.h` にはどちらもない
- slang の版を、kirimasim と kirimasim-formal-native でそろえるか（2.3）
- 23 リポジトリの必須プラットフォーム。リポジトリごとに変えるか
- `uvm_min` で使う Accellera UVM を、CI で取得するか、手元に置いたものを使うか
- 性能計測の専用ノードを用意するか、linux-build01 を専有モードで使うか
- opencode で使うモデル（ローカル LLM か、別プロバイダか）
- contract.md の承認記録を、手元の `approval.json` に加えて GitHub 上（Issue のコメントなど）にも残すか
