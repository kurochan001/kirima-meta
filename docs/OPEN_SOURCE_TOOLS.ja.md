# kirima-meta が認めているオープンソースツールと用途

[English](OPEN_SOURCE_TOOLS.md) · [README](../README.ja.md) · [AI 開発方針](../AI_POLICY.ja.md)

この一覧は管理スクリプトと結合検査を対象とします。期待値の根拠にできる資料は管理対象ごとに異なります。各リポジトリでツールを使う前に、そのプロジェクトの一覧を確認してください。

表では最低要件（≥）、固定版、動作確認例を区別します。ツールは記載した用途に限って使います。

| ツール | 認められている用途 | 利用条件と制限 | 根拠 |
| --- | --- | --- | --- |
| Git、GitHub CLI | 追従先の版、ワークフローの結果、Issue 件数を確認します。 | 追従ブランチは管理台帳で確認します。方針検査の成功は人の承認や証拠の出所を保証しません。 | [manifest.toml](../manifest.toml) · [update_repository_status.py](../scripts/update_repository_status.py) |
| Python ≥ 3.12、unittest | 管理コマンド、方針検査、単体テストを実行します。 | 管理スクリプトでは標準ライブラリだけを使います。ローカル設定と実行ログは非公開にします。 | [AGENTS](../AGENTS.md) · [unit.yml](../.github/workflows/unit.yml) |
| kirimasim-regress、Icarus Verilog、openpyxl | ハンドブックの対象ケースを Icarus で実行し、判定と報告書を検査します。 | Linux 用環境では Icarus 13.0 をビルドします。計画の判定条件に従い、ブック用の依存先は回帰環境内で使います。 | [run.py](../tests/smoke/regress_min/run.py) · [Dockerfile](../env/Dockerfile) |
| CMake、Ninja、Clang | 指定した依存順で管理対象をビルドします。 | 各ビルド定義と、同期・ビルド・基準版変更の権限規定に従います。 | [manifest.toml](../manifest.toml) · [Dockerfile](../env/Dockerfile) · [AGENTS](../AGENTS.md) |

## 管理対象のリポジトリ

[管理台帳](../manifest.toml)の追従先にある各プロジェクトの一覧を参照してください。

- [kirima-db](https://github.com/kurochan001/kirima-db/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirima-lint](https://github.com/kurochan001/kirima-lint/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirima-uvm](https://github.com/kurochan001/kirima-uvm/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim](https://github.com/kurochan001/kirimasim/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-lec](https://github.com/kurochan001/kirimasim-lec/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-riscv-soc](https://github.com/kurochan001/kirimasim-riscv-soc/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [kirimaspice](https://github.com/kurochan001/kirimaspice/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook/blob/main/docs/OPEN_SOURCE_TOOLS.ja.md)
- [slang](https://github.com/kurochan001/slang/blob/kirimasim/93c005b9/docs/OPEN_SOURCE_TOOLS.ja.md)

## 一覧にない用途とソースコードの扱い

一覧にないツールや用途は、名前、版、目的、根拠にしたい情報を添えて事前に[保守者に確認](https://github.com/kurochan001/kirima-meta/issues/new/choose)してください。CI で使用した実績だけで、出力を期待値の根拠にはできません。

ツールの実行許可はソースの閲覧や移植の許可を含みません。実装担当には GPL・LGPL のソースを渡しません。[商用 EDA ツールの制限と承認手順](../AI_POLICY.ja.md)に従ってください。

一覧の更新時には[導入と検査の手順](ai-policy.md)も確認してください。
