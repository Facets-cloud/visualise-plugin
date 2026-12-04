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

    def test_wait_cursor_guidance(self):
        for path in (SKILL / "SKILL.md", SKILL / "references/loop.md"):
            text = path.read_text()
            for term in ("`last`", "`waitAfter`", "`opsFrom`"):
                self.assertIn(term, text)

    def test_inline_skeleton_exposes_pending_sections(self):
        text = (SKILL / 'SKILL.md').read_text()
        self.assertIn('```json\n', text, 'skill must provide an inline skeleton')
        snippet = text.split('```json\n', 1)[1].split('\n```', 1)[0]
        operations = json.loads(snippet)
        self.assertLess(len(snippet.splitlines()), 15)
        self.assertIn('createSurface', operations[0])
        components = operations[1]['updateComponents']['components']
        by_id = {component['id']: component for component in components}
        self.assertEqual(by_id['root']['component'], 'Column')
        self.assertTrue(any(c['component'] == 'Heading' for c in components))
        sections = [c for c in components if c['component'] == 'Section']
        self.assertTrue(sections)
        self.assertTrue(all(any(child not in by_id for child in section['children']) for section in sections))

    def test_section_example_has_visual_widgets(self):
        text = (SKILL / 'SKILL.md').read_text()
        snippets = text.split('```json\n')
        components = json.loads(snippets[2].split('\n```', 1)[0])[0]['updateComponents']['components']
        by_id = {c['id']: c for c in components}
        self.assertEqual(by_id['section-content']['component'], 'Column')
        self.assertTrue(any(c['component'] in ('Chart', 'ComparisonTable') for c in components))
        self.assertTrue(any(c['component'] == 'StatGroup' for c in components))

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
