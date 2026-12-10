"""解説の根拠資料とPDFのpypdf抽出結果を出典台帳に追加する。"""
import datetime,hashlib,json,urllib.request
from pathlib import Path
from pypdf import PdfReader
ROOT=Path(__file__).resolve().parents[1]
def main():
 data=json.loads((ROOT/'data/sources.json').read_text());items={s['id']:s for s in data['sources']}
 extra=[('official-department','https://www.shiken.or.jp/construction/second/department/','第二種電気工事士の学科試験のポイント','html'),('official-qualification','https://www.shiken.or.jp/shiken/qualification/','電気工作物の概要','html'),('law-denki-koujishi','https://laws.e-gov.go.jp/api/1/lawdata/335AC0000000139','電気工事士法','xml'),('law-denki-shourei','https://laws.e-gov.go.jp/api/1/lawdata/409M50000400052','電気設備に関する技術基準を定める省令','xml'),('law-pse','https://laws.e-gov.go.jp/api/1/lawdata/336AC0000000234','電気用品安全法','xml')]
 for sid,url,title,ext in extra:
    path=f'data/sources/{sid}.{ext}';p=ROOT/path
    if not p.exists():
        with urllib.request.urlopen(url,timeout=60) as r:p.write_bytes(r.read())
    items[sid]=dict(id=sid,url=url,title=title,kind='reference',retrieved_at=items.get(sid,{}).get('retrieved_at',datetime.datetime.now(datetime.timezone.utc).isoformat()),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),local_path=path,media_type={'pdf':'application/pdf','xml':'application/xml','html':'text/html'}[ext],extraction_method={'pdf':'pypdf','xml':'xml-lawtext','html':'html'}[ext])
 for s in items.values():
    if s['media_type']=='application/pdf':
        path=ROOT/s['local_path'];d=PdfReader(path);t='\n'.join(p.extract_text() or '' for p in d.pages)
        out=path.with_suffix('.pypdf.txt');out.write_text(t)
        s['pypdf_text_path']=str(out.relative_to(ROOT));s['pypdf_text_sha256']=hashlib.sha256(out.read_bytes()).hexdigest();s['text_characters']=len(t);s['pages']=len(d.pages)
        if len(t)<100:
            s['extraction_method']='local-qwen-vision + visual-verification'
            s['ocr_result_path']=str(path.with_suffix('.ocr.json').relative_to(ROOT));s['ocr_result_sha256']=hashlib.sha256((ROOT/s['ocr_result_path']).read_bytes()).hexdigest();s['pdf_type']='画像PDF'
        else:
            s['extraction_method']='pypdf-text + pymupdf-coordinate-crops';s['pdf_type']='テキストPDF（図形文字を含む）'
 data['sources']=list(items.values());(ROOT/'data/sources.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n');print('出典',len(items))
if __name__=='__main__':main()
