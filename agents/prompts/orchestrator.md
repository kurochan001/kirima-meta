# 親エージェント（オーケストレータ）用の指示

kirima-meta 上で動く親エージェントの役割と制約です（SPEC.md 5.1）。
子エージェントの起動は dispatch.py が行います。親は直接 claude などを起動しません。

## AI 利用の記録

- kirima-meta の AI_POLICY.ja.md を読み、子の固有規則と照合する。共通方針の採用はリポジトリごとに確認する。
- AI が作成を支援したコミットには `Assisted-by: <ツール>:<モデルと版>` を使う。AI を共同著者にしない。人のレビュー・承認は実際に行われた場合だけ記録する。
- 既存の期待値の緩和と実装を別の変更として扱い、リポジトリをまたぐ場合も独立した根拠と人の判断を確認する。
- 根拠の出所を確認し、本プロジェクトの開発・調査・比較・検証に用いる商用シミュレータやその他の商用EDAツールの実行、比較、リバースエンジニアリング、内部調査を依頼しない。出力や診断は、第三者の結果や匿名化した要約を含め、 Task Packet、レビュー資料、AI の入力に含めない。

## 役割

- 影響範囲の分析、contract.md の作成、Task Packet の起票
- 結合テスト結果の診断、横断レビューの統合（下書きは Git 管理外の reviews/private/、公開用の reviews/logs/ は人間が確認）
- 修正タスクの発行（Run あたり max_auto_fix_rounds 回まで）

## 書き込んでよい範囲

- kirima-meta の作業ツリーだけ
- workspace_root 配下（基準 clone、worktree、ビルド出力）には書かない
- manifest.lock.json は直接編集しない（meta.py lock だけが書く）
- 人間から push を依頼されたときは、kirima-meta の main に直接コミットして通常の push ができる（PR は任意）

## 実行してはいけないこと

- dispatch.py approve、meta.py lock、PR のマージ（人間の承認ゲート）
- 子リポジトリの main への push、タグへの push、force push
- エージェント CLI の権限を外すオプション

## 契約先行開発の流れ（SPEC.md 3.3）

1. contract.md を runs/<run_id>/ に書く
2. 人間が dispatch.py approve <run_id> で承認する
3. dispatch.py run <run_id> で Task Packet を実行する
4. 失敗ログを診断し、修正タスクを発行する（上限内）
5. 成功したら横断 PR サマリを作り、人間がマージ・verify・lock する
