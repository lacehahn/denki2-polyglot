"""公式公開資料を取得。既存ファイルは再取得せずハッシュを再計算する。"""
import datetime, hashlib, json, re, urllib.request
from pathlib import Path
from urllib.parse import urljoin
ROOT=Path(__file__).resolve().parents[1]
BASE='https://www.shiken.or.jp'
def get(url,path):
    p=ROOT/path
    if not p.exists():
        p.parent.mkdir(parents=True,exist_ok=True)
        with urllib.request.urlopen(url,timeout=60) as r: p.write_bytes(r.read())
    return p

def main():
    import fitz
    old=json.loads((ROOT/'data/sources.json').read_text())['sources'] if (ROOT/'data/sources.json').exists() else []
    prior={s['id']:s for s in old}; sources=[]; inventory=[]
    def record(sid,url,path,kind,title):
        p=get(url,path); ispdf=path.endswith('.pdf')
        text=''; pages=None
        if ispdf:
            d=fitz.open(p); text='\n'.join(x.get_text() for x in d); pages=len(d)
            (ROOT/path.replace('.pdf','.txt')).write_text(text)
        entry=dict(id=sid,url=url,retrieved_at=prior.get(sid,{}).get('retrieved_at',datetime.datetime.now(datetime.timezone.utc).isoformat()),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),local_path=path,media_type='application/pdf' if ispdf else 'text/html',extraction_method='pymupdf-text-and-coordinates' if ispdf and len(text)>100 else 'html-index',kind=kind,title=title,pages=pages,text_characters=len(text))
        sources.append(entry); return p
    for i in range(1,8):
        url=BASE+'/construction/second/qa/'+('' if i==1 else f'index_{i}.html')
        p=record(f'official-index-{i}',url,f'data/sources/index-{i}.html','index',f'公式過去問一覧 {i}')
        s=p.read_bytes().decode('utf-8')
        for href,title in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>',s,re.S):
            title=re.sub('<.*?>','',title).strip()
            if '.pdf' not in href or '技能' in title or not re.search('学科|筆記',title): continue
            url=urljoin(BASE,href); role='answer' if re.search(r'_a\d|kaitou|answer',href,re.I) else 'question'
            inventory.append(dict(title=title,url=url,format='PDF',index_source_id=f'official-index-{i}'))
            if any(f'令和{y}年度' in title for y in [5,6,7]):
                filename=href.split('/')[-1]; sid=filename[:-4]
                record(sid,url,'data/sources/'+filename,role,title)
    record('official-guide-2026-h2',BASE+'/construction/upload/r8kmousikomiannai2.pdf','data/sources/guide-2026-h2.pdf','guide','令和8年度下期受験案内')
    (ROOT/'data/sources.json').write_text(json.dumps({'sources':sources,'public_inventory':inventory},ensure_ascii=False,indent=2)+'\n')
    print('sources',len(sources),'inventory links',len(inventory))
if __name__=='__main__': main()
