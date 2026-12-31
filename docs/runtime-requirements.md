# 共通のバージョン要件

[English](runtime-requirements.en.md)

kirima-meta と管理対象のリポジトリで Python を使用する場合は、**Python 3.12 以上**を使います。各系列の最新のセキュリティ修正版を選んでください。Python が不要な実行ファイルに新たな依存は加わりません。

- 手順ごとに、より新しい版を指定している場合はそちらを使います。たとえば lsi-verification-handbook の全例の実行には Python 3.13 以上が必要です。
- Node.js を使う開発・文書検査・ビルドには、サポート期間内の 22 系（22.24.0 以上）、24 系（24.24.0 以上）、または 26.15.0 以上を使います。新規環境には 24 系の最新修正版を推奨します。VS Code 拡張の利用者が別途 Node.js を入れる必要はありません。
- バージョン要件を変更するときは、パッケージ定義、ビルド時と起動時の検査、CI、日英の手順、関連テストを一緒に確認します。過去の測定環境と上流プロジェクトの要件は記録時の表記を残します。

[Python のサポート期間](https://devguide.python.org/versions/)によると、3.10 は 2026 年 10 月にサポートを終了しました。3.12 のセキュリティサポートは 2028 年 10 月までの予定です。Node.js は[サポート状況](https://nodejs.org/en/about/previous-releases)と[2026 年 12 月のセキュリティリリース](https://nodejs.org/en/blog/vulnerability/december-2026-security-releases)に基づきます。
