# AI 開発方針の導入と検査

[English](ai-policy.en.md) · [共通方針](../AI_POLICY.ja.md) · [リポジトリ一覧](repositories.md) · [ロードマップ](roadmap.md)

## 導入の順序

kirima-meta から始め、次に kirimasim と kirimaspice の承認済みの方針と照合します。既存の詳しい規定を維持します。残るリポジトリでは、コミットの記録方法が未整備のものを優先します。下表は 2026-12-30 に確認した導入前の状態です。各リポジトリへの反映は別途確認します。

1. [共通方針](../AI_POLICY.ja.md)と、各プロジェクトや上流の寄稿条件を照合します。衝突は保守者と解決します。リンクの公開前に、参照先ブランチで共通文書が読めることを確認します。
2. プロジェクトのルートに `AI_POLICY.md` と `AI_POLICY.ja.md` を置きます。採用する共通版、対応する言語の共通方針、対訳へのリンク、固有規則を書きます。既存の方針は元の場所から移さずに参照します。共通版が更新されたときは、差分を確認してから採用版を変えます。
3. 各言語の README に AI 利用を明記し、手元の方針へリンクします。エージェントと寄稿者の手順からも参照します。フォークでは上流の寄稿規定を維持し、独自の変更に適用する決まりを分けて記載します。
4. エージェント向け設定と CI の差分は人が確認します。各プロジェクトの手順で取り込み、新規コミットの範囲と既存のテストを検査します。追従先に反映されたことを確認してから、採用したコミットと CI の結果を記録します。

## 検査

kirima-meta のルートで文書だけを検査できます。コミットを調べる場合は比較元と対象の完全な SHA も渡します。2 行目は直近 1 件を確認する例です。

```bash
python3 scripts/check_ai_policy.py --shared
python3 scripts/check_ai_policy.py --shared "$(git rev-parse HEAD^)" "$(git rev-parse HEAD)"
```

[ワークフロー](../.github/workflows/ai-policy.yml)は読み取り専用です。`main` への push では更新前から更新後までの新規コミット、PR では比較元に含まれない対象ブランチのコミットを調べます。更新前の SHA がすべて 0 の場合は先頭 1 件を検査します。文書はチェックアウトした状態で検査します。各プロジェクトには[検査スクリプト](../scripts/check_ai_policy.py)を `.github/scripts/check_ai_policy.py` に置き、`--shared` を外し、push の対象を管理台帳の追従先に合わせます。共通版の改訂時にスクリプトの差分も確認します。

文書では版の表示、日英の相互参照、README とエージェント向け手順からの参照、子の方針から共通版へのリンクを確認します。コミットでは Git が認識した末尾の `Assisted-by` の書式と重複、人の役割に記載された既知の AI 名義を調べます。終了値は成功が 0、指摘ありが 10、検査を完了できなかった場合が 50 です。人だけによる変更ではトレーラーを省略できます。未申告の AI 利用やレビューの事実は判定できません。紛らわしい名前、個別の例外、日英の意味の一致は人が確認します。

## 管理対象 21 件の導入前の状態

独立した方針があるのは 2 件、ほかの文書に `Assisted-by` の規定があるのは 11 件、追跡対象の Markdown に同規定がないのは 8 件です。最後の 8 件には、上流への PR に AI 利用を明記する規定のある slang フォークも含みます。表には確認した版、既存の記載例と、固有の確認事項を示します。

