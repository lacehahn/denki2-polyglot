# 第二種電気工事士 — 公開版 1.0.0

このチェックアウトは **公開版** です。applicationId は `jp.denki2.release`（versionCode 1）で、自用版と共存できます。アプリ表示名は「第二種電気工事士」のままです。

過去問の本文・選択肢・正解・画像・PDF・OCR結果は同梱しません。電気技術者試験センターFAQ277について依頼時に提示された方針に沿い、過去問画面は公式サイトの問題PDF・解答PDFへのリンク5回分に置換しました。外部ブラウザ/PDFビューアで開くのみで、アプリは取得・キャッシュ・保存をせず、INTERNET権限もありません。

自作の知識ポイント132件、図69枚、中文・Tiếng Việt・हिन्दी翻訳、お気に入りを維持しています。問題依存の演習・模擬試験・復習は非表示です。ホームは学習済みポイント数、お気に入り数、直近の学習日を表示します。学習済みはポイントを開いた時点で記録します。Roomスキーマはv4のままです。

- [変更内容・削除容量・公式リンク一覧](docs/RELEASE_NOTES_1.0.0.md)
- [削除ファイル全件](docs/REMOVED_RELEASE_FILES.tsv)
- APK: `artifacts/denki2-release-1.0.0-debug.apk`（SHA256は同名 `.sha256`）
- 検証: `python3 scripts/validate.py` / `./gradlew --offline testDebugUnitTest assembleDebug`
- 教材同期: `python3 scripts/prepare_assets.py`（自作教材のみ。過去問がある場合は停止）

本アプリは一般財団法人電気技術者試験センターとは関係ありません。掲載している過去問題は、同センター公式サイトへのリンクです。

---

以下はコピー元1.0.6までの開発履歴です。過去問収録・個人利用・旧applicationId・旧バージョン・旧検証結果に関する記述は現在の公開版には適用されません。過去問取得・抽出用の旧補助スクリプトは公開版の作成・検証では使用しません。

# 第二種電気工事士 学習アプリ 1.0.5

個人学習用の Android アプリ。Kotlin + Jetpack Compose Material3 + Room、minSdk 26 / targetSdk 35、JDK 17。MOCI と同じ AGP 8.10.1、Kotlin 2.0.21、Compose BOM 2024.12.01、Room 2.7.1 を使用しています。アプリに INTERNET 権限はなく、データ・画像はすべて内蔵です。ストア公開・データ再配布は行いません。

## ビルド

```sh
export JAVA_HOME=/opt/homebrew/Cellar/openjdk@17/17.0.20.1/libexec/openjdk.jdk/Contents/Home
export ANDROID_HOME="$HOME/Library/Android/sdk"
export PATH="$JAVA_HOME/bin:$PATH"
./gradlew --offline assembleDebug testDebugUnitTest lintDebug
```

依存関係はこの環境のキャッシュから解決できます。別環境での初回ビルドには Android SDK 35 と依存関係の取得が必要です。その場合 `--offline` を外します。アプリの動作にはネットワークは不要です。

```sh
mkdir -p artifacts
cp app/build/outputs/apk/debug/app-debug.apk artifacts/denki2-1.0.2-debug.apk
shasum -a 256 artifacts/denki2-1.0.2-debug.apk > artifacts/denki2-1.0.2-debug.apk.sha256
adb install -r artifacts/denki2-1.0.2-debug.apk
```

成果物：`artifacts/denki2-1.0.2-debug.apk`（23,570,719 bytes / 22.48 MiB）、SHA256 は隣接する `.apk.sha256` を参照。

## 画面と使い方

