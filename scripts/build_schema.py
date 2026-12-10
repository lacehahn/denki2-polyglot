"""各成果物を判別するJSON Schemaを生成。"""
import json
from pathlib import Path
R=Path(__file__).resolve().parents[1]
S={'type':'string','minLength':1}; ID={'type':'string','pattern':'^[a-z0-9][a-z0-9-]*$'}
def arr(item,minn=0,maxn=None):
 x={'type':'array','items':item,'minItems':minn}
 if maxn is not None:x['maxItems']=maxn
 return x
def obj(properties,required=None):return dict(type='object',properties=properties,required=list(properties) if required is None else required,additionalProperties=False)
def ref(name):return {'$ref':'#/$defs/'+name}
def nullable(t):return {'anyOf':[t,{'type':'null'}]}
def main():
 d={}
 d['concept']=obj(dict(id=ID,title=S,body={'type':'string','minLength':150,'maxLength':400},formulas=arr(S),tags=arr(S,1),source_ids=arr(S,1),authorship={'const':'独自解説'},review_status={'enum':['draft','reviewed']}))
 d['chapter']=obj(dict(id=ID,name=S,concepts=arr(ref('concept'),3,8)))
 d['subject']=obj(dict(id=ID,name=S,chapters=arr(ref('chapter'),3,6)))
 d['concepts']=obj(dict(subjects=arr(ref('subject'),7,7)))
 q=dict(id=ID,exam_id=ID,year={'type':'integer','minimum':2000},session={'enum':['上期','下期']},variant=nullable({'enum':['午前','午後']}),number={'type':'integer','minimum':1,'maximum':50},subject=ID,concept_ids=arr(ID),stem=S,figure=nullable(S),choices=arr(S,4,4),choice_figures=arr(nullable(S),4,4),context_figures=arr(S),answer={'type':'integer','minimum':0,'maximum':3},answer_label={'enum':list('イロハニ')},explanation=nullable(S),source_id=S,answer_source_id=S,source_page={'type':'integer','minimum':1},answer_source_page={'type':'integer','minimum':1},source_bbox=arr({'type':'number'},4,4),text_quality=S,attribution=S,modification_note=S,classification_method=S)
 d['question']=obj(q);d['questions']=obj(dict(questions=arr(ref('question'),1)))
 d['exam']=obj(dict(id=ID,year={'type':'integer'},session={'enum':['上期','下期']},variant=nullable({'enum':['午前','午後']}),question_count={'const':50},time_limit_seconds={'const':7200},points_per_question={'const':2},pass_score={'const':60},question_source_id=S,answer_source_id=S,source_url={'type':'string','format':'uri'}))
 d['exams']=obj(dict(exams=arr(ref('exam'),1)))
 sp=dict(id=S,url={'type':'string','format':'uri'},retrieved_at={'type':'string','format':'date-time'},sha256={'type':'string','pattern':'^[0-9a-f]{64}$'},local_path=S,media_type=S,extraction_method=S,kind={'enum':['index','question','answer','guide','reference']},title=S,pages=nullable({'type':'integer'}),text_characters={'type':'integer'},pypdf_text_path=S,pypdf_text_sha256={'type':'string','pattern':'^[0-9a-f]{64}$'},pdf_type=S,ocr_result_path=S,ocr_result_sha256={'type':'string','pattern':'^[0-9a-f]{64}$'})
 d['source']=obj(sp,['id','url','retrieved_at','sha256','local_path','media_type','extraction_method','kind','title'])
 d['sources']=obj(dict(sources=arr(ref('source'),1),public_inventory=arr(obj(dict(title=S,url=S,format={'const':'PDF'},index_source_id=S)))))
 d['stats']={'type':'object','required':['concept_count','question_count','by_subject','by_year','by_exam','extraction'],'properties':{'concept_count':{'type':'integer','minimum':120},'question_count':{'type':'integer'},'by_subject':{'type':'array'},'by_year':{'type':'object'},'by_exam':{'type':'array'},'extraction':{'type':'object'}},'additionalProperties':True}
 d['manifest']=obj(dict(assets={'type':'object','additionalProperties':obj(dict(source_id=S,page={'type':'integer','minimum':1},bbox=arr({'type':'number'},4,4),sha256={'type':'string','pattern':'^[0-9a-f]{64}$'}))}))
 d['ui']=obj(dict(locale={'const':'ja-JP'},personal_use_notice=S,source_notice=S,labels={'type':'object','additionalProperties':S}))
 schema={'$schema':'https://json-schema.org/draft/2020-12/schema','title':'第二種電気工事士 学習データ','description':'ファイル単位でoneOfを適用。個別検証は$defs/concepts等を参照する。','oneOf':[ref(n) for n in ['concepts','questions','exams','sources','stats','ui','manifest']],'$defs':d}
 (R/'data/schema.json').write_text(json.dumps(schema,ensure_ascii=False,indent=2)+'\n')
 (R/'data/ui_ja.json').write_text(json.dumps(dict(locale='ja-JP',personal_use_notice='個人学習用。データ・図版の再配布、ストア公開はしません。',source_notice='試験問題の出典：一般財団法人電気技術者試験センター。各問に年度・期・試験区分を表示します。',labels=dict(learn='学習',practice='演習',past_exams='過去問',wrong_answers='間違いノート',grade='採点する',source='出典',personal_use='個人学習用',next='次の問題',finish='演習を終了',remaining='残り時間',result='採点結果',review='復習する',explanation='解説',original='公式問題の画像')),ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
