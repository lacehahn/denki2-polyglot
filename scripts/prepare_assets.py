"""公開版の自作教材のみを同期する。過去問・PDF・問題画像は扱わない。"""
from pathlib import Path
import shutil
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'app/src/main/assets'
if __name__ == '__main__':
    for base in (ROOT / 'data', OUT / 'data'):
        if (base / 'questions.json').exists() or (base / 'figures').exists():
            raise SystemExit('公開版に過去問データが存在します。同期を中止します。')
    for name in ('concepts', 'exams', 'sources', 'ui_ja'):
        shutil.copyfile(ROOT / f'data/{name}.json', OUT / f'data/{name}.json')
    for lang in ('zh', 'vi', 'hi'):
        shutil.copyfile(ROOT / f'data/concepts_{lang}.json', OUT / f'concepts_{lang}.json')
    print('公開版教材を同期しました。past_exams.json と diagrams/ は維持しました。')
