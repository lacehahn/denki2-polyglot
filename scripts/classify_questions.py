# -*- coding: utf-8 -*-
"""本文に現れる論点を用いた編集上の分類。公式の科目別分類ではない。"""
import json,re
from pathlib import Path
R=Path(__file__).resolve().parents[1]
# より具体的な語を先に置く。正解の決定には一切使わない。
RULES=[
('hourei',['電気工事士法','電気工事士','電気用品安全法','電気事業法','免状','特定電気用品','電気用品'],['law-purpose']),
('kensa',['絶縁抵抗','絶縁抵抗計','接地抵抗計','測定','検査','導通試験','クランプ','検相器'],['sequence']),
('haiden',['許容電流','電流減少係数','電圧降下','単相3','単相 3','分岐回路','幹線','需要率','配線の電力損失'],['wire-size']),
('sekou',['工事方法','施工','接地工事','接続する場合','圧着接続','接続方法','施設する','施設した','配線工事','接地線'],['splice']),
('kiki',['写真','工具','材料','器具','電動機','配線用遮断器','漏電遮断器','照明','ランプ','変圧器'],['switch-outlet']),
('kiso-riron',['抵抗','電力','電力量','電流','周波数','力率','電圧','熱量'],['ohm-basic'])]
CONCEPT_RULES=[
(r'比熱|水の温度','specific-heat'),
(r'合成抵抗|抵抗.*並列','parallel'),
(r'抵抗率|軟銅線|直径','wire-resistance'),
(r'熱量|接触抵抗','joule'),
(r'電力量','energy'),
(r'力率','power-factor'),
(r'三相.*電流|三相.*消費電力','three-phase'),
(r'電力損失','loss'),
(r'電圧降下','voltage-drop'),
(r'単相\s*3|中性線','neutral'),
(r'電流減少係数','derating'),
(r'許容電流','ampacity'),
(r'分岐回路','breaker-wire'),
(r'幹線','motor-feeder'),
(r'需要率','demand'),
(r'接地抵抗計','earth-meter'),
(r'絶縁抵抗計','megger'),
(r'絶縁抵抗.*値|絶縁抵抗.*以上','insulation-limit'),
(r'絶縁抵抗','megger-setup'),
(r'クランプ','clamp'),
(r'検相','phase-check'),
(r'測定|検査','sequence'),
(r'電気用品|PSE','pse-mark'),
(r'免状','license-duty'),
(r'電気工事士|電気工事士法','second-scope'),
(r'電気事業法|一般用電気工作物','work-category'),
(r'低圧.*高圧|高圧.*低圧','voltage-class'),
(r'D種|接地工事','d-earth'),
(r'接地線','earth-wire'),
(r'リングスリーブ|圧着','sleeve-size'),
(r'差込形コネクタ','connectors'),
(r'金属管工事','metal-work'),
(r'合成樹脂管工事|PF管.*工事','plastic-work'),
(r'ケーブル工事','cable-work'),
(r'電動機','motor'),
(r'変圧器','transformer'),
(r'漏電遮断器','elcb'),
(r'配線用遮断器','mccb'),
(r'照明|ランプ','lighting'),
(r'工具','drawing-tool'),
(r'材料','drawing-material'),
(r'コンセント','symbol-outlet'),
(r'3路|4路|スイッチ|点滅器','symbol-switch'),
(r'電線.*本数|心線数','multi-count'),
(r'図記号','symbol-machine')]
def main():
 data=json.loads((R/'data/questions.json').read_text());tree=json.loads((R/'data/concepts.json').read_text())
 owner={c['id']:s['id'] for s in tree['subjects'] for ch in s['chapters'] for c in ch['concepts']}
 for q in data['questions']:
    t=q['stem'];n=q['number']
    # 対象8回の設問群を読んだ上で設定した主科目。分野横断の関連概念は別途付与。
    subject=('kiso-riron' if n<=5 else 'haiden' if n<=10 else 'kiki' if n<=18 else 'sekou' if n<=23 else 'kensa' if n<=27 else 'hourei' if n<=30 else 'haisen-zu')
    default=(['drawing-route'] if n>=31 else ['ohm-basic'] if n<=5 else ['wire-size'] if n<=10 else [] if n<=18 else ['splice'] if n<=23 else ['sequence'] if n<=27 else ['technical-safety'])
    links=[]
    for pattern,cid in CONCEPT_RULES:
      if re.search(pattern,t) and cid in owner:
        if cid not in links:links.append(cid)
    # 主科目と関連ポイントの科目は一致しなくてもよい（分野横断問題）。
    q['subject']=subject;q['concept_ids']=links[:4] or default
    q['classification_method']='編集分類（設問群を確認した主科目。関連ポイントは本文の論点語による仮紐付け）'
 (R/'data/questions.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
