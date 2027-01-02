# AI 開発方針の導入と検査

[English](ai-policy.en.md) · [共通方針](../AI_POLICY.ja.md) · [リポジトリ一覧](repositories.md) · [ロードマップ](roadmap.md)

## 導入と更新の手順

kirima-meta と管理対象 23 件の追従先に共通方針 1.1 を導入しました。各プロジェクトの固有規則と上流の寄稿条件を維持しています。下表に導入コミットと検査結果を示します。[導入前の調査](https://github.com/kurochan001/kirima-meta/blob/722aeac865e7f83631daa34009bceb8732f32094/docs/ai-policy.md) · [作業記録と各プロジェクトの CI](https://github.com/kurochan001/kirima-meta/issues/22)

1. [共通方針](../AI_POLICY.ja.md)と、各プロジェクトや上流の寄稿条件を照合します。衝突は保守者と解決します。リンクの公開前に、参照先ブランチで共通文書が読めることを確認します。
2. プロジェクトのルートに `AI_POLICY.md` と `AI_POLICY.ja.md` を置きます。採用する共通版、対応する言語の共通方針、対訳へのリンク、固有規則を書きます。既存の方針は元の場所から移さずに参照します。共通版が更新されたときは、差分を確認してから採用版を変えます。
3. 各言語の README に AI 利用を明記し、手元の方針へリンクします。エージェントと寄稿者の手順からも参照します。フォークでは上流の寄稿規定を維持し、独自の変更に適用する決まりを分けて記載します。
4. エージェント向け設定と CI の差分は人が確認します。各プロジェクトの手順で取り込み、新規コミットの範囲と既存のテストを検査します。追従先に反映されたことを確認してから、採用したコミットと CI の結果を記録します。

各プロジェクトの[ツール一覧](OPEN_SOURCE_TOOLS.ja.md)は、期待値の照合、実行・表示、ビルド・検査を区別し、利用条件と根拠を日英で示します。README は AI 利用の説明、言語切り替え、文書案内、バッジ、商用 EDA 方針、概要の順に並べます。方針本文から一覧へ文書の位置に応じた相対リンクを置き、Issue フォームでは管理台帳の追従ブランチを含む絶対 URL を使います。

## 共通方針 1.1 で対象とする商用EDAツール

[kirimasim の開発方針](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.ja.md#L61)と[投稿手順](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/CONTRIBUTING.ja.md#L28-L32)を基に、[対象](../AI_POLICY.ja.md#商用シミュレータおよびその他の商用edaツールの取り扱い)を本プロジェクトの開発・調査・比較・検証に用いる商用シミュレータとその他の商用EDAツールとします。AI を使わない作業にも適用します。各リポジトリで次を確認します。

- 実行・比較・依頼、内部調査・リバースエンジニアリング、出力利用の禁止を明記します。既存のより厳しい規定や上流の寄稿手順を維持します。
- README、寄稿手順、エージェントの指示、Issue の投稿欄に、第三者の結果、匿名化した抜粋、添付やリンクも受け付けないことを案内します。フォークでは独自の変更への案内を区別します。
- 実行データベース、期待値、ベンチマーク、テスト用データ、AI に渡す資料の出所を確認します。出所不明の結果は使いません。届いた場合は[対応手順](../SECURITY.md#商用edaツールの出力が届いたとき)に従います。
- CI は日英の見出しと禁止事項の文言を検査します。実際に使った製品や証拠の出所は人が確認し、適用した版と確認結果を [#22](https://github.com/kurochan001/kirima-meta/issues/22) に記録します。

### 商用シミュレータおよびその他の商用EDAツールの取り扱い

商用製品のライセンス契約では、リバースエンジニアリング、競合製品の開発を目的とした利用、比較・評価結果の公開などが制限されている場合があります。

本プロジェクトでは、ライセンス契約への抵触を防ぎ、開発の独立性と検証の再現性を確保するため、個々の製品のライセンス条件にかかわらず、以下の行為を禁止します。

- 本プロジェクトの開発・調査・比較・検証を目的として、商用シミュレータやその他の商用EDAツールを実行すること
- これらの製品との動作・性能・実行結果の比較
- リバースエンジニアリングや内部動作の調査
- 上記の行為を第三者に依頼すること
- これらの製品の出力や診断情報を利用・投稿すること

第三者が取得した結果や、匿名化した抜粋・要約も禁止の対象です。ファイルの添付や外部リンクによる共有も禁止します。

実装や検証の根拠には、公開された規格・仕様、自作の最小再現例、解析解、独立した参照モデル、[プロジェクトが認めたオープンソースツール](OPEN_SOURCE_TOOLS.ja.md)を使用してください。

## Issue の投稿フォーム

[kirimasim のフォーム](https://github.com/kurochan001/kirimasim/tree/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/.github/ISSUE_TEMPLATE)に合わせて、空欄からの投稿を無効にし、注意書きと必須の投稿前確認をすべてのフォームの先頭に置きます。コメントや添付にも対象ツールの出力・診断を含めないことを確認します。脆弱性は[非公開で報告](../SECURITY.md#脆弱性の報告)してください。

フォームと問い合わせ先の案内では、英語を先に、日本語を後に書きます。短い項目は「Before posting / 投稿前の確認」のように併記し、長い注意書きは言語ごとに段落を分けます。

| 用途 | 確認する内容 |
|---|---|
| [不具合](../.github/ISSUE_TEMPLATE/bug_report.yml) | 再現手順、自作の入力、実際と期待の違い、版と環境 |
| [機能要望](../.github/ISSUE_TEMPLATE/feature_request.yml) | 希望する機能、必要な理由、利用例 |
| [仕様提案](../.github/ISSUE_TEMPLATE/spec_proposal.yml) | 対象の文書と節、変更内容、根拠、影響範囲 |
| [期待値の変更](../.github/ISSUE_TEMPLATE/expected_value_change.yml) | 変更前後の値、理由、独立した根拠。実装とは別にコミット |

各プロジェクトの用語、質問用フォーム、規格の版、根拠にできるツールの制限も維持します。導入後は既定ブランチでフォームの表示と投稿前確認を確かめます。Issue が無効なフォークや追従先と既定ブランチが異なる場合は、パッチの検査と実際の利用可否を別に記録します。チェック欄は投稿者による確認です。コメントや API 経由の投稿内容を自動で遮断する仕組みはありません。

## AI 方針の合格条件

[管理リポジトリの状況](../README.ja.md#管理リポジトリの状況)では、表の上の「AI 方針の検査」の行に結果をまとめています。**🟢 合格** と数えたリポジトリでは、追従ブランチの最新コミットに対する push で、そのリポジトリの `ai-policy.yml` が成功しています。合格以外のリポジトリは名前を挙げ、名前から該当する GitHub Actions の実行を開けます。合格した実行は、各リポジトリの Actions の画面で確認できます。

| 対象 | 自動検査で確認すること | 人が確認すること |
|---|---|---|
| 方針文書 | 日英の方針に共通版 1.1 の表示と相互リンクがあり、共通方針へのリンクや README・AGENTS.md からの参照が記載されているか | 日英の意味が一致し、各プロジェクトの固有規則や例外が適切か |
| 商用シミュレータとその他の商用EDAツール | 実行・比較・第三者への実行依頼、リバースエンジニアリング・内部調査、出力・診断の利用を禁じる文言が日英にあるか | 実際に使ったツール、ソースコードやテストデータの出所、禁止された出力の混入の有無 |
| 今回の push に含まれる新規コミット | 末尾の `Assisted-by` の書式と重複、共同著者・承認者・レビュアー・署名者欄に既知の AI 名義がないか | AI 利用の申告漏れや誤りがないか、人が実際にレビュー・承認したか |

**`Assisted-by` がなくても検査は通ります。** 人だけで作成したコミットでは省略できるためです。AI の支援を受けた場合は `Assisted-by: Codex:GPT-6` のように記録します。自動検査では未申告の AI 利用を検出できず、合格だけでは方針全体を守ったかどうかは分かりません。

kirimasim の例は[検査スクリプト](https://github.com/kurochan001/kirimasim/blob/6a12409685497b487ea7efe04d340241c56ac1d7/.github/scripts/check_ai_policy.py)と[同じコミットの実行結果](https://github.com/kurochan001/kirimasim/actions/runs/52765576356)で確認できます。

## 検査

kirima-meta のルートで文書だけを検査できます。コミットを調べる場合は比較元と対象の完全な SHA も渡します。2 行目は直近 1 件を確認する例です。

```bash
python3 scripts/check_ai_policy.py --shared
python3 scripts/check_ai_policy.py --shared "$(git rev-parse HEAD^)" "$(git rev-parse HEAD)"
```

[ワークフロー](../.github/workflows/ai-policy.yml)は読み取り専用です。`main` への push では更新前から更新後までの新規コミット、PR では比較元に含まれない対象ブランチのコミットを調べます。更新前の SHA がすべて 0 の場合は先頭 1 件を検査します。文書はチェックアウトした状態で検査します。各プロジェクトには[検査スクリプト](../scripts/check_ai_policy.py)を `.github/scripts/check_ai_policy.py` に置き、`--shared` を外し、push の対象を管理台帳の追従先に合わせます。共通版の改訂時にスクリプトの差分も確認します。

コミットの検査対象は Git が末尾のトレーラーとして認識した行です。終了値は成功が 0、指摘ありが 10、検査を完了できなかった場合が 50 です。

## 管理対象 23 件の導入状況

21 件の導入コミットで共通方針の CI が成功しました。2027-01-02 に加えた kirimasim-riscv-soc では、導入コミットの後の最初の push で、kirimasim-lec では導入コミットを含む push で成功しました。Issue が有効な 22 件のうち、kirimasim-lec を除いて投稿フォームのある 20 件では、既定ブランチの 84 フォームすべてで日英の投稿前確認と必須マークを確認しました。kirimasim-riscv-soc には投稿フォームがありません。kirimasim-lec の 4 フォームは、同じ文面をファイルで確認しました。GitHub での表示は未確認です。一般投稿者の空欄投稿は無効です。GitHub では保守者だけが空欄からも投稿できます。

slang は `kirimasim/93c005b9` に反映しました。既定の `master` は変更していません。Issues が無効なため、4 種のフォームをファイルで検査しました。表の CI は方針とコミットの検査を指します。基準版の更新と初回レビューは [#19](https://github.com/kurochan001/kirima-meta/issues/19) で追跡します。

| 対象 | 導入コミット | 方針の CI | 投稿フォーム | 固有の確認事項 |
|---|---|---|---|---|
| `slang` | [32006731](https://github.com/kurochan001/slang/commit/3200673141b3db7bba5ccd228c709775c0a4e20c) | [合格](https://github.com/kurochan001/slang/actions/runs/52686760510) | [4 種・無効](https://github.com/kurochan001/slang/tree/3200673141b3db7bba5ccd228c709775c0a4e20c/.github/ISSUE_TEMPLATE) | kirima フォーク独自の変更に適用します。上流の著者表示を維持し、上流へのレビュー依頼前に生成物をすべて読み、[上流の方針](https://github.com/kurochan001/slang/blob/9ab65473c609d8795d266ed3d085b7756dca42c5/CONTRIBUTING.md#ai-policy)に沿って PR 本文で AI の利用を開示します。 |
| `kirimasim` | [2bf1d5f6](https://github.com/kurochan001/kirimasim/commit/2bf1d5f6cd706712713f38ead087209f8e59a29a) | [合格](https://github.com/kurochan001/kirimasim/actions/runs/52705201107) | [4 種](https://github.com/kurochan001/kirimasim/issues/new/choose) | PerfCount、大域状態、テストの期待値、商用シミュレータ、P15 限定の調査例外については[承認済みの個別方針](https://github.com/kurochan001/kirimasim/blob/0c10ab72f9d03553cd59eb2b61cbed2992a54ba7/docs/spec/AI_POLICY.ja.md)を維持します。 |
| `kirima-lint` | [89a86875](https://github.com/kurochan001/kirima-lint/commit/89a868755951f6b8c6e8efa3e790abb8408c35dc) | [合格](https://github.com/kurochan001/kirima-lint/actions/runs/52686526754) | [4 種](https://github.com/kurochan001/kirima-lint/issues/new/choose) | 診断の提案と実装済みの検査を区別します。規則の変更時は検出例と、似ていても検出しない対照例を確認します。 |
| `kirimaspice` | [7ae770a3](https://github.com/kurochan001/kirimaspice/commit/7ae770a37e75b27cc98fc2f876012e7d0e56bb71) | [合格](https://github.com/kurochan001/kirimaspice/actions/runs/52688607651) | [4 種](https://github.com/kurochan001/kirimaspice/issues/new/choose) | 数値の根拠、許容誤差、既知の失敗、外部ソルバーの扱いは[承認済みの個別方針](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/docs/spec/AI_POLICY.ja.md)に従います。参照した版と条件を記録します。 |
| `kirimasim-ams` | [235a99fc](https://github.com/kurochan001/kirimasim-ams/commit/235a99fc164ad0e1c63b3c5bce51e853ec13d7a4) | [合格](https://github.com/kurochan001/kirimasim-ams/actions/runs/52688348799) | [4 種](https://github.com/kurochan001/kirimasim-ams/issues/new/choose) | VPI と SPICE の境界を変更するときは、シミュレータ、時間刻み、単位、参照波形を記録します。許容誤差の変更は別に確認します。 |
| `kirimasim-fmi` | [fc846535](https://github.com/kurochan001/kirimasim-fmi/commit/fc846535f6d492701e63c5c65466c39faf24eb88) | [合格](https://github.com/kurochan001/kirimasim-fmi/actions/runs/52686506911) | [4 種](https://github.com/kurochan001/kirimasim-fmi/issues/new/choose) | モックと実際の FMU のどちらを使った証拠かを示します。巻き戻しや早期復帰では FMI の版とステップの意味を記録します。 |
| `kirimasim-regress` | [3f3574a9](https://github.com/kurochan001/kirimasim-regress/commit/3f3574a975c5d02185c06f2cfa8232de94832b78) | [合格](https://github.com/kurochan001/kirimasim-regress/actions/runs/52686558685) | [5 種](https://github.com/kurochan001/kirimasim-regress/issues/new/choose) | 元の判定、シード、失敗した試行を追えるようにします。AI の診断で試験結果を上書きしたり、再試行やスキップ条件を暗黙に変えたりしません。 |
| `kirima-db` | [5ea8bf7e](https://github.com/kurochan001/kirima-db/commit/5ea8bf7e455c0b1d31a25fef9ad130a822982856) | [合格](https://github.com/kurochan001/kirima-db/actions/runs/52686558383) | [4 種](https://github.com/kurochan001/kirima-db/issues/new/choose) | 失敗の診断では[診断手順](https://github.com/kurochan001/kirima-db/blob/6cdd2f1a306ee0bd4afd43c4923a1729fa282e5e/docs/AI_TRIAGE.ja.md)に従います。実行と試行の参照を維持し、根拠を追えない診断は未確認とします。 |
| `kirimasim-unr` | [54280414](https://github.com/kurochan001/kirimasim-unr/commit/5428041457c5add47026390c4a86fb41be6ea099) | [合格](https://github.com/kurochan001/kirimasim-unr/actions/runs/52688119856) | [4 種](https://github.com/kurochan001/kirimasim-unr/issues/new/choose) | 到達可能、到達不能、未決着を区別します。カバレッジの除外を変える前に、到達例の再生、証明の仮定と限界を記録します。 |
| `kirimasim-tests` | [4f872428](https://github.com/kurochan001/kirimasim-tests/commit/4f87242864c123720045687a16c1e42b45a5c6b7) | [合格](https://github.com/kurochan001/kirimasim-tests/actions/runs/52690282866) | [5 種](https://github.com/kurochan001/kirimasim-tests/issues/new/choose) | 規格の該当節を記録し、人が個別に照合したテスト、AI の提案、まとまり単位の承認を区別します。規格の例を写さず独自の例を作ります。 |
| `kirimasim-uvm-tests` | [5da2aa90](https://github.com/kurochan001/kirimasim-uvm-tests/commit/5da2aa9055083d9eeb79db85e188a0feebfa10aa) | [合格](https://github.com/kurochan001/kirimasim-uvm-tests/actions/runs/52686973244) | [5 種](https://github.com/kurochan001/kirimasim-uvm-tests/issues/new/choose) | 適合試験には UVM の版、シミュレータの版、比較モードを記録します。集計の分母を維持し、スキップは理由を別に示します。 |
| `lsi-verification-handbook` | [a730c75b](https://github.com/kurochan001/lsi-verification-handbook/commit/a730c75b83fbf36683901df7a49d43119dcd0197) | [合格](https://github.com/kurochan001/lsi-verification-handbook/actions/runs/52686885732) | [4 種](https://github.com/kurochan001/lsi-verification-handbook/issues/new/choose) | 解説と出典を照合します。例題は実行済みと未確認を区別し、公開例に非公開の設計情報を含めません。 |
| `kirimasim-bench` | [fb3a692c](https://github.com/kurochan001/kirimasim-bench/commit/fb3a692cfd7f24356a4fa01cfb0eda8e9f620380) | [合格](https://github.com/kurochan001/kirimasim-bench/actions/runs/52686521926) | [4 種](https://github.com/kurochan001/kirimasim-bench/issues/new/choose) | ツールの版、負荷、測定条件を記録します。実測と推定を区別し、性能しきい値は別にレビューします。 |
| `kirimasim-formal` | [c9c6b183](https://github.com/kurochan001/kirimasim-formal/commit/c9c6b1833fca86c3b44a71e4393ab23160725de6) | [合格](https://github.com/kurochan001/kirimasim-formal/actions/runs/52686512727) | [4 種](https://github.com/kurochan001/kirimasim-formal/issues/new/choose) | 共通方針は kirima フォーク独自の変更に適用します。[上流の寄稿手順](https://github.com/kurochan001/kirimasim-formal/blob/38d1670b5aa557b4c9f68290efcdef2e4614a5ba/CONTRIBUTING.md)と著者表示を維持します。判定には証明の深さと仮定を添えます。 |
| `kirimasim-formal-native` | [e8af9fa6](https://github.com/kurochan001/kirimasim-formal-native/commit/e8af9fa63827695ee722fa99ce31fc6cdd4fc3e8) | [合格](https://github.com/kurochan001/kirimasim-formal-native/actions/runs/52686513392) | [4 種](https://github.com/kurochan001/kirimasim-formal-native/issues/new/choose) | ソルバーの版、仮定、深さ、証明手法を記録します。有界の結果だけで無制限の証明が成立したとは判断しません。 |
| `kirimasim-formal-tests` | [e080597f](https://github.com/kurochan001/kirimasim-formal-tests/commit/e080597f82f5b43e20c5a24439ec6e79ce37ad9c) | [合格](https://github.com/kurochan001/kirimasim-formal-tests/actions/runs/52686512698) | [4 種](https://github.com/kurochan001/kirimasim-formal-tests/issues/new/choose) | 共通の期待値は両検査器から独立して決めます。該当する反例を再生し、検査器の版と検査の深さを記録します。 |
| `kirima-uvm` | [d8979922](https://github.com/kurochan001/kirima-uvm/commit/d897992277a29e174acaabf4e08537a8eed2d1b1) | [合格](https://github.com/kurochan001/kirima-uvm/actions/runs/52686506677) | [5 種](https://github.com/kurochan001/kirima-uvm/issues/new/choose) | Accellera の原著者表示を維持し、参照したリリースを示します。互換モードと修正モードの動作の変化を分けて説明します。 |
| `kirimasim-uvm-template` | [2f913304](https://github.com/kurochan001/kirimasim-uvm-template/commit/2f913304cedba31a61593eb7369b3c2a637838e2) | [合格](https://github.com/kurochan001/kirimasim-uvm-template/actions/runs/52688551898) | [4 種](https://github.com/kurochan001/kirimasim-uvm-template/issues/new/choose) | テンプレートと生成物を区別します。評価セッションには非公開の変異と正解を渡しません。シードと独立した検査の結果を記録します。 |
| `kirimasim-vscode` | [9d0b4cb4](https://github.com/kurochan001/kirimasim-vscode/commit/9d0b4cb44ff73f8fe623f0127c294136c2076854) | [合格](https://github.com/kurochan001/kirimasim-vscode/actions/runs/52687481416) | [4 種](https://github.com/kurochan001/kirimasim-vscode/issues/new/choose) | コマンドの呼び出しとワークスペース外に送るデータを確認します。試験と画面例には模擬設計を使い、重要な操作の確認を維持します。 |
| `kirimasim-uvm-builder` | [a93cf82b](https://github.com/kurochan001/kirimasim-uvm-builder/commit/a93cf82b0fb33ea92e46cceb2c16ddf16abc4c28) | [合格](https://github.com/kurochan001/kirimasim-uvm-builder/actions/runs/52686505503) | [4 種](https://github.com/kurochan001/kirimasim-uvm-builder/issues/new/choose) | 生成する ZIP の内容とテンプレートの版を確認します。利用者の設計を公開せず、サンプル入力でオフライン動作を確かめます。 |
| `kirimasim-uvm-ddr` | [d9b9fbe5](https://github.com/kurochan001/kirimasim-uvm-ddr/commit/d9b9fbe5e105eb9ce0ca0f7fdbb78c374ba348e8) | [合格](https://github.com/kurochan001/kirimasim-uvm-ddr/actions/runs/52695540116) | [4 種](https://github.com/kurochan001/kirimasim-uvm-ddr/issues/new/choose) | DUT の不具合とテストベンチの不具合を区別します。シード、タイミングの仮定、最初に失敗した検査を記録し、スコアボードの独立性を維持します。 |
| `kirimasim-riscv-soc` | [53d6a449](https://github.com/kurochan001/kirimasim-riscv-soc/commit/53d6a44982fc34053f73a11c3e088427c850bad2) | [合格](https://github.com/kurochan001/kirimasim-riscv-soc/actions/runs/52949271916)（`b32ff106`） | [なし（空欄の Issue のみ）](https://github.com/kurochan001/kirimasim-riscv-soc/issues/new/choose) | RTL、OS、ツールチェーン、kirimasim の版、適用パッチ、イメージのハッシュ、seed を記録します。外部の CPU RTL と OS の配布条件を維持し、未実行の試験は `NOT_RUN` として合格数に含めません。 |
| `kirimasim-lec` | [0e35a0a2](https://github.com/kurochan001/kirimasim-lec/commit/0e35a0a236901814de1d4a7e7a51f6afc27325ed) | [合格](https://github.com/kurochan001/kirimasim-lec/actions/runs/53280315333)（`785fbbab`） | [4 フォーム](https://github.com/kurochan001/kirimasim-lec/issues/new/choose) | 比較点ごとの判定の手段、前提、比較しなかった点を記録します。未決着や未対応付けの点を等価と報告しません。 |
