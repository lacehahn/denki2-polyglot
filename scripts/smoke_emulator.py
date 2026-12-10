"""UI smoke test on a fresh emulator install (adb server port/device via environment)."""
import json, os, re, subprocess, time, xml.etree.ElementTree as ET
from pathlib import Path
ADB=[os.path.expanduser('~/Library/Android/sdk/platform-tools/adb'),'-P',os.getenv('ADB_PORT','5038'),'-s',os.getenv('ADB_DEVICE','127.0.0.1:5555')]
OUT=Path('artifacts'); results=[]
def cmd(*args): return subprocess.check_output(ADB+list(args))
def dump():
    cmd('shell','uiautomator','dump','/sdcard/denki.xml')
    return ET.fromstring(cmd('shell','cat','/sdcard/denki.xml'))
def tap(text, partial=False):
    root=dump()
    nodes=[n for n in root.iter('node') if (text in n.get('text','') if partial else text==n.get('text'))]
    if not nodes: raise AssertionError(f'Missing {text}: '+str([n.get('text') for n in root.iter('node') if n.get('text')]))
    n=nodes[0]; x1,y1,x2,y2=map(int,re.findall(r'\d+',n.get('bounds')))
    cmd('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2));time.sleep(.4)
def swipe(): cmd('shell','input','swipe','540','1840','540','600','300');time.sleep(.4)
def back(): cmd('shell','input','keyevent','4');time.sleep(.4)
def screenshot(name): (OUT/f'{name}.png').write_bytes(cmd('exec-out','screencap','-p'))
def assert_text(text):
    root=dump(); assert any(text in n.get('text','') for n in root.iter('node')),text
    results.append(text);print('PASS',text,flush=True)

assert_text('今日の学び')
tap('学習　科目から学ぶ');tap('電気に関する基礎理論');tap('直流回路と抵抗');tap('オームの法則の基本')
assert_text('オームの法則の基本');screenshot('concept')
swipe();tap('このポイントを演習',True)
assert_text('公式問題の画像')
screenshot('practice-question')
# Scroll to the first choice; choose it, then grade at the bottom.
for _ in range(2): swipe()
root=dump()
# Find a visible selection action; scroll until one is visible.
for _ in range(6):
    if any(n.get('text')=='この選択肢を選ぶ' for n in root.iter('node')): break
    swipe();root=dump()
tap('この選択肢を選ぶ')
for _ in range(6):
    root=dump()
    if any(n.get('text')=='回答して採点' for n in root.iter('node')):break
    swipe()
tap('回答して採点');assert_text('個別解説は未収録');screenshot('practice-feedback')
tap('出典');assert_text('https://www.shiken.or.jp/');screenshot('source');tap('閉じる')
back();back();back();back();back()
tap('過去問　50 問・120 分');tap('2025年下期')
assert_text('残り時間');screenshot('exam-start')
for _ in range(2):swipe()
root=dump()
for _ in range(6):
    if any(n.get('text')=='この選択肢を選ぶ' for n in root.iter('node')):break
    swipe();root=dump()
tap('この選択肢を選ぶ')
# Force process death: answers and start time must survive.
cmd('shell','am','force-stop','jp.denki2.release');cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(1)
tap('試験を再開',True);assert_text('回答済 1 / 50');screenshot('exam-resumed')
for _ in range(12):
    root=dump()
    if any(n.get('text')=='採点する' for n in root.iter('node')):break
    swipe()
tap('採点する');tap('採点する');assert_text('採点結果');screenshot('exam-result')
back();tap('間違いノート',True);assert_text('正解しても記録は残ります');screenshot('wrong-notebook')
(OUT/'emulator-smoke.json').write_text(json.dumps({'passed':results},ensure_ascii=False,indent=2))
