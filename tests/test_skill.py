import json
import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'plugins/visualise/skills/visualise'

class SkillTest(unittest.TestCase):
    def test_page_is_a_shared_screen_with_named_actions_and_progressive_disclosure(self):
        text = (SKILL / 'SKILL.md').read_text()
        for phrase in ('shared screen', 'explores and steers', 'answer by updating it',
                       'Explain more', 'Dive deeper', 'Show example', 'Compare with',
                       'Why?', 'What if', 'reusing its component IDs',
                       'Put parallel options, phases, test cases, or repo areas in Tabs rather than separate stacked sections.',
                       'stage long forms in steps'):
            self.assertIn(phrase, text)
        snippets = text.split('```json\n')
        example = json.loads(snippets[2].split('\n```', 1)[0])[0]['updateComponents']['components']
        actions = [c for c in example if c.get('component') == 'Button' and c.get('onClick')]
        self.assertTrue(actions, 'worked section example must end with an action row')
        self.assertTrue(any(c.get('label') == 'Explain more' for c in actions))
        by_id = {c['id']: c for c in example}
        self.assertTrue(any(c.get('component') == 'Row' and
                            any(action['id'] in c.get('children', []) for action in actions)
                            for c in example), 'action buttons must be grouped in a row')

    def test_loop_contract(self):
        text = (SKILL / 'SKILL.md').read_text()
        self.assertIn('name: visualise', text)
        for term in ('a2ui push', 'a2ui wait', '--after', 'a2ui update', 'a2ui stop', 'untrusted'):
            self.assertIn(term, text)
        self.assertNotIn('—', text)
        self.assertNotIn('document overviews', text)

    def test_mermaid_diagram_guidance(self):
        text = (SKILL / 'SKILL.md').read_text()
        self.assertIn('How it works, architecture or flow: Diagram with Mermaid source; Svg only for custom drawings Mermaid cannot express.', text)
        snippets = re.findall(r'```mermaid\n(.*?)\n```', text, re.S)
        self.assertTrue(snippets, 'skill must include a Mermaid source example')
        self.assertGreaterEqual(len(snippets[0].splitlines()), 3)
        self.assertLessEqual(len(snippets[0].splitlines()), 5)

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

    def test_compact_signatures_show_object_array_items(self):
        reference = (SKILL / 'references/components.md').read_text()
        for signature in (
            'data:{x:S|N,y:N,series?:S}[]',
            'rows:{feature:S,values:(S|N|B)[]}[]',
            'items:{label:S,value:S|N,delta?:S,trend?:up|down|flat}[]',
        ):
            self.assertIn(signature, reference)

    def test_skill_and_example_payloads_validate_with_daemon(self):
        binary = os.environ.get('A2UI_BINARY')
        if not binary or not Path(binary).is_file():
            self.skipTest('Set A2UI_BINARY to a built daemon CLI')
        skill_text = (SKILL / 'SKILL.md').read_text()
        payloads = [(f'SKILL.md snippet {i + 1}', json.loads(snippet))
                    for i, snippet in enumerate(re.findall(r'```json\n(.*?)\n```', skill_text, re.S))]
        payloads.extend((path.name, json.loads(path.read_text()))
                        for path in sorted((SKILL / 'references').glob('example-*.json')))
        for name, operations in payloads:
            if not any('createSurface' in op for op in operations):
                create = {'version': '1.0', 'createSurface': {'surfaceId': 'validation'}}
                has_root = any(c.get('id') == 'root'
                               for op in operations
                               for c in op.get('updateComponents', {}).get('components', []))
                if not has_root:
                    root = {'version': '1.0', 'updateComponents': {'surfaceId': 'validation', 'components': [
                        {'id': 'root', 'component': 'Column'}]}}
                    operations = [create, root] + operations
                else:
                    operations = [create] + operations
            with tempfile.NamedTemporaryFile(mode='w', suffix='.json') as payload:
                json.dump(operations, payload)
                payload.flush()
                result = subprocess.run([binary, 'validate', payload.name, '--json'],
                                        capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, f'{name}: {result.stderr} {result.stdout}')

    def test_compact_reference_covers_components(self):
        path = os.environ.get('A2UI_CATALOG')
        if not path or not Path(path).is_file():
            self.skipTest('Set A2UI_CATALOG to built catalog.json')
        catalog = json.loads(Path(path).read_text())
        reference = (SKILL / 'references/components.md').read_text()
        for name in catalog['components']:
            self.assertIn('`' + name + '`(', reference)
        self.assertIn('references/components.md', (SKILL / 'SKILL.md').read_text())

    def test_component_reference_groups_choices_and_disambiguates_shapes(self):
        catalog_path = os.environ.get('A2UI_CATALOG')
        if not catalog_path or not Path(catalog_path).is_file():
            self.skipTest('Set A2UI_CATALOG to built catalog.json')
        catalog = json.loads(Path(catalog_path).read_text())
        reference = (SKILL / 'references/components.md').read_text()
        skill = (SKILL / 'SKILL.md').read_text()
        self.assertIn('Many items sharing fields: Table or DataTable.', skill)
        self.assertIn('Facts about one thing: KeyValueList, not StatGroup.', skill)
        expected_groups = ('Layout', 'Text', 'Inputs and choices', 'Numbers and status',
                           'Comparisons and tables', 'Charts', 'Time and progress',
                           'Diagrams and media', 'Feedback', 'Agent-specific')
        for group in expected_groups:
            self.assertRegex(reference, rf'(?m)^## {group}: Use for .+ Prefer .+$', group)
        rows = [line for line in reference.splitlines() if line.startswith('- `')]
        names = [line.split('`', 2)[1] for line in rows]
        self.assertEqual(sorted(names), sorted(catalog['components']))
        self.assertEqual(len(names), len(set(names)))
        for row in rows:
            self.assertRegex(row, r'\): Use when: .+\.$')
        self.assertIn('data:{x:S|N,y:N,series?:S}[]', reference)
        self.assertIn('services with per-service health fields', reference)
        self.assertIn('KeyValueList shows one entity’s named facts', reference)
        self.assertIn('Iop* components are internal: avoid', reference)

    def test_follow_up_example_uses_a_visual_widget_for_the_choice_result(self):
        operations = json.loads((SKILL / 'references/example-update.json').read_text())
        components = [c for message in operations for c in message.get('updateComponents', {}).get('components', [])]
        self.assertTrue(any(c.get('component') == 'Callout' for c in components))

    def test_catalog_covers_components(self):
        path = os.environ.get('A2UI_CATALOG')
        if not path or not Path(path).is_file():
            self.skipTest('Set A2UI_CATALOG to built catalog.json')
        catalog = json.loads(Path(path).read_text())
        reference = (SKILL / 'references/catalog.md').read_text()
        for name in catalog['components']:
            self.assertIn('## ' + name + '\n', reference)