- ホーム：学習・演習・過去問・間違いノート・お気に入り（件数付き）。直近 10 回の点数推移、誤答問題数・累計誤答回数。過去の結果も再表示できます。
- 学習：科目 → 章 → ポイント。本文・数式・タグを読み、「このポイントを演習」へ。詳細下部の固定バー「← 前へ / 通し番号・132 / 次へ →」で章・科目をまたいで移動できます。最初・最後の移動先がないボタンは無効（グレー表示）。ボタンは高さ 48dp 以上。上部には科目・章番号・章名を表示します。前後移動時は先頭へ戻り、演習から戻った場合は同じポイントのスクロール位置を保持します。
- 演習：1 問ずつ選択・即時採点。正解と関連ポイントを表示。ポイントへ戻れます。
- 過去問：8 回から選択、50 問 / 120 分。回答・変更は即座に Room に保存。前後移動可能。ホームへ戻ったりアプリを終了しても「試験を再開」できます。複数の試験は同時開始できません。期限到達時は自動採点し、アプリ終了中に期限を過ぎた場合は次回起動後に採点します。未回答は誤答扱い。
- 結果：100 点満点 / 60 点以上で合格。科目別正答率、各問の復習・出典。採点はトランザクション化し、二重採点で誤答数が増えません。
- 間違いノート：科目・年度で絞り込み、個別またはまとめて再演習。正解後も履歴として残します。
- About：著作権、個人学習用の明記、収録数、データの制限。

すべての設問・選択肢は画像が主表示。タップで全画面、ピンチで最大 12 倍、ドラッグで移動、リセット可能。共通資料はその資料を使う最初の問題で表示し、以降は参照ボタンで開きます。抽出テキストは折りたたみ補助表示です。出典ダイアログは `sources.json` の問題・正解の公式 URL を表示し、長押しでコピーできます。

## データと Room

元の `data/` は変更していません。実データは **7 科目 / 22 章 / 132 ポイント / 8 回 / 400 問 / 1,600 選択肢 / 2,024 画像 / 29 出典**（依頼文の 21 章とは異なります）。

`app/src/main/java/jp/denki2/Database.kt` に指定の 10 テーブルを実装しています：Subject、Chapter、Concept、Exam、Question、Choice、QuestionConcept、Attempt、AttemptAnswer、WrongAnswer。加えて Source（公式 URL）と ImportState（投入完了マーカー）の計 12 テーブルに、1.0.2 で favorites を追加した計 13 テーブル。Question には共通図参照・出典 ID・ページ・解説の列を追加しています。formulas / tags / contextFigures は JSON 配列文字列。親子参照に外部キーと索引、QuestionConcept・Choice・AttemptAnswer には複合主キーを設定しています。Room の生成スキーマは `app/schemas/jp.denki2.DenkiDatabase/2.json`（v1 も保持）。

初回起動時に IO スレッドで JSON・件数・全画像参照を検証し、1 トランザクションで投入します。画面に進捗を表示し、失敗時は理由と再試行ボタンを表示。完了マーカーも同時コミットするため、失敗時の部分投入は残らず、2 回目以降は投入をスキップします。画像は assets から直接読み込み、端末内へコピーしません。ユーザーの回答データはアプリ専用 Room DB に保存されます。

## データ更新と画像生成

元データの取得・検証手順は [data/README.md](data/README.md)、[コンテンツ計画](docs/CONTENT_PLAN.md)、[品質報告](docs/VALIDATION_REPORT.md) を参照してください。フェーズ 1 の検証：

```sh
.venv/bin/python scripts/validate.py
```

画像変換には `cwebp` と Pillow が必要です（例：`brew install webp`、任意の Python 仮想環境に `pip install Pillow==11.3.0`）。

```sh
python3 scripts/prepare_assets.py
```

5 個の JSON をそのまま assets/data に複製し、PNG は品質 80・長辺最大 1600px の WebP として assets/data/figures に生成します。元 JSON の PNG 参照は保持し、アプリが読み込み時に拡張子を WebP へ対応付けます。元画像 **65,469,766 bytes** → WebP **14,003,940 bytes**（約 78.6% 減）。変換一覧と元画像 SHA256 は `artifacts/image-conversion.json`。元 PDF・OCR 作業ファイル等は APK に含めません。

このバージョンのインポーターは固定の収録件数を検証します。将来データを更新する際は、件数・Importer のバージョン・テストを更新し、既存 DB に対する移行を実装してください。現状で assets のみ置き換えても投入済み DB は更新されません。開発中の再投入にはアプリデータ消去または再インストールを使います（学習履歴は失われます）。画像を削除した更新では生成先 assets/data/figures を削除してから再生成してください。

