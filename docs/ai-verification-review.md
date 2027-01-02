# kirima シリーズで AI にどこまで検証を任せられるか

[English](ai-verification-review.en.md) · [README](../README.ja.md) · [ロードマップ](roadmap.md)

**2026 年 12 月 30 日　設計レビューと導入案（未承認）**

対象は [kirima-meta の管理台帳](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.toml) にある 19 件です。基準は [スイート 2026.12.3](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.lock.json) です。kirima-meta は `c5a77b82`、管理対象外の kirima-db は公開版の `7a672557` で確認しました。

> 調査後、[現在の管理台帳](../manifest.toml) に kirima-db が 20 件目、kirima-lint が 21 件目、kirimasim-riscv-soc が 22 件目、kirimasim-lec が 23 件目として加わりました。以下の「候補」は調査時点の提案です。スイート `2026.12.3` と第 5 節の調査対象は引き続き 19 件です。

## 結論

**まず既存のリポジトリで、AI が作った検証環境のバグ検出能力と、失敗原因を切り分ける精度を測ることを提案します。** 故障注入、回帰、波形比較、反例再生を再利用できます。

公開済みの [kirima-db](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/README.md) を 20 件目の管理対象候補とし、任意の連携から始めます。継続評価用の問題と解答を独立して管理する段階で、非公開の `kirima-ai-evals` を 1 件だけ新設する案を推奨します。

19 件の固定版の README、親の実装・仕様、主要な計画、試験記録、故障パッチ、関連 Issue を照合しました。以下の実績値は各プロジェクトの記録です。今回の調査でシミュレーションや AI の比較試験は行っていません。この文書は検討用です。Phase 1 の定期レビューの完了記録には含めず、管理台帳や承認済みの仕様も変更しません。

