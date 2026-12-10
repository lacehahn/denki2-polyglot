#!/usr/bin/env python3
"""公開版の教材と同梱禁止データをネット接続なしで検証する。"""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'app/src/main/assets'
def read(p): return json.loads(p.read_text())
def main():
    for base in (ROOT/'data',ASSETS/'data'):
        assert not (base/'questions.json').exists(), base
        assert not (base/'figures').exists(), base
        tree=read(base/'concepts.json')['subjects']
        assert len(tree)==7
        assert sum(len(s['chapters']) for s in tree)==22
        assert sum(len(c['concepts']) for s in tree for c in s['chapters'])==132
    files=[p for p in ASSETS.rglob('*') if p.is_file()]
    assert not any(p.suffix.lower()=='.pdf' or 'questions' in p.name.lower() for p in files)
    exams=read(ASSETS/'data/past_exams.json')
    assert len(exams)==5
    assert all(e[k].startswith('https://www.shiken.or.jp/') for e in exams for k in ('question','answer'))
    for lang in ('zh','vi','hi'):
        assert len(read(ASSETS/f'concepts_{lang}.json'))==132
    manifest=read(ASSETS/'diagrams/manifest.json')
    assert len(manifest)==69
    assert len(list((ASSETS/'diagrams').glob('*.png')))==69
    assert all((ASSETS/'diagrams'/Path(v['file']).name).is_file() for v in manifest.values())
    assert 'android.permission.INTERNET' not in (ROOT/'app/src/main/AndroidManifest.xml').read_text()
    print('Release assets: 132 concepts / 22 chapters / 7 subjects')
    print('Illustrations: 69 / translations: zh=132 vi=132 hi=132')
    print('Official PDF links: 5 entries / 10 shiken.or.jp HTTPS URLs')
    print('Bundled questions, figures, PDFs: 0 / INTERNET permission: absent')
    print('PASS')
    return 0
if __name__=='__main__': raise SystemExit(main())