## 検証

`RepositoryTest` の 1.0.2 の結果は末尾を参照。1.0.1 時点では実 assets を読み込む Robolectric + in-memory Room テストです。API 26 / 35 の各 8 件、計 16 件が成功しています（既存 10 件を維持）。追加テストは巡回の両端、全章・科目の境界での前後移動、132 件すべての JSON 概念ツリー順との一致を検証します。章の取得結果を逆順にしても `order` で正しく並べます。件数・参照整合性・冪等性、58/60/100 点と未回答、間違いノートの累計、回答変更と再開用データ、二重採点の防止、トランザクションのロールバックを確認します。

実出力は `artifacts/build.log`、`artifacts/test-lint.log`、`artifacts/final-check.log`、`artifacts/data-validation.log` を参照。単体テスト XML / HTML は `app/build/test-results/testDebugUnitTest/` と `app/build/reports/tests/testDebugUnitTest/`。Lint レポートは `app/build/reports/lint-results-debug.html`（0 errors / 1 warning：MOCI と合わせた依存の更新通知）。エミュレーター API 35 では学習→演習→採点・出典、試験の回答保存→強制終了→再開→採点、間違いノートを確認しました（`artifacts/emulator-smoke.json`）。最終 APK で 7,201 秒前の開始時刻を持つ試験を DB に投入し、再起動時の自動採点・未回答 50 問の記録も確認しました（`artifacts/emulator-expiry.json`）。実際に 120 分間待機する試験は未実施です。

## 既知の制限・実機での確認

- 個別問題の `explanation` は全 400 問が null。正解と関連ポイントを表示し、個別解説未収録と明記しています。学習本文は独自解説・校閲待ち、ポイントへの紐付けは編集上の仮分類です。
- WebP は非可逆圧縮・縮小です。細い線・上付き数字・配線図の端子名を実機で原資料と照合してください。拡大しても原画像以上の解像度にはなりません。
- タイマーは永続化した開始時刻と端末時計から計算します。端末時計を手動変更すると残り時間が影響を受けます。OS 終了中の通知やバックグラウンドサービスはありません。
- 演習途中の画面位置はプロセス終了時にリセットされます。試験の回答と開始時刻、採点済み結果、誤答履歴は保持されます。試験再開時は最初の未回答問題へ移動します。
- 実機で小画面・大きい文字設定・横画面、ピンチとスクロール、バックキー、アプリ強制終了からの再開、120 分終了時の採点、連打、機内モードを確認してください。個人学習用 debug 署名 APK です。

## 1.0.1 の検証と巡回順

`ConceptNavigation` は `Subject` の Room 投入順 → 各科目の `Chapter.order` → 各章の `Concept` 投入順で一次元化します。既存スキーマに Concept.order はないため、既存 DAO の `ORDER BY rowid` を利用します。元 JSON の配列順との一致は全 132 件をテストで照合済み。DB バージョン・データ投入バージョンは維持し、既存履歴を保ったまま更新できます。

ビルド・単体テスト・Lint の実出力：`artifacts/1.0.1-build-test-lint.log`。テスト件数と APK 検証結果：`artifacts/1.0.1-verification.txt`。Lint は 0 errors / 1 warning（既存依存の更新通知）。APK の assets 全 2,029 エントリを 1.0.0 と SHA256 比較し、すべて一致しました。追加依存はなく INTERNET 権限もありません。

エミュレータでのナビゲーション検証は `scripts/check_navigation_emulator.py`、実出力は `artifacts/1.0.1-emulator-navigation.log` / `.json`、画面は `artifacts/1.0.1-navigation-*.png`。

API 35 エミュレータで先頭・末尾の無効化、2 / 132 への更新、章境界の往復、スクロール中のバー固定、演習からの位置復元、移動時のスクロールリセット、移動先の章への戻る操作を含む 12 項目が成功しました。

## 1.0.2 お気に入り

versionName 1.0.2 / versionCode 3。Room v1 → v2 は `MIGRATION_1_2` の `CREATE TABLE IF NOT EXISTS favorites` のみで移行します。`conceptId TEXT NOT NULL PRIMARY KEY` / `createdAt INTEGER NOT NULL` を保存。既存 12 テーブルのスキーマとデータ投入バージョンは変更せず、破壊的マイグレーションは使いません。端末内のみの保存で、新規依存・ネットワーク権限はありません。

