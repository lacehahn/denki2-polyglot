# 学習ポイント図の進捗

更新：2026-12-10T10:10:01.198169+00:00

対象 69点／生成済み 69点／残り 0点。

選定：body 内で「図・回路・記号・接続・配線・接地・端子」のいずれか同一語が2回以上現れる点と優先度Aの和集合。clamp-meter は clamp、insulation-resistance は megger に対応。Bの例示だけでは追加せず、指定総数69点に合わせる。

今回生成：66点。既存スキップ：3点。

中断理由：なし

## 今回生成

`multi-basic`, `multi-four`, `multi-earth`, `multi-count`, `drawing-notes`, `drawing-route`, `drawing-material`, `drawing-tool`, `drawing-count`, `drawing-review`, `symbol-light`, `symbol-switch`, `symbol-route`, `symbol-machine`, `symbol-wire`, `polarity`, `voltage-measure`, `tester`, `clamp`, `megger`, `kirchhoff`, `switch-circuit`, `service`, `branch-basic`, `breaker-wire`, `outlet-rating`, `dedicated`, `motor`, `mccb`, `switch-outlet`, `iv`, `metal-conduit`, `connectors`, `boxes`, `crimper`, `meters`, `splice`, `sleeve-size`, `terminal`, `cord`, `waterproof`, `metal-work`, `plastic-work`, `flexible-work`, `duct-work`, `d-earth`, `c-earth`, `earth-wire`, `earth-omit`, `leak-protection`, `shock`, `visual`, `continuity`, `current-measure`, `sequence`, `megger-setup`, `megger-terminals`, `fault-location`, `earth-meter`, `earth-layout`, `earth-voltage`, `earth-result`, `phase-check`, `troubleshoot`, `minor-work`, `technical-earth`

## 生成済み

`multi-basic`, `multi-single`, `multi-three`, `multi-four`, `multi-earth`, `multi-count`, `drawing-notes`, `drawing-route`, `drawing-material`, `drawing-tool`, `drawing-count`, `drawing-review`, `symbol-light`, `symbol-switch`, `symbol-outlet`, `symbol-route`, `symbol-machine`, `symbol-wire`, `polarity`, `voltage-measure`, `tester`, `clamp`, `megger`, `kirchhoff`, `switch-circuit`, `service`, `branch-basic`, `breaker-wire`, `outlet-rating`, `dedicated`, `motor`, `mccb`, `switch-outlet`, `iv`, `metal-conduit`, `connectors`, `boxes`, `crimper`, `meters`, `splice`, `sleeve-size`, `terminal`, `cord`, `waterproof`, `metal-work`, `plastic-work`, `flexible-work`, `duct-work`, `d-earth`, `c-earth`, `earth-wire`, `earth-omit`, `leak-protection`, `shock`, `visual`, `continuity`, `current-measure`, `sequence`, `megger-setup`, `megger-terminals`, `fault-location`, `earth-meter`, `earth-layout`, `earth-voltage`, `earth-result`, `phase-check`, `troubleshoot`, `minor-work`, `technical-earth`

## 残り

なし

## 再開

`python3 scripts/diagrams/render.py --all`

`--only id1,id2` で限定、`--dry-run` で生成対象とスキップを表示。PNGが1KB超なら再生成せず、manifestが欠けていても実ファイルから復元する。PNG・manifest・進捗は1点ごとに保存。エラー後の次点は処理しない。

## 図の範囲・根拠

concepts.jsonの独自解説を模式図化。試験問題・figuresは参照していない。器具外形と実寸は省略し、線の接続・端子・傍記を優先。作業手順図は概念の整理であり、詳細な施工手順は省略する。

- [配線記号・線種の一次資料（Panasonic）](https://www2.panasonic.biz/jp/basics/electric/electricity/symbols/conduits-cables/)
- [4路の働き・端子群（Panasonic）](https://www2.panasonic.biz/jp/terasu/skill/dictionary/4wayswitch.html)
- その他の根拠・色・フォントは [DIAGRAM_STYLE.md](DIAGRAM_STYLE.md)。

## 検証結果

69点を一覧画像で目視確認し、線種・接地線の分離・計器接続・ラベル配置を補正。全PNGの幅1200px、RGB、白背景、manifestとの寸法一致を確認。承認済み3点は元の高さを維持。再実行で69点すべてがSKIPとなり、PNGのハッシュが変わらないことを確認。チェックポイント回帰テスト2件が合格（クォータ模擬エラー時の即時停止・途中保存・manifest復元・再開・dry-run無変更を含む）。元データ・figures・App・承認済みPNGの計9146ファイルのハッシュ不変を確認。画像生成APIは未使用のため、クォータ中断なし。
