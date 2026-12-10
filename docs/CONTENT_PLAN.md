# フェーズ1 コンテンツ計画

確認日: 2026-12-10。対象は第二種電気工事士の学科試験。Android コードは作成しない。

## 公式情報

[令和8年度下期受験案内](https://www.shiken.or.jp/construction/upload/r8kmousikomiannai2.pdf)の「出題形式」「科目と範囲」「合格基準」を基準とする。学科は四肢択一50問、120分、100点満点（各2点）、60点以上で合格。筆記方式とCBT方式がある。過去問データは公式に公開された筆記方式の問題であり、非公開のCBT問題を再現しない。

科目（公式表記）:
1. 電気に関する基礎理論
2. 配電理論及び配線設計
3. 電気機器、配線器具並びに電気工事用の材料及び工具
4. 電気工事の施工方法
5. 一般用電気工作物等の検査方法
6. 配線図
7. 一般用電気工作物等の保安に関する法令

依頼文の「一般用電気工作物」は現行公式の「一般用電気工作物等」に合わせる。法令・数値条件は学科対策として説明し、実工事には現行規定と現場条件の確認を要する。

## 公開過去問の調査と収集方針

[公式一覧1](https://www.shiken.or.jp/construction/second/qa/)には2024年下期～2026年下期、[一覧2](https://www.shiken.or.jp/construction/second/qa/index_2.html)には2024年上期・2023年上期/下期（各午前・午後）などが掲載されている。さらに古い年度は一覧3～7へのリンクがある。今回は依頼の例に合わせ2023～2025年の上期・下期、2023年は午前・午後を区別して全8回400問を収集対象とする。各回に公式の問題PDFと解答PDFがある。HTMLは索引、問題と正解はPDF。各PDFの実URL・ハッシュ・テキスト有無は sources.json と取得スクリプトの出力で確定する。

テキストPDFを優先し、PyMuPDFで座標付き抽出を行う。数式、写真、配線図、図形の選択肢は画像を正本として切り出す。文字抽出ができないスキャンPDFに限りローカルQwen（127.0.0.1:8000）を使用し、その場合は方法を記録する。正解は公式解答表のイ・ロ・ハ・ニを0・1・2・3へ機械変換し、欠落や重複があれば取り込みを停止する。推測で補完しない。未取得・抽出未完了は明記する。

## 著作権と用途

本プロジェクトは個人学習用のみ。データ・図版の再配布、ストア公開はしない。試験問題の著作権は一般財団法人電気技術者試験センターに帰属する。公式一覧は教育目的の使用について許諾・使用料不要とする一方、出典と改変の明記を求めている。これは著作権の放棄ではない。将来のアプリでは各問に年度・期・午前午後・試験区分・出典URLを表示し、「個人学習用」を常時確認できるようにする。独自の解説と公式問題は来歴を区別する。

## データ設計

JSON Schema draft 2020-12をdata/schema.jsonに置く。文書ごとに$defsへ参照する。概念は科目→章→ポイント。IDは安定したASCII文字列で、表示名は日本語。本文150～400字、数式・タグ・参照source_idsを持つ。問題はexam_id・year・session・variant・numberで試験回と順序を固定し、4選択肢、0始まりのanswer、concept_ids、公式の問題/解答source_idとページを記録する。

画像選択肢にはchoicesに公式の選択肢記号を入れ、choice_figuresで各選択肢画像を指定できる。figureは設問全体の正本画像。共通配線図はcontext_figuresとして別途参照する。数式の文字抽出には順序や上付きの欠落があり得るため、text_qualityを明記し原画像を必ず併用する。OCR結果や編集済み転記を原文と偽らない。

sources.jsonは取得URL・UTC日時・SHA-256・ローカルパス・抽出方法・用途を記録。stats.jsonは概念数、科目別問題数、年度・回別分布、抽出状況を算出する。スキーマだけでは検証できないID参照、ファイル実在、ハッシュ、各回50問、文字数はscripts/validate.pyで確認する。

将来のRoomではSubject/Chapter/Concept/Exam/Question/QuestionConcept/Source/Attempt/AttemptAnswer/WrongAnswerを分離し、公式問題のIDと学習記録のIDを混同しない。試験時間7200秒、合格点60点、配点2点をExamに保持する。UIは「学習」「演習」「過去問」「間違いノート」「採点する」「出典」「個人学習用」。

## 完了条件

7科目、各3～6章、各3～8ポイント、計120以上の日本語本文を制作する。取得できた全対象回の50問と公式正解を対応させる。図版はローカル参照で欠落させない。検証コマンドは `python3 scripts/validate.py`。最終実測・制限事項は本書末尾とdata/stats.jsonへ追記する。

## 収集・制作結果（実測）

公式の[学科試験のポイント](https://www.shiken.or.jp/construction/second/department/)でも120分・50問を確認した。2023年度から名称が「学科試験」となり、CBT方式が導入されている。合格点60点、各問2点は受験案内と公式問題用紙を照合した。

7科目・22章・132ポイント、本文182～211字。2023～2025年の8回・400問を取得。基礎理論は4章、他の科目は各3章、各章のポイント数6。各問に4選択肢画像と公式正解を保持する。

|年度|回|問題数|問題PDF|解答PDF|
|---|---|---:|---|---|
|2023|上期午前|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20230528_co_second_q01.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20230528_co_second_a01.pdf)|
|2023|上期午後|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20230528_co_second_q02.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20230528_co_second_a02.pdf)|
|2023|下期午前|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20231029_co_second_q01.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20231029_co_second_a01.pdf)|
|2023|下期午後|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20231029_co_second_q02.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20231029_co_second_a02.pdf)|
|2024|上期|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20240526_co_second_q01.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20240526_co_second_a01.pdf)|
|2024|下期|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20241027_co_second_q01.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20241027_co_second_a01.pdf)|
|2025|上期|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20250525_co_second_q01.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20250525_co_second_a01.pdf)|
|2025|下期|50|[テキストPDF](https://www.shiken.or.jp/construction/upload/20251026_co_second_q01.pdf)|[テキストPDF（図形文字を含む）](https://www.shiken.or.jp/construction/upload/20251026_co_second_a01.pdf)|

スキャンPDFは2023年下期の公式解答2件のみ。指定のローカルQwen visionを使用し、全100セルの原画像照合後に取り込んだ。8問題PDFはpypdfによる文字抽出とPyMuPDFによる座標分割・画像化を併用した。

取得した設問と公式正解の対応は400/400（100％）。これは完全な原文テキストの校正率ではない。文字抽出には図形文字の欠落や図内文字の混入があるため、画像を正本とする。完全な本文・選択肢転記は未完了として明示する。

関連ポイントの仮紐付けは371問、未紐付けは29問。詳細は[品質・検証結果](VALIDATION_REPORT.md)とstats.jsonを参照。全132ポイントに対応する演習問題が揃っているわけではない。

公式一覧1～7で2009～2026年の公開リンクを確認した。対象外PDFの文字層は未調査として[公式公開資料一覧](SOURCE_INVENTORY.md)に区別した。対象8回に入手不可はない。

独自解説の根拠資料には受験案内・公式学科案内、法令分野にはe-Govの電気工事士法、電気用品安全法、電気設備に関する技術基準を定める省令を収集した。受験案内は科目範囲の根拠であり、独自解説の全文をそこから抽出したという意味ではない。全件の専門校閲は今後の作業。

|データ|バイト数|
|---|---:|
|concepts.json|148,732|
|exams.json|3,440|
|questions.json|769,527|
|schema.json|14,963|
|sources.json|39,775|
|stats.json|5,001|
|ui_ja.json|752|
|figures/（2025ファイル）|66,104,591|
|sources/（65ファイル）|29,213,984|

再配布・ストア公開はしない。フェーズ2では各問のattributionと出典URL、個人学習用表示を表示する。資料の版を保持し、現行の解説を加えても公式の原文・公式正解を上書きしない。
