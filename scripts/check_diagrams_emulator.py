"""1.0.5 diagram smoke, preserving app data on the selected emulator."""
import json, os, re, subprocess, time, xml.etree.ElementTree as ET
from pathlib import Path
ADB=[os.path.expanduser('~/Library/Android/sdk/platform-tools/adb'),'-s',os.getenv('ADB_DEVICE','emulator-5554')]
OUT=Path('artifacts'); passed=[]
def cmd(*args): return subprocess.check_output(ADB+list(args),stderr=subprocess.STDOUT)
def dump():
    for attempt in range(4):
        try:
            cmd('shell','uiautomator','dump','/sdcard/denki-diagrams.xml');break
        except subprocess.CalledProcessError:
            if attempt==3: raise
            time.sleep(.7)
    return ET.fromstring(cmd('shell','cat','/sdcard/denki-diagrams.xml'))
def nodes(text,attr='text'): return [n for n in dump().iter('node') if text in n.get(attr,'')]
def tap_node(n):
    a,b,c,d=map(int,re.findall(r'\d+',n.get('bounds')))
    cmd('shell','input','tap',str((a+c)//2),str((b+d)//2));time.sleep(.4)
def tap(text):
    matches=nodes(text);assert matches,text;tap_node(matches[0])
def find(text):
    for _ in range(10):
        if nodes(text): return nodes(text)[0]
        cmd('shell','input','swipe','540','900','540','400','250');time.sleep(.3)
    raise AssertionError(text)
def check(label,condition=True):
    assert condition,label
    passed.append(label);print('PASS',label,flush=True)
def screenshot(name): (OUT/f'1.0.5-diagrams-{name}.png').write_bytes(cmd('exec-out','screencap','-p'))
def restart():
    cmd('shell','am','force-stop','jp.denki2.release');cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(2)
def first():
    tap('学習　科目から学ぶ');tap('電気に関する基礎理論');tap('直流回路と抵抗');tap('オームの法則の基本')
cmd('wait-for-device')
for _ in range(60):
    if cmd('shell','getprop','sys.boot_completed').strip()==b'1': break
    time.sleep(1)
print(cmd('install','-r','artifacts/denki2-1.0.5-debug.apk').decode(),flush=True)
restart();first()
check('Point without diagram has no image or hint',not nodes('学習図を拡大','content-desc') and not nodes('タップで拡大'))
check('Point without diagram retains Japanese body',bool(nodes('電圧')))
screenshot('absent')
for _ in range(4): tap('次へ →')
check('Diagram point retains navigation counter',bool(nodes('5 / 132')))
image=nodes('学習図を拡大','content-desc')[0]
chapter=nodes('第1章')[0]
title=nodes('接続点の電流と閉回路の電圧')[0]
bounds=lambda n: list(map(int,re.findall(r'\d+',n.get('bounds'))))
check('Order is title then chapter then diagram',bounds(title)[1]<bounds(chapter)[1]<bounds(image)[1])
a,b,c,d=bounds(image)
check('Diagram fills content width',a<=70 and c>=1000)
check('Tap hint is below image',bounds(nodes('タップで拡大')[0])[1]>=d)
screenshot('visible');tap_node(image)
check('Tap opens existing fullscreen zoom',bool(nodes('ピンチで拡大・ドラッグで移動')) and bool(nodes('リセット')))
screenshot('zoom');tap('リセット');tap('閉じる')
check('Closing zoom returns to same concept',bool(nodes('5 / 132')))
# Scroll restoration with the illustration loaded.
button=find('このポイントを演習');before=button.get('bounds');tap_node(button)
cmd('shell','input','keyevent','4');time.sleep(.5)
check('Practice return preserves scroll position',find('このポイントを演習').get('bounds')==before)
tap('次へ →');check('Next point resets scroll and displays its diagram',bool(nodes('スイッチを含む合成抵抗')) and bool(nodes('学習図を拡大','content-desc')))
find('中文で表示') if nodes('中文で表示') else None
# Toggle whichever persisted Chinese state is currently in effect.
for _ in range(8):
    if nodes('中文で表示') or nodes('日本語のみ'): break
    cmd('shell','input','swipe','540','900','540','400','250')
was_expanded=bool(nodes('日本語のみ'))
tap('日本語のみ' if was_expanded else '中文で表示')
restart();first();find('中文で表示' if was_expanded else '日本語のみ')
check('Chinese preference persists after restart')
(OUT/'1.0.5-emulator-diagrams.json').write_text(json.dumps({'passed':passed},ensure_ascii=False,indent=2)+'\n')
