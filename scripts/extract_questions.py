"""公式問題を表の罫線と番号で分割。正解は公式解答PDFからのみ取得。"""
import json,re,hashlib
from collections import Counter
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parents[1]
LABELS='イロハニ'
ASSETS={}
def spans(page):
    return [s for b in page.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans']]
def crop(page,rect,path):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True)
    page.get_pixmap(matrix=fitz.Matrix(2,2),clip=rect,alpha=False).save(p)
    ASSETS[path]=dict(source_id=Path(page.parent.name).stem,page=page.number+1,bbox=list(rect),sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    return path

def text(page,rect):
    # 座標範囲内のテキスト。図形化された数式は画像側に保存する。
    t=page.get_text('text',clip=rect,sort=True)
    return re.sub(r'[\x00-\x08\x0b-\x1f]','',t).strip()

def answers(path):
    d=fitz.open(path);t='\n'.join(p.get_text() for p in d)
    if not t.strip():
        o=json.loads(path.with_suffix('.ocr.json').read_text())
        assert o['visual_verified'], '画像解答表は目視照合が必要'
        return {int(n):LABELS.index(c) for n,c in o['answers'].items()}
    pairs=re.findall(r'(?m)^\s*(\d{1,2})\s*\n\s*([イロハニ])\s*$',t)
    a={int(n):LABELS.index(c) for n,c in pairs}
    assert len(pairs)==50 and set(a)==set(range(1,51)),(path,len(pairs))
    return a

def main():
    sources=json.loads((ROOT/'data/sources.json').read_text());questions=[];exams=[]
    for src in sources['sources']:
        if src['kind']!='question':continue
        sid=src['id']; date=sid[:8];year=int(date[:4]); session='上期' if int(date[4:6])<7 else '下期'
        variant=('午前' if sid.endswith('01') else '午後') if year==2023 else None
        eid=f'{year}-'+('h1' if session=='上期' else 'h2')+('-am' if variant=='午前' else '-pm' if variant else '')
        aid=sid.replace('_q','_a');ans=answers(ROOT/'data/sources'/f'{aid}.pdf')
        d=fitz.open(ROOT/src['local_path']);found={}; group=[]
        for pi,page in enumerate(d):
            if pi<4 or pi>12:continue
            ss=spans(page)
            candidates=[s for s in ss if 60<s['bbox'][0]<92 and s['bbox'][1]<960 and re.fullmatch(r'[0-9]{1,2}',s['text'].strip()) and 1<=int(s['text'])<=50 and 'Century' in s['font']]
            if not candidates: continue
            anchor=Counter(round(s['bbox'][0],1) for s in candidates).most_common(1)[0][0]
            candidates=[s for s in candidates if abs(s['bbox'][0]-anchor)<2]
            for s in candidates:
                n=int(s['text']);
                assert n not in found,(eid,n)
                found[n]=(pi,s)
        assert set(found)==set(range(1,51)),(eid,sorted(set(range(1,51))-set(found)))
        # 共通注意事項と共通配線図を、設問と独立に保存する。
        p31=d[found[31][0]]
        header_y=found[31][1]['bbox'][1]-20
        notes=crop(p31,fitz.Rect(45,35,705,header_y),f'data/figures/{eid}/drawing-notes.png')
        drawing=crop(d[14],fitz.Rect(40,30,700,990),f'data/figures/{eid}/drawing.png')
        general=crop(d[4],fitz.Rect(55,35,675,120),f'data/figures/{eid}/general-notes.png')
        for n in range(1,51):
            pi,s=found[n];p=d[pi]; y=s['bbox'][1]
            borders=[]
            for dr in p.get_drawings():
                r=dr['rect']
                if r.width>15 and r.height<=2 and r.x0<=s['bbox'][0]+2 and r.x1>=s['bbox'][2]-2:
                    borders.append((r.y0+r.y1)/2)
            top=max(z for z in borders if z<y)
            assert any(z>s['bbox'][3] for z in borders),(eid,n,pi,s['bbox'],borders)
            bottom=min(z for z in borders if z>s['bbox'][3])
            assert 20<bottom-top<600,(eid,n,top,bottom)
            rect=fitz.Rect(55,top,705,bottom)
            # 選択肢の「イ・ロ・ハ・ニ」は文字として保持されている。
            ss=spans(p);labels={}
            for sp in ss:
                st=sp['text'];r=fitz.Rect(sp['bbox'])
                if r.x0>180 and r.y0>=top and r.y1<=bottom:
                    m=re.match(r'^([イロハニ])(?:[．.\s]|$)',st)
                    if m and m[1] not in labels: labels[m[1]]=r
            assert len(labels)==4,(eid,n,labels)
            split=min(r.x0 for r in labels.values())-3
            qid=f'{eid}-{n:02}'
            figure=crop(p,rect,f'data/figures/{eid}/{n:02}.png')
            stem=text(p,fitz.Rect(s['bbox'][2]+3,top,split,bottom))
            cf=[];choices=[]
            for i,label in enumerate(LABELS):
                r=labels[label]; same=[z for z in labels.values() if abs(z.y0-r.y0)<15 and z.x0>r.x0+15]
                right=min(z.x0 for z in same)-2 if same else 700
                below=[z.y0 for z in labels.values() if z.y0>r.y0+15]
                end=min(below)-2 if below else bottom-1
                cr=fitz.Rect(r.x0-1,top+1 if not any(z.y0<r.y0-15 for z in labels.values()) else r.y0-3,right,end)
                path=crop(p,cr,f'data/figures/{eid}/{n:02}-{i}.png');cf.append(path)
                choices.append(text(p,cr) or label+'．')
            questions.append(dict(id=qid,exam_id=eid,year=year,session=session,variant=variant,number=n,subject=None,concept_ids=[],stem=stem,figure=figure,choices=choices,choice_figures=cf,context_figures=[notes,drawing] if n>=31 else [general],answer=ans[n],answer_label=LABELS[ans[n]],explanation=None,source_id=sid,answer_source_id=aid,source_page=pi+1,answer_source_page=1,source_bbox=list(rect),text_quality='参考抽出（図形文字・数式は原画像を参照）',attribution='出典：'+src['title'],modification_note='原画像は切り出し・拡大のみ。テキストはPDF抽出の改行・空白を含み、図形文字や数式を完全には再現しない。'))
        exams.append(dict(id=eid,year=year,session=session,variant=variant,question_count=50,time_limit_seconds=7200,points_per_question=2,pass_score=60,question_source_id=sid,answer_source_id=aid,source_url=src['url']))
        print(eid,50)
    (ROOT/'data/figures/manifest.json').write_text(json.dumps({'assets':ASSETS},ensure_ascii=False,indent=2)+'\n')
    (ROOT/'data/questions.json').write_text(json.dumps(dict(questions=questions),ensure_ascii=False,indent=2)+'\n')
    (ROOT/'data/exams.json').write_text(json.dumps(dict(exams=exams),ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
