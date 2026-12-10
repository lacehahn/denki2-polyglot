"""Regression checks for checkpointing; all writes stay in a temporary directory.

Run: python3 -m unittest discover -s scripts/diagrams -p 'test_*.py'
"""
import contextlib
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import render


class CheckpointTests(unittest.TestCase):
    def test_quota_stop_and_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / 'diagrams'
            out.mkdir()
            progress = Path(tmp) / 'progress.md'
            prototype = render.ROOT / 'data/diagrams/multi-single.png'
            shutil.copyfile(prototype, out / 'multi-basic.png')
            original = (out / 'multi-basic.png').read_bytes()
            calls = []

            def build(cid, concept):
                calls.append(cid)
                if cid == 'multi-earth':
                    raise RuntimeError('429 quota exceeded')
                return render.HERE / 'multi-single.svg'

            with patch.object(render, 'OUT', out), patch.object(render, 'PROGRESS', progress), \
                    patch.object(render, 'build', build), \
                    contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                status = render.main(['--only', 'multi-basic,multi-four,multi-earth,multi-count'])
                self.assertEqual(status, 1)
                self.assertEqual(calls, ['multi-four', 'multi-earth'])
                self.assertEqual((out / 'multi-basic.png').read_bytes(), original)
                manifest = json.loads((out / 'manifest.json').read_text())
                self.assertEqual(set(manifest), {'multi-basic', 'multi-four'})
                self.assertGreater((out / 'multi-four.png').stat().st_size, 1024)
                self.assertFalse((out / 'multi-count.png').exists())
                self.assertIn('クォータ超過（quota）', progress.read_text())
                calls.clear()
                self.assertEqual(render.main(['--only', 'multi-basic,multi-four']), 0)
                self.assertEqual(calls, [])
                before = {p.name: p.read_bytes() for p in out.iterdir()}
                before_progress = progress.read_bytes()
                self.assertEqual(render.main(['--dry-run']), 0)
                self.assertEqual({p.name: p.read_bytes() for p in out.iterdir()}, before)
                self.assertEqual(progress.read_bytes(), before_progress)

    def test_scope_and_aliases(self):
        ids = render.targets(render.concepts())
        self.assertEqual(len(ids), 69)
        self.assertEqual(len(set(ids)), 69)
        self.assertEqual(ids[:len(render.PRIORITY_A)], render.PRIORITY_A)
        self.assertEqual(render.ALIASES['clamp-meter'], 'clamp')
        self.assertEqual(render.ALIASES['insulation-resistance'], 'megger')


if __name__ == '__main__':
    unittest.main()
