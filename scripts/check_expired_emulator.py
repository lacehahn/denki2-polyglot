"""Inject an expired attempt into this test app's stopped emulator DB and verify startup grading.
Only run against a disposable emulator containing smoke-test data.
"""
import json, os, sqlite3, subprocess, time
from pathlib import Path
ADB=[os.path.expanduser('~/Library/Android/sdk/platform-tools/adb'),'-P',os.getenv('ADB_PORT','5039'),'-s',os.getenv('ADB_DEVICE','127.0.0.1:5555')]
def cmd(*args):return subprocess.check_output(ADB+list(args))
work=Path('tmp/emulator-db');work.mkdir(parents=True,exist_ok=True)
def snapshot():
    cmd('shell','am','force-stop','jp.denki2.release')
    for suffix in ['', '-wal', '-shm']:
        p=work/('denki2.db'+suffix)
        try:p.write_bytes(cmd('exec-out','run-as','jp.denki2.release','cat','databases/denki2.db'+suffix))
        except subprocess.CalledProcessError:
            p.unlink(missing_ok=True)
    return sqlite3.connect(work/'denki2.db')
cmd('install','-r','app/build/outputs/apk/debug/app-debug.apk')
db=snapshot()
counts={table: db.execute(f'SELECT COUNT(*) FROM {table}').fetchone()[0] for table in ['Subject','Chapter','Concept','Exam','Question','Choice','QuestionConcept','Source']}
assert counts=={'Subject':7,'Chapter':22,'Concept':132,'Exam':8,'Question':400,'Choice':1600,'QuestionConcept':629,'Source':29}, counts
assert db.execute('SELECT COUNT(*) FROM Attempt WHERE finishedAt IS NULL').fetchone()[0]==0
now=int(time.time()*1000)
c=db.execute('INSERT INTO Attempt(examId,startedAt,finishedAt,score,passed) VALUES(?,?,NULL,NULL,NULL)',('2025-h1',now-7201000))
attempt=c.lastrowid;db.commit();db.execute('PRAGMA wal_checkpoint(TRUNCATE)');db.close()
cmd('push',str(work/'denki2.db'),'/data/local/tmp/denki2-timeout.db')
cmd('shell','run-as','jp.denki2.release','cp','/data/local/tmp/denki2-timeout.db','databases/denki2.db')
cmd('shell','run-as','jp.denki2.release','rm','-f','databases/denki2.db-wal','databases/denki2.db-shm')
cmd('shell','am','start','-n','jp.denki2.release/jp.denki2.MainActivity');time.sleep(4)
Path('artifacts/expired-result.png').write_bytes(cmd('exec-out','screencap','-p'))
db=snapshot();row=db.execute('SELECT score,passed,finishedAt FROM Attempt WHERE id=?',(attempt,)).fetchone()
assert row[0]==0 and row[1]==0 and row[2] is not None,row
assert db.execute('SELECT COUNT(*) FROM AttemptAnswer WHERE attemptId=? AND choiceIndex=-1 AND correct=0',(attempt,)).fetchone()[0]==50
db.close()
report={'room_counts':counts,'expired_attempt_id':attempt,'score':row[0],'passed':bool(row[1]),'unanswered_recorded':50,'status':'PASS','method':'Injected start time 7201 seconds in the past; restarted final APK; verified automatic grading in Room.'}
Path('artifacts/emulator-expiry.json').write_text(json.dumps(report,ensure_ascii=False,indent=2));print(json.dumps(report,ensure_ascii=False,indent=2))
cmd('shell','rm','-f','/data/local/tmp/denki2-timeout.db')