詳細ヘッダー右上の ☆ / ★ で即時追加・解除し、再起動後も保存状態を表示します。ホームの5つ目の入口は「お気に入り　件数」。一覧は「科目名 › 章名 › ポイントタイトル」を保存が新しい順で表示し、行内 ★ で解除できます。空の案内文も表示。同一ミリ秒の連打でも後から保存したものが先になるよう、保存時刻を単調増加させています。

学習ツリーから開くと従来の全132件、お気に入りから開くと開いた時点のお気に入り一覧順をナビゲーション状態に保持し、詳細に渡します。前後移動は端で停止し、位置表示もその範囲内です。詳細で解除しても、開いた時点の巡回順・位置は詳細を閉じるまで維持します。一覧に戻って開き直すと最新の保存状態を使います。「このポイントを演習」から戻ると詳細の位置・スクロールと巡回範囲を維持します。

検証コマンド：`./gradlew --offline assembleDebug testDebugUnitTest lintDebug`。実出力は `artifacts/1.0.2-build-test-lint.log`。API 26 / 35 で各12件、計24件成功（既存16件 + 追加8件、失敗・エラー・スキップ0）。追加テストは追加/解除と件数、新しい順・再保存、一覧順の前後移動と両端、v1保存済みスキーマからの移行です。移行テストは全12既存テーブルの全行・全列（学習データ、誤答、試験履歴、回答、投入マーカーを含む）を移行前後で比較し、再投入が起きないことも確認します。Lint は0 errors / 1 warning（既存依存の更新通知）。APK assets 2,029 エントリは1.0.1とすべてSHA256一致。結果は `artifacts/1.0.2-verification.txt` と `artifacts/1.0.2-apk-permissions.txt`。

画面確認スクリプトは `scripts/check_favorites_emulator.py`。API 35 で13項目成功。実行結果は `artifacts/1.0.2-emulator-favorites.log` / `.json`、画面は `artifacts/1.0.2-favorites-*.png`。実機では既存1.0.1からの上書き更新と履歴維持、星の連打・アプリ再起動、お気に入り順の端での停止、演習からのスクロール復元、小画面・文字拡大・横画面を確認してください。


## 1.0.3 中文の折りたたみ表示

versionName 1.0.3 / versionCode 4。ローカル Qwen 生成の `data/concepts_zh.json` を同一内容の `assets/concepts_zh.json` として同梱します。既存の JSON・画像は変更しません。

Room v2 → v3 の `MIGRATION_2_3` は `CREATE TABLE IF NOT EXISTS concept_zh` のみです。`conceptId TEXT NOT NULL PRIMARY KEY` / `titleZh TEXT NOT NULL` / `bodyZh TEXT NOT NULL` を保存します。v1 → v2 → v3 の連続移行にも対応。既存の取り込みマーカー（ImportState id=1）は維持し、中文は id=2 の独立したマーカーと同一トランザクションで取り込みます。既存インストールへの更新時にも132件を追加し、次回以降の起動時は再投入しません。

学習ポイント詳細の日本語本文直下、数式・タグの前に「中文で表示 ▾」を配置。展開中は中国語タイトルと本文、その下に「日本語のみ ▴」を表示します。日本語は常時表示し、中文本文も同じ文字サイズ・28spの行高です。訳がないポイントではセクション全体を表示しません。画像ズーム・前後ナビ・お気に入り・演習ボタンの処理は変更していません。

初期状態は折りたたみ。アプリ共通の `zhExpanded` を切り替えるたびに保存し、次のポイント・アプリ再起動後にも引き継ぎます。**保存には SharedPreferences を使用**しています。既存プロジェクトに DataStore の依存がないため、「新規依存なし」を優先した実装です。DataStore 指定とは異なる点に注意してください。新規依存・INTERNET権限の追加はありません。

