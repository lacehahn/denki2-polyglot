"""テキスト層のない公式解答表のみを指定のローカルQwenでOCRする。"""
import base64,datetime,json,re,urllib.request
from pathlib import Path
import fitz
ROOT=Path(__file__).resolve().parents[1]
def main():
 for suffix in ['01','02']:
    sid='20231029_co_second_a'+suffix
    if (ROOT/'data/sources'/f'{sid}.ocr.json').exists(): continue
    p=ROOT/'data/sources'/f'{sid}.pdf';doc=fitz.open(p)
    png=doc[0].get_pixmap(matrix=fitz.Matrix(2,2)).tobytes('png')
    prompt='公式解答表をそのまま転記してください。解答の推論は禁止です。表は縦の列ごとに問題番号が並んでいます。1番から50番の順に並べ直して、JSONオブジェクトだけ返してください。形式: {"1":"ロ","2":"イ", ... ,"50":"ロ"}。値は必ずイ・ロ・ハ・ニのいずれか。読めなければnull。'
    payload=dict(model='qwen4-35b-a3b',messages=[dict(role='user',content=[dict(type='text',text=prompt),dict(type='image_url',image_url=dict(url='data:image/png;base64,'+base64.b64encode(png).decode()))])],temperature=0,max_tokens=2000,chat_template_kwargs={'enable_thinking':False},reasoning_effort='low')
    req=urllib.request.Request('http://127.0.0.1:8000/v1/chat/completions',json.dumps(payload).encode(),{'Content-Type':'application/json'})
    response=json.load(urllib.request.urlopen(req,timeout=180))
    raw=response['choices'][0]['message']['content'];a=json.loads(re.search(r'\{.*\}',raw,re.S)[0])
    (ROOT/'tmp/pdfs'/f'{sid}.raw.json').write_text(json.dumps(response,ensure_ascii=False,indent=2))
    print(a,flush=True)
    assert set(a)=={str(n) for n in range(1,51)} and all(x in 'イロハニ' for x in a.values())
    result=dict(source_id=sid,method='local-qwen-vision',endpoint='http://127.0.0.1:8000/v1/chat/completions',model=response['model'],created_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),answers=a,raw_response=response,visual_verified=False)
    (ROOT/'data/sources'/f'{sid}.ocr.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(sid,''.join(a[str(n)] for n in range(1,51)),flush=True)
if __name__=='__main__':main()
