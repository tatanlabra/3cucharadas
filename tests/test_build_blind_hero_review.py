from __future__ import annotations

import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

from PIL import Image


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/build_blind_hero_review.py'
SPEC = importlib.util.spec_from_file_location('build_blind_hero_review', SCRIPT)
assert SPEC and SPEC.loader
reviewer = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(reviewer)


class BlindHeroReviewTest(unittest.TestCase):
    def make_webp(self, path: Path, color: str, size=(1600, 900)) -> str:
        Image.new('RGB', size, color).save(path, 'WEBP', quality=90)
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def test_html_is_strictly_blind_and_key_preserves_sha256(self):
        with tempfile.TemporaryDirectory(prefix='blind-review-') as tmp:
            root = Path(tmp)
            base = root / 'vigente_baseline_google_secret.webp'
            cand = root / 'candidata_openai_worktree_secret.webp'
            base_sha = self.make_webp(base, '#102040')
            cand_sha = self.make_webp(cand, '#204080')
            out = root / 'out'

            res = reviewer.build_review(
                baseline=base,
                candidate=cand,
                title='Título editorial de prueba <seguro>',
                output_dir=out,
                seed=7,
            )
            html_text = Path(res['html']).read_text(encoding='utf-8')
            lower = html_text.lower()
            for forbidden in ('baseline', 'candidate', 'candidata', 'vigente', 'openai', 'google', 'worktree_secret', base.name.lower(), cand.name.lower()):
                self.assertNotIn(forbidden, lower, f'Blind HTML leaked token: {forbidden}')
            self.assertIn('Título editorial de prueba &lt;seguro&gt;', html_text)
            for fname in ('left.webp', 'right.webp', 'left_subject_crop.png', 'right_subject_crop.png', 'left_titlezone_crop.png', 'right_titlezone_crop.png'):
                self.assertTrue((out / fname).is_file(), f'Missing output {fname}')

            key = json.loads(Path(res['key']).read_text(encoding='utf-8'))
            roles = {side['role']: side['sha256'] for side in key['sides'].values()}
            self.assertEqual(roles, {'baseline': base_sha, 'candidate': cand_sha})

    def test_seed_controls_assignment_and_invalid_crop_box_fails(self):
        with tempfile.TemporaryDirectory(prefix='blind-review-') as tmp:
            root = Path(tmp)
            base = root / 'a.webp'
            cand = root / 'b.webp'
            self.make_webp(base, '#111111')
            self.make_webp(cand, '#222222')

            seen_left_roles = set()
            for seed in range(10):
                res = reviewer.build_review(base, cand, 'T', root / f'out_{seed}', seed=seed)
                seen_left_roles.add(res['sides']['left']['role'])
            self.assertEqual(seen_left_roles, {'baseline', 'candidate'})

            with self.assertRaises(ValueError):
                reviewer.build_review(base, cand, 'T', root / 'bad', seed=1, subject_box='0,0,9999,900')


if __name__ == '__main__':
    unittest.main()
