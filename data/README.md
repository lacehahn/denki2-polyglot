# 公開版データ

自作教材のconcepts.json（132ポイント）、concepts_zh.json / concepts_vi.json / concepts_hi.json（各132件）、diagrams/（69枚）を維持しています。sources.jsonは出典メタデータ、exams.jsonは年度・期などの事実情報です。

questions.json と figures/ は存在してはいけません。取得済み過去問PDF・OCR・抽出テキストも削除しています。アプリ内の公式PDFリンク一覧は `app/src/main/assets/data/past_exams.json` です。

教材同期: `python3 scripts/prepare_assets.py`。検証: `python3 scripts/validate.py`。旧抽出・取得スクリプトは使用しません。