| 対象 | 確認した版 | 既存の記載例・対応 | 固有の確認事項 |
|---|---|---|---|
| `slang` | [9ab65473](https://github.com/kurochan001/slang/tree/9ab65473c609d8795d266ed3d085b7756dca42c5) | 記録方法を追記 | kirima フォーク独自の変更に適用します。上流の著者表示を維持し、上流へのレビュー依頼前に生成物をすべて読み、[上流の方針](https://github.com/kurochan001/slang/blob/9ab65473c609d8795d266ed3d085b7756dca42c5/CONTRIBUTING.md#ai-policy)に沿って PR 本文で AI の利用を開示します。 |
| `kirimasim` | [0c10ab72](https://github.com/kurochan001/kirimasim/tree/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7) | [docs/spec/AI_POLICY.ja.md](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.ja.md) | PerfCount、大域状態、テストの期待値、商用シミュレータ、P15 限定の調査例外については[承認済みの個別方針](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.ja.md)を維持します。 |
| `kirima-lint` | [3c0a5d44](https://github.com/kurochan001/kirima-lint/tree/3c0a5d44c71e22a8503d3f7172b44c4d57b513ef) | 記録方法を追記 | 診断の提案と実装済みの検査を区別します。規則の変更時は検出例と、似ていても検出しない対照例を確認します。 |
| `kirimaspice` | [f8c608d7](https://github.com/kurochan001/kirimaspice/tree/f8c608d74a9828580958896321e1cd4126d04933) | [docs/spec/AI_POLICY.ja.md](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/docs/spec/AI_POLICY.ja.md) | 数値の根拠、許容誤差、既知の失敗、外部ソルバーの扱いは[承認済みの個別方針](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/docs/spec/AI_POLICY.ja.md)に従います。参照した版と条件を記録します。 |
| `kirimasim-ams` | [533031e3](https://github.com/kurochan001/kirimasim-ams/tree/533031e3006de679ade18dd5bfd6e4dc80c1927e) | [AGENTS.ja.md](https://github.com/kurochan001/kirimasim-ams/blob/533031e3006de679ade18dd5bfd6e4dc80c1927e/AGENTS.ja.md) | VPI と SPICE の境界を変更するときは、シミュレータ、時間刻み、単位、参照波形を記録します。許容誤差の変更は別に確認します。 |
| `kirimasim-fmi` | [d5ee92c9](https://github.com/kurochan001/kirimasim-fmi/tree/d5ee92c97ff485f94c7f5a209ece2ae0ce122bc5) | [AGENTS.ja.md](https://github.com/kurochan001/kirimasim-fmi/blob/d5ee92c97ff485f94c7f5a209ece2ae0ce122bc5/AGENTS.ja.md) | モックと実際の FMU のどちらを使った証拠かを示します。巻き戻しや早期復帰では FMI の版とステップの意味を記録します。 |
| `kirimasim-regress` | [33024fa0](https://github.com/kurochan001/kirimasim-regress/tree/33024fa04ebf0701766971a996782804075c6a15) | [AGENTS.ja.md](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/AGENTS.ja.md) | 元の判定、シード、失敗した試行を追えるようにします。AI の診断で試験結果を上書きしたり、再試行やスキップ条件を暗黙に変えたりしません。 |
| `kirima-db` | [6cdd2f1a](https://github.com/kurochan001/kirima-db/tree/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e) | [AGENTS.ja.md](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/AGENTS.ja.md) | 失敗の診断では[診断手順](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/AI_TRIAGE.ja.md)に従います。実行と試行の参照を維持し、根拠を追えない診断は未確認とします。 |
| `kirimasim-unr` | [c74abff2](https://github.com/kurochan001/kirimasim-unr/tree/c74abff2ccdb1bfe89bc034821b4e218f24d9ebf) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-unr/blob/c74abff2ccdb1bfe89bc034821b4e218f24d9ebf/HANDOFF.md) | 到達可能、到達不能、未決着を区別します。カバレッジの除外を変える前に、到達例の再生、証明の仮定と限界を記録します。 |
| `kirimasim-tests` | [93428371](https://github.com/kurochan001/kirimasim-tests/tree/93428371285ae34859c8c987d7baf39d2446f68a) | 記録方法を追記 | 規格の該当節を記録し、人が個別に照合したテスト、AI の提案、まとまり単位の承認を区別します。規格の例を写さず独自の例を作ります。 |
| `kirimasim-uvm-tests` | [d0658e66](https://github.com/kurochan001/kirimasim-uvm-tests/tree/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8) | 記録方法を追記 | 適合試験には UVM の版、シミュレータの版、比較モードを記録します。集計の分母を維持し、スキップは理由を別に示します。 |
| `lsi-verification-handbook` | [affc0b2e](https://github.com/kurochan001/lsi-verification-handbook/tree/affc0b2ef950b20a3215d2fd6978d7621a86fd2d) | 記録方法を追記 | 解説と出典を照合します。例題は実行済みと未確認を区別し、公開例に非公開の設計情報を含めません。 |
| `kirimasim-bench` | [4dcde25a](https://github.com/kurochan001/kirimasim-bench/tree/4dcde25aafff7504cd5ac730e9e37c9e8a1b79c8) | [AGENTS.ja.md](https://github.com/kurochan001/kirimasim-bench/blob/4dcde25aafff7504cd5ac730e9e37c9e8a1b79c8/AGENTS.ja.md) | ツールの版、負荷、測定条件を記録します。実測と推定を区別し、性能しきい値は別にレビューします。 |
| `kirimasim-formal` | [38d1670b](https://github.com/kurochan001/kirimasim-formal/tree/38d1670b5aa557b4c9f68290efcdef2e4614a5ba) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-formal/blob/38d1670b5aa557b4c9f68290efcdef2e4614a5ba/HANDOFF.md) | 共通方針は kirima フォーク独自の変更に適用します。[上流の寄稿手順](https://github.com/kurochan001/kirimasim-formal/blob/38d1670b5aa557b4c9f68290efcdef2e4614a5ba/CONTRIBUTING.md)と著者表示を維持します。判定には証明の深さと仮定を添えます。 |
| `kirimasim-formal-native` | [c78342eb](https://github.com/kurochan001/kirimasim-formal-native/tree/c78342eb58f26f069082fed8aded9207793f8925) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-formal-native/blob/c78342eb58f26f069082fed8aded9207793f8925/HANDOFF.md) | ソルバーの版、仮定、深さ、証明手法を記録します。有界の結果だけで無制限の証明が成立したとは判断しません。 |
| `kirimasim-formal-tests` | [84ffc246](https://github.com/kurochan001/kirimasim-formal-tests/tree/84ffc2466cc2ae06434e28bc90967726dbc05488) | [HANDOFF.md](https://github.com/kurochan001/kirimasim-formal-tests/blob/84ffc2466cc2ae06434e28bc90967726dbc05488/HANDOFF.md) | 共通の期待値は両検査器から独立して決めます。該当する反例を再生し、検査器の版と検査の深さを記録します。 |
| `kirima-uvm` | [4ca20fd9](https://github.com/kurochan001/kirima-uvm/tree/4ca20fd91d565395c747197e09e8ef04e6a2c479) | 記録方法を追記 | Accellera の原著者表示を維持し、参照したリリースを示します。互換モードと修正モードの動作の変化を分けて説明します。 |
| `kirimasim-uvm-template` | [acbef59d](https://github.com/kurochan001/kirimasim-uvm-template/tree/acbef59ddd4769abb7bdedf8687a0715ff66a409) | [AGENTS.ja.md](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/AGENTS.ja.md) | テンプレートと生成物を区別します。評価セッションには非公開の変異と正解を渡しません。シードと独立した検査の結果を記録します。 |
| `kirimasim-vscode` | [b90b03bb](https://github.com/kurochan001/kirimasim-vscode/tree/b90b03bb928c083525f82abb595570416c47c4bf) | 記録方法を追記 | コマンドの呼び出しとワークスペース外に送るデータを確認します。試験と画面例には模擬設計を使い、重要な操作の確認を維持します。 |
| `kirimasim-uvm-builder` | [00df755e](https://github.com/kurochan001/kirimasim-uvm-builder/tree/00df755e2bbf2437ab4219f5974b42d1837896ac) | 記録方法を追記 | 生成する ZIP の内容とテンプレートの版を確認します。利用者の設計を公開せず、サンプル入力でオフライン動作を確かめます。 |
| `kirimasim-uvm-ddr` | [d4a2cf4e](https://github.com/kurochan001/kirimasim-uvm-ddr/tree/d4a2cf4e541dc48ffe226ba925ffadbd3d3b1810) | [AGENTS.ja.md](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/d4a2cf4e541dc48ffe226ba925ffadbd3d3b1810/AGENTS.ja.md) | DUT の不具合とテストベンチの不具合を区別します。シード、タイミングの仮定、最初に失敗した検査を記録し、スコアボードの独立性を維持します。 |
