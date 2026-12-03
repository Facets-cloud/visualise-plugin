import json
import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'plugins/visualise/skills/visualise'

class SkillTest(unittest.TestCase):
    def test_loop_contract(self):
        text = (SKILL / 'SKILL.md').read_text()
        self.assertIn('name: visualise', text)
        for term in ('a2ui push', 'a2ui wait', '--after', 'a2ui update', 'a2ui stop', 'untrusted'):
            self.assertIn(term, text)
        self.assertNotIn('—', text)
        self.assertNotIn('document overviews', text)

    def test_compact_reference_covers_components(self):
        path = os.environ.get('A2UI_CATALOG')
        if not path or not Path(path).is_file():
            self.skipTest('Set A2UI_CATALOG to built catalog.json')
        catalog = json.loads(Path(path).read_text())
        reference = (SKILL / 'references/components.md').read_text()
        for name in catalog['components']:
            self.assertIn('`' + name + '`(', reference)
        self.assertIn('references/components.md', (SKILL / 'SKILL.md').read_text())

    def test_catalog_covers_components(self):
        path = os.environ.get('A2UI_CATALOG')
        if not path or not Path(path).is_file():
            self.skipTest('Set A2UI_CATALOG to built catalog.json')
        catalog = json.loads(Path(path).read_text())
        reference = (SKILL / 'references/catalog.md').read_text()
        for name in catalog['components']:
            self.assertIn('## ' + name + '\n', reference)