検証：`./gradlew --offline assembleDebug testDebugUnitTest lintDebug`。既存24件を含む32件成功（API 26 / 35 各16件、失敗・エラー・スキップ0）。中文132件の取り込み・冪等性・全ポイントとのID対応、有無判定、展開設定の初期値と保存を確認。v2保存済みスキーマから作った実DBの全13既存テーブルを全行・全列で比較し、試験回答・進捗・履歴・お気に入り・間違いノートの保持を確認。v1からの移行も維持しています。Lintは0 errors / 1 warning（既存の依存更新通知）。実出力は `artifacts/1.0.3-build-test-lint.log`。

APK：`artifacts/denki2-1.0.3-debug.apk`。SHA256・サイズ・既存assets比較結果は `artifacts/1.0.3-verification.txt`、チェックサムは同名 `.apk.sha256`。1.0.2 の既存assets 2,029件はすべてSHA256一致、新規assetsは中文JSONの1件のみです。

API 35 エミュレーターで8項目成功。詳細の中文ボタン、折りたたみ時の非表示、展開後のタイトルと本文、再タップでの非表示、次のポイントへの展開状態引き継ぎ、強制終了・再起動後の展開/折りたたみ両状態の保持を確認しました。スクリプトは `scripts/check_chinese_emulator.py`、実出力は `artifacts/1.0.3-emulator-chinese.log` / `.json`、画面は `artifacts/1.0.3-chinese-expanded.png` / `-collapsed.png`。


## 1.0.5 学習図の表示

versionName 1.0.5 / versionCode 6。`data/diagrams/manifest.json` の69件に対応するオリジナルPNGとmanifestを `assets/diagrams/` に同一内容で同梱します。確認用 `_preview.png` は含めません。data/ の原本、新規依存、Roomスキーマ、データ取り込みマーカーは変更していません。INTERNET権限はありません。

詳細は日本語タイトル → 章名 → 図（ある場合のみ）→ 日本語本文 → 数式 → タグ → 中文折りたたみの順です。科目名はタイトルの上に維持します。図は縦横比を保って本文領域の幅いっぱいに表示し、その下に「タップで拡大」。タップで既存の全画面ダイアログを開き、ピンチ（最大12倍）・ドラッグ・リセット・閉じるを利用できます。試験問題のWebP変換を学習PNGには適用しません。manifest未登録、ファイル欠落、デコード失敗時は図とヒントを表示しません。

図の読込状態を画面切替より上で保持し、演習から戻る際のスクロール位置復元を維持します。前後ナビ、お気に入り、中文設定のSharedPreferences永続化、演習ボタンは既存処理を使用します。

サイズ：図PNG69枚 4,599,693 bytes、manifest込み 4,610,792 bytes。assets全体 19,689,196 bytes。APK `artifacts/denki2-1.0.5-debug.apk` は28,233,866 bytes（26.93 MiB）、1.0.4比 +4,627,094 bytes。

検証：`./gradlew --offline assembleDebug testDebugUnitTest lintDebug` が成功。API26/35で既存32件 + 追加8件 = 40件、失敗・エラー・スキップ0。manifest69件、存在/不在IDのパス解決、69枚すべての存在とデコード・原寸、欠落/デコード不能時のnullを確認します。画像デコードはRobolectricのNative Graphicsモードで検証。Lintは0 errors / 1 warning（既存の依存更新通知）。既存の画像・JSONなど2030 assetsは1.0.4 APKとバイト一致、追加69 PNGとmanifestもdata原本と一致します。

実出力：`artifacts/1.0.5-build-test-lint.log`、`artifacts/1.0.5-verification.txt`。チェックサムは `artifacts/denki2-1.0.5-debug.apk.sha256`。エミュレーター検証は `scripts/check_diagrams_emulator.py`、実出力は `artifacts/1.0.5-emulator-diagrams.log` / `.json`。

API35エミュレーターで11項目成功：図なしの画像/ヒント非表示と本文保持、図ありの表示順・幅・ヒント、全画面ズーム、閉じる、ナビ位置、演習復帰時のスクロール位置、次ポイントでの先頭復帰と図表示、中文設定の再起動後の保持。画面は `artifacts/1.0.5-diagrams-{absent,visible,zoom}.png`。