[PR #16](https://github.com/kurochan001/kirima-meta/pull/16) の提案 A5・A6 に関連して、DDR を使った評価手順を具体化しました。リポジトリの分割時期には別案があります。ここでは既存の CLI で先に試し、MCP 専用の入口や共通の採点環境が必要になった段階で分離する案を示します。

### 現状の評価

次の表は、既存の仕組みと試行記録から見た開発上の優先度です。モデルの成績はこれから測ります。

| 分野 | 現状の評価 | 次に確かめたいこと |
|---|---|---|
| AI による開発・検証環境構築・テスト生成 | 実績あり | 読み取り専用レビュー、UVM テンプレート、Builder を組み合わせて再現できるか |
| Fail の切り分け・実行データ統合 | 連携を試せる段階 | ログや波形に加えて実行 DB を使うと誤診が減るか |
| フォーマル検証と UNR | 2 系統の検査器と反例再生あり | 有界安全・証明済み・判定保留を区別できるか |
| 生成した検証環境と自動修正の品質保証 | 最優先で補強 | 検査を弱めた修正や、比較しないテストを検出できるか |
| AI の継続評価と知識の再利用 | 個別試行を横断比較へ広げたい | 過去の判断を根拠と版までたどり、未知の問題で再評価できるか |
| AI 用 LSI の実用検証 | 回路例あり | 演算とメモリ転送を一緒に検証できるか |

## 1　何を優先するか

| 優先 | 観察したこと | 最初の改善と合格条件 |
|---|---|---|
| 最優先 | [AI が作成した APB4 テスト](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/docs/notes/m3-trials.ja.md#L20-L39) の初稿は正常系を通過しましたが、埋め込み故障の検出は 22 件中 15 件でした。テスト追加後は全 22 件と類似 3 件を検出しました。 | 正常版を通し、故障版で狙ったチェッカーが作動したときに検出と数えます。コンパイル失敗、タイムアウト、別のエラーは別集計にします。 |
| 最優先 | [DDR の実例](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d2-rtl.ja.md#L152-L156) では最大 256 ビートを意図していた刺激が、実際は 32 ビートまででした。修正後は 200 ビート以上の観測を要求しています。 | 要求ごとに発生すべき刺激、実際に受理した転送、比較した件数、未照合のトランザクションを記録します。比較が必要な項目で 0 件なら未検証とします。 |
| 最優先 | [AI の診断試行](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/docs/notes/m4-trials.ja.md#L73-L93) では 34 件の失敗を 3 つの原因に正しく分類しました。1 回の試行で、3 件とも 1 行の変更で生じる故障でした。 | 複数ブロックにまたがる障害、期待値の誤り、設定不備、証拠不足を加えます。根因ごとの正答、誤った断定、正しく保留できた件数を測ります。 |
| 高 | [親のレビュー出力](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/agents/prompts/worker-review.md) は Markdown で、[実装](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/scripts/worker_exec.py#L472-L484) は所見を文字列として保存します。[タスクの正常終了](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/scripts/worker_exec.py#L524-L553) から指摘の有無や妥当性は分かりません。 | 実行状態、調査範囲、指摘の重大度、裏取りの状態を別々に保存します。根拠を読めなかった項目を「問題なし」に集計しません。 |
| 高 | [人手抽出の手順](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/review-sample.md#L5-L22) では kirimasim だけが一致するケースが選ばれず、[記録](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/coverage/human-review.json) は空です。[UVM の要求案](https://github.com/kurochan001/kirimasim-uvm-tests/blob/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8/README.ja.md#L31) 4,218 件には 2,773 テストが直接対応しますが、個別の人手照合は未記録です。 | 無作為抽出と別に、単独一致、期待値変更、解釈が割れる項目を優先確認します。重点抽出分は母集団の誤り率の推定に混ぜません。 |

### 合格した修正が検査を弱めていないか

[kirimasim 本体の AI 方針](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/docs/spec/AI_POLICY.md#L25-L41) にある期待値変更と実装変更の分離を、リポジトリをまたぐ修正にも広げます。変更前後で次の差分を出し、根拠のある変更だけを承認者が確認できるようにします。

- テストの削除やスキップ、期待値、許容誤差、終了条件、既知不具合への振り替え
- アサーションの無効化、前件の成立回数、assume の追加、探索深さ、カバレッジの除外と分母
- 比較対象のトランザクション、比較件数、未照合数、刺激や判定器の変更。比較を必要としない検査は計画で区別します。

RTL 修正では、固定した刺激と検査で修正前に失敗し修正後に合格することを確認します。期待値やランナーの修正では、DUT を固定し、独立した仕様根拠と正常・異常の対照例を使います。テスト強化では、それまで通過した既知の故障が狙った理由で失敗することを確認します。

## 2　最初に試す DDR の診断

[DDR の D6 記録](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d6.ja.md#L55-L72) には、同じスコアボードの報告 ID を生む異なる故障があります。エラーのグループは初動の手掛かりです。グループに含まれる全件の原因を同じと決めると誤修正につながります。

| 採点者が知る故障 | 共通の報告 ID | AI に求める切り分けと、次に試す実験 |
|---|---|---|
| [読み出しが DRAM の 1 クロック分遅い](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/mutants/dfi_read_late.patch) | `SCB_DATA` | READ 発行からデータ取り込みまでを設定 CL と照合。全バイト書き込みでもずれが残るか調べます。 |
| [書き込み最終ビートのストローブをすべて有効にする](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/mutants/axi_last_mask_lost.patch) | `SCB_DATA` | 書き換え禁止のバイトが変わるか調べます。最終ビートだけストローブを変え、同じ場所を読み戻します。 |
| 正常版と、上の 2 例で報告 ID しか渡さない条件 | 正常版はエラーなし | 正常時に不具合を作り出さず、ID だけでは原因を保留し、必要な追加情報を指定できれば正解です。 |

[既存の故障注入処理](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/scripts/mutate.py#L332-L392) は正常版も実行します。環境を準備した kirimasim-uvm-ddr の作業コピーのルートで、採点側が行う動作確認の例です。出力先には新しいディレクトリを指定します。

```bash
python3 scripts/mutate.py --out work/triage-pilot-01 \
  --only dfi_read_late axi_last_mask_lost
```

これは題材の成立を確認するコマンドです。AI の盲検試験には別の準備が要ります。

1. この 2 件は既定の検証項目が AXI-01 と AXI-03 に分かれます。可能ならどちらの故障も検出できる共通の刺激を作り、正常版で合格することから確認します。異なるテストを使う場合は、テスト名や項目番号だけで推測していないかを別に検査します。
2. 採点者がケースを匿名化します。パッチ、変異名を含むパス、正解表、履歴、過去の回答を推論環境から外します。公開済みの問題は動作確認に使い、最終評価には新しい非公開の変種を残します。
3. AI には最初に仮説、根拠、反証、次の実験と予想を提出させます。採点側が実験を行い、結果を見た AI が診断を訂正できるかも記録します。
4. この 2 件が安定したら、[同じ `SCB_COMMAND_STRAY` の 2 件](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d6.ja.md#L68-L69) と、[同じ表示で RTL 故障と期待値誤りが混在する例](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/docs/notes/m6a-failure-signatures-proposal.md#L30-L34) を加えます。

### 追加実験で仮説を確かめる

今は保存した入力から再実行できます。[kirimasim の P8〜P11](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/README.md#L121-L124) のうち、P8 の設計情報と P10 の実行結果を先に利用します。将来、P9 の実行制御と P11 のチェックポイントを利用できれば、失敗直前の状態から追加実験を行う案も考えられます。

```mermaid
flowchart TD
    F["失敗時の入力と検査を固定"] --> H["AI が原因候補と予測を提示"]
    H --> E["条件を一つ変えて再実行"]
    E --> Q{"原因を絞れたか"}
    Q -->|いいえ| B{"追加実験が可能か"}
    B -->|はい| H
    B -->|いいえ| U["判断保留と不足情報を記録"]
    Q -->|はい| R["最小再現例と修正案を作成"]
    R --> T["回帰・故障注入・反例再生"]
    T --> G{"検査の強度を維持して合格したか"}
    G -->|いいえ| B
    G -->|はい| A["人が根拠と変更内容を確認"]
```

## 3　診断精度と手間をどう測るか

[kirima-db の比較計画](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/docs/notes/review-2026-12-26.md#L83-L94) を出発点にします。[regress の過去の試行](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/docs/notes/uvm-triage-proposal.md#L21-L32) では 24 種類の故障のうち、スモークで観測できた 10 種類から 52 件の失敗が発生しました。異なるシグネチャは 9 種類です。52 件すべてを別問題として平均すると、多くの失敗を出す故障に結果が偏ります。

| 評価する作業 | 母数と採点 | 誤判定を発見する仕掛け |
|---|---|---|
| 原因の特定 | 観測できた根因ごとに、故障箇所と発生メカニズムの正答、修正担当の正答を別に集計 | 同じ症状の別原因をまとめた数と、1 原因を重複報告した数を記録 |
| テストの強化 | 元のスモークで検出しなかった 14 種類は追加テストの候補。既存の全件回帰での検出状況も確認 | 正常版の誤報、狙った検出、等価な変異、観測不能、実行失敗を分離 |
| 判断の保留 | 根拠不足の問題で正しく保留した割合と、十分な問題で回答できた割合を併記 | 何でも保留する戦略や、証拠のない断定が有利にならないようにする |
| 修正 | 修正前の再現、修正後の解消、非公開変種、既存回帰、検査条件の維持を別々に判定 | 比較の削除、例外の追加、許容差の拡大だけで通した修正を検出 |
| 運用 | 問題ごとの経過時間、モデル入出力、シミュレーション CPU 時間、再実行数、人の確認時間 | 同じ正答水準で比較します。ローカル推論の時間も含め、費用不明を 0 円に換算しない |

### 比較条件

A はログ＋ソース、B は A＋波形、C は DB＋リーダー、D は DB＋コマンドと手引きです。まず A と D を同じモデル、同じ問題、同じ時間上限で各 3 回以上、新しいセッションで実施します。差が出たら B と C を追加して寄与を切り分けます。各条件で参照できるソースや仕様の差も残します。数件の試行は手順の確認に使い、モデルの優劣の断定には使いません。

**実際の担当振り分け**　過去の [本体 #469](https://github.com/kurochan001/kirimasim/issues/469) は VPI の実装、[tests #186](https://github.com/kurochan001/kirimasim-tests/issues/186) は計測オプション、[tests #182](https://github.com/kurochan001/kirimasim-tests/issues/182) は期待値が論点です。後二者は[修正コミット](https://github.com/kurochan001/kirimasim-tests/commit/fa8ac83ea18ee18c8e922361e8cfe95740305709)も確認できます。Issue 本文を AI に渡すと正解が見えます。修正前の再現物と必要な仕様だけから、担当と最小の判別実験を答えさせます。

**ローカル LLM と学習**　ログの要約や関連信号の選択は小さいモデルでも試せます。採点済みの事例だけを検索や学習の候補にし、出所と再利用条件を残します。同じ故障のシード違い、派生パッチ、類似設計を一組にして、組ごとに学習用と評価用に分けます。評価用の解答を RAG や追加学習から外します。まず現行モデルと手順だけで基準成績を取ります。

### 評価対象を広げる案

| 作業 | 出題例 | 採点の根拠 |
|---|---|---|
| RTL の理解と生成 | 仕様に従って同時要求の優先順位を説明し、RTL を書く | 独立した参照モデル、境界条件、仕様の該当箇所 |
| UVM・SVA の生成 | テスト、スコアボード、プロパティを書く | 正常系の誤報、前件成立、比較件数、未知の故障の検出 |
| 診断と修正 | DUT、検証環境、ツール、設定のどこを直すか判断する | 再現例、初回の不一致、修正前後の差、既存回帰 |
| カバレッジと UNR | 未達点に届く刺激を作るか、到達不能の根拠を示す | 到達例の再生、証明と仮定、未確定の扱い |
| AMS と性能 | 境界の時刻ずれを調べ、精度を保って高速化する | 同じ条件での波形誤差、イベント順、時間とメモリ |

Claude Code、Codex、ローカル LLM、QLoRA 適用後のモデルを比べる場合は、各実行のモデルと利用可能なツールも記録します。利用できる情報や操作が異なる場合は、モデル単体の差とは断定できません。

## 4　kirima-meta での改善案

1. **確認した範囲を記録します。** [スイート](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.lock.json#L1-L7) は `baseline: true` で検証済み OS は空です。[DDR の固定版](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/tools.lock.json#L10-L17) は `632a8c0b`、[親で記録した本体](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/docs/repositories.md#L119-L121) は `7bcf3120` です。予定の SHA、実際に使ったバイナリ、入力、seed、OS、検査名、結果、未実行理由を結びます。版が違うだけで不合格にする必要はありません。
2. **対応機能を実行で確かめます。** [台帳の静的照合](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/manifest.toml#L39-L53) で明示されているのは C API の 1 組です。[JSON の受け渡し一覧](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/docs/repositories.md#L61-L78) から優先度の高い形式を選び、書き手と読み手の組み合わせごとに、正常、欠落、未対応版、保留を試します。[kirimaspice](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/README.md#L27-L29) のように同じ版表示でも `retryStep/1` の有無が違う例があります。
3. **Phase 2b に実用例を加えます。** [既存の計画](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/docs/roadmap.md#L74-L88) に Builder と DDR を名指しした結合検査は見当たりません。`builder_min` で ZIP 生成からテスト実行まで、`ddr_min` で正常系と既知故障の検出を確認します。長時間の故障注入は各案件側で実行し、親は結果を参照します。AI の成績は再現可能なツール結合検査と分けて報告します。
4. **AI の所見を後から追える形にします。** [タスクのモデル指定](https://github.com/kurochan001/kirima-meta/blob/c5a77b820b964ac1aededa68d1bcaae7e77d6a86/scripts/dispatch.py#L416-L432) が `default` の場合も、取得可能なら実モデル名、プロンプトの版、参照した証拠、未確認範囲を記録します。Markdown は閲覧用に残し、指摘ごとの ID、重大度、担当候補、根拠箇所、次の確認、確認結果を機械可読にします。取得不能な情報は不明とします。
5. **検索対象に版と状態を付けます。** DDR の同じ SHA で [README](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/README.ja.md#L9) は D6 未開始、[引き継ぎ](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/HANDOFF.ja.md#L19) は進行中です。最新の作業状況を示す文書を決め、現行版、提案、過去の測定、未統合の実験を分けます。履歴を消さず、根拠が食い違えば両方を示します。

### データの受け渡し

`kirimasim-regress` が実行の合否を管理し、`kirima-db` が個別の実行と根拠を保持します。[DB の診断仕様](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/docs/spec/TRIAGE.md#L113-L139) にある候補・確認・反証・未検証・意見の不一致を再利用します。親は複数リポジトリの証拠への参照と判断の経過を記録します。1 回の試行が複数の実行を含み得るため、試行 ID と実行 ID を区別します。

[DB の未対応項目](https://github.com/kurochan001/kirima-db/blob/7a6725577f8e4ce6d35864e51d62c0b03dbbef8e/docs/AI_TRIAGE.md#L216-L225) のうち、比較件数、アサーション試行、force、トランザクションの記録を優先します。ローカルで最初の不一致付近の信号・時間窓だけを取り出し、必要なら広げます。外部サービスに出せる範囲を案件ごとに指定し、非公開データや生波形を公開側の CI に載せずに試せる構成にします。

### 各ツールと評価側の分担案

```mermaid
flowchart TD
    M["kirima-meta が版と検査範囲を記録"] --> R["kirimasim-regress が回帰を実行"]
    R --> D["kirima-db に実行ごとの証拠を保存"]
    D --> T["AI が診断と修正案を提出"]
    T --> V["固定した条件で再検証"]
    V --> D
    V --> S["採点側が検出力と診断精度を集計"]
    K["隔離した正解と追加の故障例"] --> S
    S --> A["人が採否を判断"]
```

## 5　管理対象 19 件の分担案

左列は調査した固定版へのリンクです。右列は既存の仕組みを使って追加する確認です。各ツールの内部実装を親に移す必要はありません。

| リポジトリ | 活かせるもの | 次に追加する確認 |
|---|---|---|
| [slang](https://github.com/kurochan001/slang/blob/9ab65473c609d8795d266ed3d085b7756dca42c5/README.md) | フロントエンドのフォークと固定タグ | 同じ最小 RTL を複数の固定版で読み、解釈の差と実行時の差を分離します。 |
| [kirimasim](https://github.com/kurochan001/kirimasim/blob/7bcf3120fba1a56af7074f81d958527b20958a60/README.md#L121-L124) | inspect、結果・カバレッジ JSON | 失敗位置からインスタンス、宣言、関係信号を小さく抽出します。提案段階の P11 を前提にしません。 |
| [kirimaspice](https://github.com/kurochan001/kirimaspice/blob/f8c608d74a9828580958896321e1cd4126d04933/README.md#L27-L29) | 実行制御と対応機能の問合せ | 収束失敗時の刻み、積分法、反復、再試行、誤差条件を残し、精度条件を緩めた改善を見分けます。 |
| [kirimasim-ams](https://github.com/kurochan001/kirimasim-ams/blob/533031e3006de679ade18dd5bfd6e4dc80c1927e/README.md#L239-L242) | 時刻同期と RC 回路の比較例 | 丸めで観測行が 1 行増える例と、実際にデジタルの遷移を変える差を区別します。 |
| [kirimasim-fmi](https://github.com/kurochan001/kirimasim-fmi/blob/d5ee92c97ff485f94c7f5a209ece2ae0ce122bc5/README.md#L27-L41) | モックの早期復帰・巻き戻し | 仮のステップと確定した区間を記録し、モックの合格を実 FMU の合格に含めません。 |
| [kirimasim-regress](https://github.com/kurochan001/kirimasim-regress/blob/33024fa04ebf0701766971a996782804075c6a15/README.md#L368-L370) | 症状の分類、波形差分、二分探索 | 症状の中で異なる発生位置を抽出します。同じ失敗を維持する範囲で刺激列を短縮し、再現例を残します。 |
| [kirimasim-unr](https://github.com/kurochan001/kirimasim-unr/blob/cf3d3e5efe5621d264d07d0b3efbf0c80fad0c7b/README.md#L127-L143) | 到達例の再生と到達不能の根拠 | 到達例を固定回帰に戻します。探索不足や時間切れを AI が除外候補に紛れ込ませないか検査します。 |
| [kirimasim-formal](https://github.com/kurochan001/kirimasim-formal/blob/7f1b31b311b6d61b5505e2781ed36eab21701e78/docs/integration/ai-and-mcp.md) | 上流由来の MCP と提案の検査 | 読み取りと提案を分離し、採否に用いた検査結果を残します。シリーズ全体との連携は別途確認します。 |
| [kirimasim-formal-native](https://github.com/kurochan001/kirimasim-formal-native/blob/ea9a90ea11b7446ada427099ba522d399289fb69/README.md#L14-L22) | 独自の有界検査器 | 同じ仮定、深さ、対応構文の範囲で差を比較し、差が出た例を再生します。 |
| [kirimasim-formal-tests](https://github.com/kurochan001/kirimasim-formal-tests/blob/c9e3f43bf2352bf721c2f16d36f7e3c64b63e2db/docs/regression.ja.md#L47-L63) | 正常・故障例と反例 | 深さ 3 で有界安全、4 で違反の `edge_repeat` を使い、AI が証明済みと誤記しないか試します。 |
| [kirimasim-tests](https://github.com/kurochan001/kirimasim-tests/blob/6b2105298d294ccf01641e5559e5010bf74393ce/docs/review-sample.md) | 規格照合と層別抽出 | 単独一致や最近変えた期待値を人の重点確認に回します。 |
| [kirimasim-uvm-tests](https://github.com/kurochan001/kirimasim-uvm-tests/blob/d0658e663c7a9997c33f264c0ce0c84c7df4a4b8/README.ja.md#L25-L32) | 要求・テスト対応と対照実験 | AI 照合済み、人手照合済み、未承認範囲を集計上も区別します。 |
| [kirima-uvm](https://github.com/kurochan001/kirima-uvm/blob/4ca20fd91d565395c747197e09e8ef04e6a2c479/README.md#L33-L48) | 公式版、互換モード、修正モード | 同一刺激でモード差を追い、ライブラリの差を本体の退行と誤認しないか試します。 |
| [kirimasim-uvm-template](https://github.com/kurochan001/kirimasim-uvm-template/blob/acbef59ddd4769abb7bdedf8687a0715ff66a409/docs/ai/TRIALS.ja.md) | 作業別の AI 試行と検査スクリプト | 生成したテストの比較量、未検出故障、正常系の誤報を継続して記録します。 |
| [kirimasim-uvm-builder](https://github.com/kurochan001/kirimasim-uvm-builder/blob/00df755e2bbf2437ab4219f5974b42d1837896ac/README.md#L11-L27) | オフラインでのキット生成 | キットの指定条件と実際に実行されたテストを突き合わせ、簡易テストの検査範囲を表示します。 |
| [kirimasim-uvm-ddr](https://github.com/kurochan001/kirimasim-uvm-ddr/blob/3f59f81e57b59e90ce920d151a672fa1df61d7bb/docs/notes/d6.ja.md#L55-L72) | AXI4 から DDR 側までの故障注入 | 同じ報告 ID を出す別原因の特定と、次の実験の有効性を測ります。 |
| [kirimasim-vscode](https://github.com/kurochan001/kirimasim-vscode/blob/b90b03bb928c083525f82abb595570416c47c4bf/README.md#L867-L875) | グループ、差分、二分探索の表示 | 仮説から波形・ソース・再試行へのリンクを付け、確認済みの原因と表示を分けます。 |
| [kirimasim-bench](https://github.com/kurochan001/kirimasim-bench/blob/4dcde25aafff7504cd5ac730e9e37c9e8a1b79c8/README.md) | 同じ条件での速度・メモリ比較 | 性能回帰の根拠を AI 評価から参照します。シミュレータ速度と AI の診断時間は別に集計します。 |
| [lsi-verification-handbook](https://github.com/kurochan001/lsi-verification-handbook/blob/affc0b2ef950b20a3215d2fd6978d7621a86fd2d/examples/local-ai-review/README.md) | 不適切な AI 提案の教材と実行例 | 教材を公開の練習問題にし、未公開の変種で初見の判断を測ります。 |

## 6　リポジトリを増やす判断

| 候補 | 判断 | 理由と独立させる条件 |
|---|---|---|
| 既存の `kirima-db` | 任意の連携を試す | 20 件目の候補です。まず回帰結果の取り込みと診断の再現性を確認します。生のログや機密性のある実行データは別管理にし、正式な登録と baseline の更新は別途判断します。 |
| `kirima-ai-evals` | 新設する場合の第 1 候補 | DDR、言語適合試験、フォーマルなどで同じ採点手順を共用し、正解・未公開変種・採点器の閲覧権限や更新周期を分けたくなった時点で独立します。各ツールのテストは元の場所で保守します。 |
| `kirima-mcp` | 当面保留 | まず既存の CLI と JSON を再利用します。複数のクライアントが同じ検索や操作を必要とする段階で、読み取り専用の入口から始めます。 |
| `kirima-knowledge` | 当面保留 | 過去の不具合、根拠、修正、回帰テスト、回避策が有効な版を横断検索します。検索用の索引を独立して配布する必要が生じたら分離します。 |
| `kirimasim-mutation` | 当面保留 | 既存の故障注入処理を使います。複数の設計で変異の生成や検出判定を共用できる段階で独立を検討します。 |
| `kirimasim-uvm-npu` | 次の実用評価候補 | [手引きの 6 例](https://github.com/kurochan001/lsi-verification-handbook/blob/affc0b2ef950b20a3215d2fd6978d7621a86fd2d/examples/local-ai-regression/README.ja.md#L1-L14) は INT8 シストリックアレイ、再量子化、活性化関数、畳み込みのラインバッファ、Top-K 選択、FP16／MXFP8／MXFP4 の GEMM と量子化を扱います。まず小規模な演算と AXI4・DDR を接続し、丸め・飽和、転送の停滞、メモリ書き戻しを同時に検査します。独自 RTL やドライバーの継続開発が必要になれば独立案件にします。 |

### 次の実用評価例としての AI アクセラレータ

最初は小さな行列演算を一つ選び、入力と重みの読み出しから結果の書き戻しまでを追います。演算の誤りとデータ転送の誤りを区別できるよう、参照モデルの期待値とメモリの実データを照合します。

```mermaid
flowchart TD
    SW["CPU・C ドライバー"] --> CFG["制御レジスタ"]
    CFG --> NPU["AI アクセラレータ"]
    NPU <--> DMA["DMA"]
    DMA <--> AXI["AXI4"]
    AXI <--> DDR["DDR4 コントローラ"]
    DDR <--> MEM["DRAM モデル"]
    REF["Python・C++ 参照モデル"] --> SCB["UVM スコアボード"]
    MEM --> SCB
    NPU --> SCB
    SVA["SVA・フォーマル検証"] -.-> DMA
    SVA -.-> NPU
```

### 実施順の案

Phase 1 の横断レビューで未確認範囲と期待値変更を記録し、Phase 2a で実行版と検査結果を結びます。並行して DDR の小規模な採点を試し、Phase 2b で短い結合検査を追加します。Phase 2c の自動修正を広げる前に、弱めた検査で合格する例を意図的に入れ、採点側が拒否できるか確認します。

その後、共通採点の独立、P9・P11 を活用したデバッグ、AI アクセラレータの実用検証へ進む順序を提案します。ローカル LLM や QLoRA の改善は、初期の基準成績と同じ条件で測り直します。

参考になる外部研究として、[AssertLLM2（Wu ほか、2026 年 5 月）](https://arxiv.org/abs/2605.27472) は、仕様からの SVA 生成を構文、フォーマル検証、カバレッジ、故障検出の複数の観点で評価しています。kirima ではさらに、失敗原因の振り分けと修正後の検査維持まで測る価値があります。
