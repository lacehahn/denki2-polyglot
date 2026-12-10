"""Favorites smoke. FAVORITES_TEST_RESET=1 resets only jp.denki2 on a disposable emulator."""
import json, os, re, subprocess, time, xml.etree.ElementTree as ET
from pathlib import Path
ADB=[os.path.expanduser('~/Library/Android/sdk/platform-tools/adb'),'-P',os.getenv('ADB_PORT','5038')]
DEVICE=os.getenv('ADB_DEVICE','127.0.0.1:5555')
OUT=Path('artifacts'); results=[]
def cmd(*args):
    for attempt in range(3):
        try: return subprocess.check_output(ADB+['-s',DEVICE]+list(args),stderr=subprocess.STDOUT)
        except subprocess.CalledProcessError as e:
            if attempt==2 or not any(t in e.output for t in [b'not found',b'offline',b'closed',b'cannot connect']): raise
            subprocess.check_call(ADB+['connect',DEVICE]);time.sleep(1)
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
def screenshot(name): (OUT/f'1.0.2-{name}.png').write_bytes(cmd('exec-out','screencap','-p'))
def swipe(): cmd('shell','input','swipe','540','850','540','300','300');time.sleep(.3)
subprocess.check_call(ADB+['connect',DEVICE])
if os.getenv('FAVORITES_TEST_RESET')=='1':
    assert DEVICE.startswith('127.0.0.1:') or DEVICE.startswith('emulator-')
    cmd('uninstall','jp.denki2.release')
cmd('install','-r','artifacts/denki2-1.0.1-debug.apk')
cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(3)
node('今日の学びを、確かな力に。');check('1.0.1 starts before upgrade')
cmd('shell','am','force-stop','jp.denki2.release')
cmd('install','-r','app/build/outputs/apk/debug/app-debug.apk')
cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(2)
tap('お気に入り',True)
node('まだお気に入りがありません。学習画面で☆を押すと追加できます。')
check('Empty favorites guidance after 1.0.1 upgrade');screenshot('favorites-empty')
cmd('shell','input','keyevent','4');time.sleep(.3)
tap('学習　科目から学ぶ');tap('電気に関する基礎理論');tap('直流回路と抵抗');tap('オームの法則の基本')
node('☆');check('Detail star button exists')
tap('☆');node('★');check('Star changes immediately on save')
tap('次へ →');node('2 / 132');tap('☆');node('★')
second_title=json.loads(Path('data/concepts.json').read_text())['subjects'][0]['chapters'][0]['concepts'][1]['title']
for _ in range(4):cmd('shell','input','keyevent','4');time.sleep(.2)
node('お気に入り　2');check('Home shows count 2')
tap('お気に入り　2')
labels=[n.get('text') for n in dump().iter('node') if ' › ' in n.get('text','')]
assert second_title in labels[0] and 'オームの法則の基本' in labels[1]
check('List shows subject chapter title, newest first');screenshot('favorites-list')
tap(second_title,True);node('1 / 2');node('★')
check('Favorite context first has previous disabled',not enabled('← 前へ'))
tap('次へ →');node('2 / 2');node('オームの法則の基本')
check('Favorite context last has next disabled',not enabled('次へ →'))
for _ in range(2):swipe()
before=node('このポイントを演習',True).get('bounds')
tap('このポイントを演習',True);node('公式問題の画像',True)
cmd('shell','input','keyevent','4');time.sleep(.4)
node('2 / 2');assert before==node('このポイントを演習',True).get('bounds')
check('Practice return retains favorite context and scroll');screenshot('favorites-detail')
cmd('shell','am','force-stop','jp.denki2.release');cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(2)
node('お気に入り　2');tap('お気に入り　2');tap(second_title,True);node('★');node('1 / 2')
check('Favorites and saved star survive process restart')
tap('★');node('☆');node('1 / 2');check('Detail removal retains opening navigation snapshot')
cmd('shell','input','keyevent','4');time.sleep(.3)
node('お気に入り　1');tap('★')
node('まだお気に入りがありません。学習画面で☆を押すと追加できます。');check('Inline star removes last favorite and shows empty guidance')
cmd('shell','input','keyevent','4');time.sleep(.3);node('お気に入り　0');check('Home count returns to zero')
(OUT/'1.0.2-emulator-favorites.json').write_text(json.dumps({'passed':results},ensure_ascii=False,indent=2)+'\n')
