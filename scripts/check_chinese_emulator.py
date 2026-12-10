"""Chinese disclosure smoke on an emulator, preserving the installed app's data."""
import json, os, re, subprocess, time, xml.etree.ElementTree as ET
from pathlib import Path
ADB=[os.path.expanduser('~/Library/Android/sdk/platform-tools/adb'), '-s',os.getenv('ADB_DEVICE','emulator-5554')]
OUT=Path('artifacts'); passed=[]
def cmd(*args): return subprocess.check_output(ADB+list(args),stderr=subprocess.STDOUT)
def dump():
    for attempt in range(3):
        try:
            cmd('shell','uiautomator','dump','/sdcard/denki-chinese.xml');break
        except subprocess.CalledProcessError:
            if attempt==2: raise
            time.sleep(1)
    return ET.fromstring(cmd('shell','cat','/sdcard/denki-chinese.xml'))
def nodes(text): return [n for n in dump().iter('node') if text in n.get('text','')]
def tap(text):
    matches=nodes(text); assert matches,text
    a,b,c,d=map(int,re.findall(r'\d+',matches[0].get('bounds')))
    cmd('shell','input','tap',str((a+c)//2),str((b+d)//2));time.sleep(.4)
def find(text):
    for _ in range(6):
        if nodes(text): return
        cmd('shell','input','swipe','540','800','540','350','250');time.sleep(.3)
    raise AssertionError(text)
def check(label,condition=True):
    assert condition,label
    passed.append(label);print('PASS',label,flush=True)
def open_first():
    tap('学習　科目から学ぶ');tap('電気に関する基礎理論');tap('直流回路と抵抗');tap('オームの法則の基本')
def restart():
    cmd('shell','am','force-stop','jp.denki2.release')
    cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(2)
zh=json.loads(Path('data/concepts_zh.json').read_text())
title=zh['ohm-basic']['title_zh']
# Install the previous version only when this disposable emulator has no app yet.
if b'package:jp.denki2' not in cmd('shell','pm','list','packages','jp.denki2.release'):
    cmd('install','artifacts/denki2-1.0.2-debug.apk');restart()
cmd('shell','am','force-stop','jp.denki2.release')
cmd('install','-r','artifacts/denki2-1.0.3-debug.apk');restart()
open_first()
if nodes(title):
    find('日本語のみ');tap('日本語のみ')
find('中文で表示');check('Chinese button appears after upgrade')
check('Collapsed state hides Chinese',not nodes(title))
tap('中文で表示');find(title);check('Tap expands Chinese title')
find(zh['ohm-basic']['body_zh']);check('Chinese body is visible')
(OUT/'1.0.3-chinese-expanded.png').write_bytes(cmd('exec-out','screencap','-p'))
find('日本語のみ');tap('日本語のみ');check('Second tap hides Chinese',not nodes(title))
find('中文で表示');tap('中文で表示');tap('次へ →');find('日本語のみ')
check('Expanded preference follows next concept')
restart();open_first();find(title);check('Expanded preference survives process restart')
find('日本語のみ');tap('日本語のみ');restart();open_first();find('中文で表示')
check('Collapsed preference survives process restart',not nodes(title))
(OUT/'1.0.3-chinese-collapsed.png').write_bytes(cmd('exec-out','screencap','-p'))
(OUT/'1.0.3-emulator-chinese.json').write_text(json.dumps({'passed':passed},ensure_ascii=False,indent=2)+'\n')
