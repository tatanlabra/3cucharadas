from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image
import yaml


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/build_editorial_image_variants.py'
SPEC = importlib.util.spec_from_file_location('build_editorial_image_variants', SCRIPT)
assert SPEC and SPEC.loader
builder = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(builder)


class EditorialImageVariantsTest(unittest.TestCase):
    def fixture(self, root: Path, size=(1600, 900)):
        source = root / 'source.png'
        Image.new('RGB', size, '#102040').save(source)
        evidence = root / 'batch/evidence/images'
        evidence.mkdir(parents=True)
        (root / '_data/visuales').mkdir(parents=True)
        (evidence.parent / 'inventory.json').write_text(
            json.dumps([{'ref': 'pilot', 'file': '_posts/pilot.md'}]), encoding='utf-8'
        )
        item = {
            'source': str(source), 'visual_id': 'pilot', 'ai_generated': True,
            'provenance_status': 'generated_this_revision',
            'tool': 'Image Generator de Google mediante Antigravity',
            'provider': 'Google', 'interface': 'Antigravity',
            'alt': {'es': 'Esfera conceptual.', 'en': 'Conceptual sphere.'},
            'note': {'es': 'No representa datos.', 'en': 'It does not depict data.'},
        }
        return evidence, item

    def test_google_tool_is_recorded_as_google_in_all_five_derivatives(self):
        with tempfile.TemporaryDirectory(prefix='editorial-variants-') as directory:
            root = Path(directory)
            evidence, item = self.fixture(root)
            with patch.object(builder, 'ROOT', root):
                builder.build({'pilot': item}, evidence)
            catalog = yaml.safe_load((root / '_data/visuales/pilot.yml').read_text())
            pieces = [piece for piece in catalog['piezas'] if piece['id'].startswith('editorial-v2-')]
            self.assertEqual(len(pieces), 5)
            self.assertEqual({piece['provenance']['provider'] for piece in pieces}, {'Google'})
            self.assertEqual({piece['provenance']['interface'] for piece in pieces}, {'Antigravity'})

    def test_invalid_provenance_or_small_source_writes_no_public_derivatives(self):
        for defect in ('missing_provider', 'small_source'):
            with self.subTest(defect=defect), tempfile.TemporaryDirectory(prefix='editorial-variants-') as directory:
                root = Path(directory)
                evidence, item = self.fixture(root, size=(1376, 768) if defect == 'small_source' else (1600, 900))
                if defect == 'missing_provider':
                    del item['provider']
                with patch.object(builder, 'ROOT', root):
                    with self.assertRaises(ValueError):
                        builder.build({'pilot': item}, evidence)
                self.assertFalse((root / 'assets/images/heroes-v2/pilot').exists())
                self.assertFalse((evidence / 'sources/pilot.png').exists())

    def test_optional_og_centering_shifts_og_crop_and_rejects_out_of_range(self):
        with tempfile.TemporaryDirectory(prefix='editorial-variants-og-') as directory:
            root = Path(directory)
            evidence, item = self.fixture(root)
            # Replace solid source with distinct top/bottom bands so vertical crop shifts bytes
            banded = Image.new('RGB', (1600, 900), '#102040')
            banded.paste(Image.new('RGB', (1600, 450), '#30a0c0'), (0, 0))
            banded.paste(Image.new('RGB', (1600, 450), '#401030'), (0, 450))
            banded.save(item['source'])

            hashes = {}
            for label, centering in (('default', None), ('explicit_default', [0.65, 0.5]), ('top', [0.65, 0.05]), ('bottom', [0.65, 0.95])):
                sub = root / label
                sub.mkdir()
                ev, it = self.fixture(sub)
                banded.save(it['source'])
                if centering is not None:
                    it['og_centering'] = centering
                with patch.object(builder, 'ROOT', sub):
                    builder.build({'pilot': it}, ev)
                hashes[label] = builder.digest(sub / 'assets/images/heroes-v2/pilot/og-1200x630.webp')

            self.assertEqual(hashes['default'], hashes['explicit_default'])
            self.assertNotEqual(hashes['top'], hashes['bottom'])

            bad_root = root / 'bad'
            bad_root.mkdir()
            bad_ev, bad_item = self.fixture(bad_root)
            bad_item['og_centering'] = [0.65, 1.5]
            with patch.object(builder, 'ROOT', bad_root):
                with self.assertRaises(ValueError):
                    builder.build({'pilot': bad_item}, bad_ev)
            self.assertFalse((bad_root / 'assets/images/heroes-v2/pilot').exists())


if __name__ == '__main__':
    unittest.main()
