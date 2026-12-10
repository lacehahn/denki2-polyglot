"""Render independent learning diagrams, committing each PNG before continuing."""
from pathlib import Path
from datetime import datetime, timezone
import argparse
import importlib.util
import json
import os
import re
import sys
import fitz
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'data' / 'diagrams'
PROGRESS = ROOT / 'docs' / 'DIAGRAMS_PROGRESS.md'
KEYWORDS = ('図', '回路', '記号', '接続', '配線', '接地', '端子')
# Request aliases: clamp-meter -> clamp; insulation-resistance -> megger.
PRIORITY_A = '''multi-basic multi-single multi-three multi-four multi-earth multi-count
 drawing-notes drawing-route drawing-material drawing-tool drawing-count drawing-review
 symbol-light symbol-switch symbol-outlet symbol-route symbol-machine symbol-wire
 polarity voltage-measure tester clamp megger'''.split()
ALIASES = {'clamp-meter': 'clamp', 'insulation-resistance': 'megger',
           'power': 'dc-power', 'breaker': 'mccb', 'grounding-d': 'd-earth',
           'grounding-c': 'c-earth', 'box': 'boxes', 'cable-type': 'vvf'}


def concepts():
    data = json.loads((ROOT / 'data' / 'concepts.json').read_text())
    return {c['id']: c for s in data['subjects'] for ch in s['chapters'] for c in ch['concepts']}


def targets(cs):
    # A keyword must itself occur twice; summing unrelated keywords gives 80, not 69.
    selected = {cid for cid, c in cs.items() if any(c['body'].count(k) >= 2 for k in KEYWORDS)}
    selected.update(PRIORITY_A)
    return PRIORITY_A + [cid for cid in cs if cid in selected and cid not in PRIORITY_A]


def complete(cid):
    p = OUT / f'{cid}.png'
    return p.exists() and p.stat().st_size > 1024


