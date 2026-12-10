@AGENTS.md

# Claude Code 固有の補足

- 設計や影響分析は plan モードで始めます。
- `.claude/settings.json` で、`meta.py lock`・`dispatch.py approve`・PR マージ・force push・`manifest.lock.json` の編集を禁止し、`git push` は毎回確認する設定にしています。この設定ファイルは書き換えません。
- この禁止ルールは、よくある書き方のコマンドにしか一致しません（例：`git -C . push` には一致しない）。確実な防御は、lock と approve の端末確認と、GitHub の ruleset です（SPEC.md 7.1）。ルールの抜け道を探さないでください。
- サブエージェントを使う場合も、AGENTS.md の禁止事項は同じです。
