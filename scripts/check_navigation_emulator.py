"""Navigation regression smoke on an existing emulator; does not clear app data."""
import json, os, re, subprocess, time, xml.etree.ElementTree as ET
from pathlib import Path
ADB=[os.path.expanduser('~/Library/Android/sdk/platform-tools/adb'),'-P',os.getenv('ADB_PORT','5038')]
DEVICE=os.getenv('ADB_DEVICE','127.0.0.1:5555')
OUT=Path('artifacts'); results=[]
def cmd(*args): return subprocess.check_output(ADB+['-s',DEVICE]+list(args))
def dump():
    for attempt in range(3):
        try:
            cmd('shell','uiautomator','dump','/sdcard/denki-navigation.xml');break
        except subprocess.CalledProcessError:
            if attempt==2: raise
            time.sleep(.5)
    return ET.fromstring(cmd('shell','cat','/sdcard/denki-navigation.xml'))
def node(text,partial=False):
    root=dump()
    matches=[n for n in root.iter('node') if (text in n.get('text','') if partial else text==n.get('text'))]
    assert matches, (text,[n.get('text') for n in root.iter('node') if n.get('text')])
    return matches[0]
def tap(text,partial=False):
    n=node(text,partial); x1,y1,x2,y2=map(int,re.findall(r'\d+',n.get('bounds')))
    cmd('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2));time.sleep(.3)
def check(label,condition=True):
    assert condition,label
    print('PASS',label,flush=True); results.append(label)
def enabled(text):
    root=dump()
    for n in root.iter('node'):
        if any(c.get('text')==text for c in n.iter('node')) and (n.get('clickable')=='true' or n.get('class')=='android.widget.Button'):
            return n.get('enabled')=='true'
    raise AssertionError(text)
def screenshot(name): (OUT/f'1.0.1-{name}.png').write_bytes(cmd('exec-out','screencap','-p'))
def swipe(): cmd('shell','input','swipe','540','850','540','300','300');time.sleep(.3)
subprocess.check_call(ADB+['connect',DEVICE])
cmd('install','-r','app/build/outputs/apk/debug/app-debug.apk')
cmd('shell','am','force-stop','jp.denki2.release');cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(2)
tap('学習　科目から学ぶ');tap('電気に関する基礎理論');tap('直流回路と抵抗');tap('オームの法則の基本')
node('1 / 132');check('First point: previous disabled',not enabled('← 前へ'))
check('First point: next enabled',enabled('次へ →'));screenshot('navigation-first')
tap('次へ →');node('2 / 132');check('Next updates position to 2 / 132')
for _ in range(5): tap('次へ →')
node('7 / 132');node('第2章 電力・電力量・発熱');check('Chapter 1 last -> chapter 2 first with chapter label')
tap('← 前へ');node('6 / 132');node('第1章 直流回路と抵抗');check('Previous crosses chapter boundary')
# Make the viewport shorter to exercise scrolling even for short concept bodies.
cmd('shell','wm','size','1080x1200');time.sleep(1)
try:
    for _ in range(4): swipe()
    node('6 / 132');check('Navigation stays visible after scrolling')
    check('Detail is scrolled away from top',not any(n.get('text')=='学習' for n in dump().iter('node')))
    before=node('このポイントを演習',True).get('bounds')
    screenshot('navigation-scrolled')
    tap('このポイントを演習',True);node('公式問題の画像',True)
    cmd('shell','input','keyevent','4');time.sleep(.4)
    node('6 / 132');after=node('このポイントを演習',True).get('bounds')
    check('Practice return retains concept and scroll offset',before==after)
    tap('次へ →');node('7 / 132');node('学習');node('第2章 電力・電力量・発熱')
    check('Next resets detail scroll to top');screenshot('navigation-chapter')
finally:
    cmd('shell','wm','size','reset')
# Jump via the tree to the final point, then confirm disabled next.
cmd('shell','input','keyevent','4');time.sleep(.3)
node('電力・電力量・発熱');check('Back opens the current chapter after crossing')
for _ in range(3): cmd('shell','input','keyevent','4');time.sleep(.2)
tap('学習　科目から学ぶ')
for _ in range(4):
    try: node('一般用電気工作物等の保安に関する法令');break
    except AssertionError: swipe()
tap('一般用電気工作物等の保安に関する法令');tap('電気用品安全法と保安の制度')
tree=json.loads(Path('data/concepts.json').read_text())['subjects']
title=tree[-1]['chapters'][-1]['concepts'][-1]['title']
for _ in range(4):
    try: node(title);break
    except AssertionError: swipe()
tap(title);node('132 / 132');check('Final point: next disabled',not enabled('次へ →'))
check('Final point: previous enabled',enabled('← 前へ'));screenshot('navigation-last')
(OUT/'1.0.1-emulator-navigation.json').write_text(json.dumps({'passed':results},ensure_ascii=False,indent=2)+'\n')