def atomic_json(path, value):
    tmp = path.with_suffix('.json.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    os.replace(tmp, path)


def entry(cid):
    p = OUT / f'{cid}.png'
    with Image.open(p) as im:
        im.verify()
    with Image.open(p) as im:
        w, h = im.size
    return {'file': f'data/diagrams/{cid}.png', 'w': w, 'h': h,
            'at': datetime.fromtimestamp(p.stat().st_mtime, timezone.utc).isoformat(), 'style': 'v1'}


def progress(ids, manifest, created, skipped, reason=None):
    done = [cid for cid in ids if complete(cid)]
    remaining = [cid for cid in ids if not complete(cid)]
    text = '# 学習ポイント図の進捗\n\n'
    text += f'更新：{datetime.now(timezone.utc).isoformat()}\n\n'
    text += f'対象 {len(ids)}点／生成済み {len(done)}点／残り {len(remaining)}点。\n\n'
    text += ('選定：body 内で「図・回路・記号・接続・配線・接地・端子」のいずれか同一語が2回以上現れる点と優先度Aの和集合。'
             'clamp-meter は clamp、insulation-resistance は megger に対応。'
             'Bの例示だけでは追加せず、指定総数69点に合わせる。\n\n')
    text += f'今回生成：{len(created)}点。既存スキップ：{len(skipped)}点。\n\n'
    text += '中断理由：' + (reason or 'なし') + '\n\n'
    for title, values in [('今回生成', created), ('生成済み', done), ('残り', remaining)]:
        text += f'## {title}\n\n' + (', '.join(f'`{x}`' for x in values) or 'なし') + '\n\n'
    text += ('## 再開\n\n`python3 scripts/diagrams/render.py --all`\n\n'
             '`--only id1,id2` で限定、`--dry-run` で生成対象とスキップを表示。'
             'PNGが1KB超なら再生成せず、manifestが欠けていても実ファイルから復元する。'
             'PNG・manifest・進捗は1点ごとに保存。エラー後の次点は処理しない。\n\n'
             '## 図の範囲・根拠\n\n'
             'concepts.jsonの独自解説を模式図化。試験問題・figuresは参照していない。'
             '器具外形と実寸は省略し、線の接続・端子・傍記を優先。'
             '作業手順図は概念の整理であり、詳細な施工手順は省略する。\n\n'
             '- [配線記号・線種の一次資料（Panasonic）](https://www2.panasonic.biz/jp/basics/electric/electricity/symbols/conduits-cables/)\n'
             '- [4路の働き・端子群（Panasonic）](https://www2.panasonic.biz/jp/terasu/skill/dictionary/4wayswitch.html)\n'
             '- その他の根拠・色・フォントは [DIAGRAM_STYLE.md](DIAGRAM_STYLE.md)。\n')
    tmp = PROGRESS.with_suffix('.md.tmp')
    tmp.write_text(text)
    os.replace(tmp, PROGRESS)


def build(cid, c):
    path = HERE / f'{cid}.py'
    if path.exists():
        spec = importlib.util.spec_from_file_location(cid, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod.build()
    from batch import build as build_batch
    return build_batch(cid, c)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--all', action='store_true')
    group.add_argument('--only', help='comma-separated concept IDs')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args(argv)
    cs = concepts()
    all_ids = targets(cs)
    ids = all_ids
    if args.only:
        ids = list(dict.fromkeys(ALIASES.get(x.strip(), x.strip()) for x in args.only.split(',')))
        unknown = [cid for cid in ids if cid not in cs]
        if unknown:
            parser.error('unknown concept IDs: ' + ', '.join(unknown))
    if args.dry_run:
        for cid in ids:
            print(f'{"SKIP" if complete(cid) else "TODO"} {cid} {cs[cid]["title"]}')
        print(f'targets={len(ids)} existing={sum(complete(x) for x in ids)} remaining={sum(not complete(x) for x in ids)}')
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    manifest_path = OUT / 'manifest.json'
    created, skipped = [], []
    manifest = {}
    try:
        if manifest_path.exists():
            manifest = json.loads(manifest_path.read_text())
        # Reconcile old prototypes and any committed PNG left by an interrupted run.
        for p in sorted(OUT.glob('*.png')):
            if p.stem in cs and p.stat().st_size > 1024:
                meta = entry(p.stem)
                if manifest.get(p.stem, {}).get('file') == meta['file']:
                    meta['at'] = manifest[p.stem].get('at', meta['at'])
                manifest[p.stem] = meta
        for cid in list(manifest):
            if not complete(cid):
                del manifest[cid]
        atomic_json(manifest_path, manifest)
        progress(all_ids, manifest, created, skipped)
        for cid in ids:
            if complete(cid):
                skipped.append(cid)
                print(f'SKIP {cid}', flush=True)
                continue
            svg = build(cid, cs[cid])
            tmp = OUT / f'{cid}.tmp.png'
            with fitz.open(svg) as doc:
                pix = doc[0].get_pixmap(alpha=False)
                pix.save(tmp)
            with Image.open(tmp) as im:
                im.verify()
            if tmp.stat().st_size <= 1024:
                raise RuntimeError(f'{cid}: PNG is unexpectedly small')
            os.replace(tmp, OUT / f'{cid}.png')
            created.append(cid)
            manifest[cid] = entry(cid)
            atomic_json(manifest_path, manifest)
            progress(all_ids, manifest, created, skipped)
            print(f'OK {cid} {pix.width}x{pix.height}', flush=True)
        progress(all_ids, manifest, created, skipped)
    except (Exception, KeyboardInterrupt) as exc:
        reason = f'{type(exc).__name__}: {exc}'
        if re.search(r'quota|rate.limit|429|resource.exhausted|insufficient', reason, re.I):
            reason = 'クォータ超過（quota）: ' + reason
        print('STOP ' + reason, file=sys.stderr, flush=True)
        progress(all_ids, manifest, created, skipped, reason)
        return 1
    print(f'created={len(created)} skipped={len(skipped)} remaining={sum(not complete(x) for x in all_ids)}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
