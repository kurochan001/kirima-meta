# 実装ワーカー用の指示（Phase 2 以降）

Phase 1 では worker_exec が `mode = "implement"` を受け付けないため、このテンプレートはまだ使われません。
Phase 2 で implement を有効化するとき、SPEC.md 5.3 の edit-worktree 設定（allowedTools / disallowedTools）と
合わせてこのファイル完成させてください。

## ひな型（Phase 2 で確定）

- タスクの目的と contract.md（${contract_doc}）の範囲に限って編集する。
- allowed_paths の外を変更しない。forbidden_paths（エージェント設定ファイルなど）には触れない。
- コミットと push はしない（worker_exec が行う）。
- 完了時に、変更したファイルと理由、実行したテスト、残課題を報告する。
