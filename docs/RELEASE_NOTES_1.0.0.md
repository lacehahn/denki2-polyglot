# 公開版 1.0.0 リリースノート

公開版は `jp.denki2.release`、versionCode 1。表示名は「第二種電気工事士」。Roomスキーマはv4のままです。

## 過去問を外した理由と変更

依頼時に提示された電気技術者試験センターFAQ277の方針（過去問の著作権は同センターに帰属し、公表PDF以外の電子データ提供はできない）に沿って、問題本文・選択肢・正解・問題画像・取得PDF・OCR結果・一時バックアップを公開版から削除しました。この作業ではネット接続による法務情報・リンク到達性の再確認はしていません。

過去問画面は公式PDFへのリンク一覧です。ACTION_VIEWで外部ブラウザ/PDFビューアへ委譲し、アプリはPDFを取得・キャッシュ・保存しません。INTERNET権限もありません。問題依存の演習開始・誤答統計・復習導線は、問題が空のため表示されません。

ホームは学習済みポイント数/132、お気に入り数、直近の学習日を表示します。ポイントを開いた時点で学習済みとしてSharedPreferencesに記録します。自作132ポイント、自作図69枚、日本語と中文・Tiếng Việt・हिन्दीの切替、お気に入りは維持しました。

subjects / chapters / concepts / sources / 翻訳のみを取り込み、exams / questions / choices / question_conceptsは空です。残すexams.jsonは年度・期・名称を表す事実情報だけに整理し、問題への参照を除去しました。Aboutにセンターと無関係である旨とリンク提供である旨を掲載しました。

## 削除一覧と容量

論理ファイルサイズの合計（ファイルシステムの割当容量とは異なる）。全件は [REMOVED_RELEASE_FILES.tsv](REMOVED_RELEASE_FILES.tsv)。再ビルド前の生成物はクリーンにしました。

| パス | ファイル数 | バイト |
| --- | ---: | ---: |
| `app/src/main/assets/data/questions.json` | 1 | 773,090 |
| `app/src/main/assets/data/figures/` | 2,024 | 14,003,940 |
| `data/questions.json` | 1 | 773,090 |
| `data/figures/` | 2,025 | 66,104,591 |
| `tmp/` | 27 | 11,160,565 |
| `data/sources/` | 50 | 21,671,162 |
| **合計** | **4,128** | **114,486,438** |

## 公式リンク

依頼で指定されたURLをそのまま収録しています。

| 年度 | 試験日 | 問題 | 解答 |
| --- | --- | --- | --- |
| 令和8年度 下期 | 2026-10-25 | [問題PDF](https://www.shiken.or.jp/construction/upload/20261025_co_second_q01.pdf) | [解答PDF](https://www.shiken.or.jp/construction/upload/20261025_co_second_a01.pdf) |
| 令和8年度 上期 | 2026-05-24 | [問題PDF](https://www.shiken.or.jp/construction/upload/20260524_co_second_q01.pdf) | [解答PDF](https://www.shiken.or.jp/construction/upload/20260524_co_second_a01.pdf) |
| 令和7年度 下期 | 2025-10-26 | [問題PDF](https://www.shiken.or.jp/construction/upload/20251026_co_second_q01.pdf) | [解答PDF](https://www.shiken.or.jp/construction/upload/20251026_co_second_a01.pdf) |
| 令和7年度 上期 | 2025-05-25 | [問題PDF](https://www.shiken.or.jp/construction/upload/20250525_co_second_q01.pdf) | [解答PDF](https://www.shiken.or.jp/construction/upload/20250525_co_second_a01.pdf) |
| 令和6年度 下期 | 2024-10-27 | [問題PDF](https://www.shiken.or.jp/construction/upload/20241027_co_second_q01.pdf) | [解答PDF](https://www.shiken.or.jp/construction/upload/20241027_co_second_a01.pdf) |

## 検証と成果物

実問題が必要な採点境界・誤答記録・試験永続化の3テストは、理由コメント付きで削除。既存のナビゲーション・お気に入り・翻訳・DB移行・図69枚のデコード検証を維持し、公式リンク・同梱禁止・学習記録・ACTION_VIEWのテストを追加しました。

- APK: `artifacts/denki2-release-1.0.0-debug.apk`（13,948,081 バイト）
- SHA256: `08c33381a77e6fa183003b9503fe4aeeac2cfff2731ca240a67381fa10712b1c`
- 単体テスト: 44件成功、failures=0 / errors=0 / skipped=0（API 26・35）
- APK内部監査: 過去問JSON・figures・PDFなし、INTERNET権限なし、識別子・バージョン一致
- 実行ログ: `artifacts/release-build.log` / `artifacts/release-verification.txt`
- 既存の資料・補助スクリプトのうち問題抽出や個人版テストに関するものは過去の開発資料です。公開版の検証は `scripts/validate.py` とGradleテストを使用してください。

自用版ディレクトリは読み取り・変更していません。既存の翻訳用補助スクリプトの固定パスも公開版へ変更しました。
