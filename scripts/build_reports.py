# -*- coding: utf-8 -*-
"""現在のJSONから日本語の一覧・検証報告を生成する。"""
import collections,datetime,json,subprocess,sys
from pathlib import Path
R=Path(__file__).resolve().parents[1]
def load(n):return json.loads((R/'data'/n).read_text())
def main():
 st=load('stats.json');ss=load('sources.json');sources=ss['sources'];byurl={s['url']:s for s in sources}
 groups=collections.defaultdict(list)
 for x in ss['public_inventory']:groups[x['title']].append(x['url'])
 lines=['# 公式公開過去問の索引','', '確認日: 2026-12-10。公式HTML一覧1～7を取得し、学科・筆記試験のPDFリンクを列挙した。技能試験は除外。2009～2026年の掲載を確認。HTMLは索引で、問題・解答の公開形式はPDF。公開リンクの存在と、PDFの実取得・文字層確認は区別する。','', '|試験回|公式PDF|取得・文字層確認|','|---|---|---|']
 for title,urls in groups.items():
  links=[];states=[]
  for u in urls:
   role='解答' if '_a' in u else '問題';links.append(f'[{role}]({u})')
   if u in byurl:states.append(role+'：'+byurl[u].get('pdf_type','確認済み'))
  lines.append('|'+title+'|'+' / '.join(links)+'|'+('、'.join(states) if states else '今回は未取得。テキスト/スキャンの別は未判定')+'|')
 lines+=['','対象の2023～2025年は8回すべて取得済みで、入手不可の回はない。2023年の上期・下期には午前/午後の別があり、2024・2025年は上期/下期各1回。2026年以前・以後の追加収集はこのデータセットの対象外とする。','', '全取得物のUTC日時・SHA-256・ローカルパス・抽出手法は `data/sources.json`、索引HTMLは `data/sources/index-*.html` に保存している。未取得の古い年度を「入手不可」とは扱っていない。']
 (R/'docs/SOURCE_INVENTORY.md').write_text('\n'.join(lines)+'\n')
 result=subprocess.run([sys.executable,str(R/'scripts/validate.py')],capture_output=True,text=True)
 assert result.returncode==0,result.stdout+result.stderr
 (R/'docs/VALIDATION_REPORT.md').write_text('# 品質・検証結果\n\n確認日: 2026-12-10。検証コマンド `python3 scripts/validate.py` は終了コード0。JSON Schema、ID参照、4選択肢、正解範囲、全8回の設問1～50、公式正解との一致、全取得ファイルと全画像のSHA-256を確認。answer=9と実在しないconcept_idを入れたメモリ上の異常データはそれぞれ検出した（保存データは変更していない）。\n\n```text\n'+result.stdout+'```\n\n## 成功率の意味\n\n- 設問画像と公式正解の組合せ: 400/400（100％）。\n- 問題PDF: 8/8がテキスト層あり。公式解答PDF: 6/8がテキスト、2/8が画像のみ。\n- 画像解答2件はローカルQwen visionでOCR後、全100セルを原画像と目視照合した。\n- 数式・図形文字まで完全に校正したテキストの件数: 0。400/400の取得率を「完全テキスト化100％」という意味では使わない。\n- 切出境界と選択肢4記号は全問で機械確認し、数式、写真、表、配線図の代表例を画像で点検した。全2024画像の逐枚目視検査は未実施。\n\n## 未完了の品質作業\n\n- 独自解説132件の専門校閲（全件draft）。科目と範囲は公式照合済みだが、学習細目の完全網羅を保証しない。\n- 全400問の本文・選択肢テキストを原画像と照合し、図内文字を分離、数式・単位・英数字の欠落を補う。現在は画像を正本として表示する必要がある。\n- 仮紐付けは'+str(st['extraction']['mapped_questions'])+'問。未紐付け'+str(st['extraction']['unmapped_questions'])+'問。紐付いた概念は'+str(st['extraction']['mapped_concept_count'])+'/132件で、全ポイントに演習があるわけではない。誤った関連を避けるため画像依存の設問を無理に補完していない。\n- 過去問の独自解説は全400件null（依頼で許容された範囲）。\n\n画像中心の学習・通し演習・採点・間違い記録の実装を開始できる。テキスト中心の表示、アクセシビリティ、全ポイントに対応する演習、解説付きの復習を仕上げるには上記の補充が必要。Androidコードは作成していない。\n')
 plan=(R/'docs/CONTENT_PLAN.md').read_text();marker='\n## 収集・制作結果（実測）'
 plan=plan.split(marker)[0]
 extra=[marker,'','公式の[学科試験のポイント](https://www.shiken.or.jp/construction/second/department/)でも120分・50問を確認した。2023年度から名称が「学科試験」となり、CBT方式が導入されている。合格点60点、各問2点は受験案内と公式問題用紙を照合した。','', '7科目・22章・132ポイント、本文182～211字。2023～2025年の8回・400問を取得。基礎理論は4章、他の科目は各3章、各章のポイント数6。各問に4選択肢画像と公式正解を保持する。','', '|年度|回|問題数|問題PDF|解答PDF|','|---|---|---:|---|---|']
 for e in sorted(load('exams.json')['exams'],key=lambda x:x['id']):
  q=next(s for s in sources if s['id']==e['question_source_id']);a=next(s for s in sources if s['id']==e['answer_source_id'])
  extra.append(f"|{e['year']}|{e['session']}{e['variant'] or ''}|50|[テキストPDF]({q['url']})|[{a['pdf_type']}]({a['url']})|")
 extra+=['','スキャンPDFは2023年下期の公式解答2件のみ。指定のローカルQwen visionを使用し、全100セルの原画像照合後に取り込んだ。8問題PDFはpypdfによる文字抽出とPyMuPDFによる座標分割・画像化を併用した。','', '取得した設問と公式正解の対応は400/400（100％）。これは完全な原文テキストの校正率ではない。文字抽出には図形文字の欠落や図内文字の混入があるため、画像を正本とする。完全な本文・選択肢転記は未完了として明示する。','', f"関連ポイントの仮紐付けは{st['extraction']['mapped_questions']}問、未紐付けは{st['extraction']['unmapped_questions']}問。詳細は[品質・検証結果](VALIDATION_REPORT.md)とstats.jsonを参照。全132ポイントに対応する演習問題が揃っているわけではない。",'', '公式一覧1～7で2009～2026年の公開リンクを確認した。対象外PDFの文字層は未調査として[公式公開資料一覧](SOURCE_INVENTORY.md)に区別した。対象8回に入手不可はない。','', '独自解説の根拠資料には受験案内・公式学科案内、法令分野にはe-Govの電気工事士法、電気用品安全法、電気設備に関する技術基準を定める省令を収集した。受験案内は科目範囲の根拠であり、独自解説の全文をそこから抽出したという意味ではない。全件の専門校閲は今後の作業。','', '|データ|バイト数|','|---|---:|']
 for p in sorted((R/'data').glob('*.json')):extra.append(f'|{p.name}|{p.stat().st_size:,}|')
 for name in ['figures','sources']:
  files=[p for p in (R/'data'/name).rglob('*') if p.is_file()];extra.append(f'|{name}/（{len(files)}ファイル）|{sum(p.stat().st_size for p in files):,}|')
 extra+=['','再配布・ストア公開はしない。フェーズ2では各問のattributionと出典URL、個人学習用表示を表示する。資料の版を保持し、現行の解説を加えても公式の原文・公式正解を上書きしない。']
 (R/'docs/CONTENT_PLAN.md').write_text(plan+'\n'.join(extra)+'\n')
 print('公式索引',len(groups),'試験回 / 報告書を更新')
if __name__=='__main__':main()
