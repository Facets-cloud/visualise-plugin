import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
class PackagingTest(unittest.TestCase):
    def test_shared_plugin_and_marketplaces(self):
        self.assertTrue((ROOT/'.agents/plugins/marketplace.json').is_file(), 'Codex marketplace missing')
        codex_market=json.loads((ROOT/'.agents/plugins/marketplace.json').read_text())
        claude_market=json.loads((ROOT/'.claude-plugin/marketplace.json').read_text())
        plugin=ROOT/'plugins/visualise'
        codex=json.loads((plugin/'.codex-plugin/plugin.json').read_text())
        claude=json.loads((plugin/'.claude-plugin/plugin.json').read_text())
        self.assertEqual(codex['version'],'0.3.9'); self.assertEqual(claude['version'],'0.3.9')
        self.assertEqual(codex['skills'],'./skills/')
        self.assertEqual(codex_market['plugins'][0]['source']['path'],'./plugins/visualise')
        self.assertEqual(claude_market['plugins'][0]['source'],'./plugins/visualise')
        self.assertTrue((plugin/'skills/visualise/SKILL.md').is_file()); self.assertFalse((plugin/'bin/render.py').exists()); self.assertTrue((plugin/'bin/a2ui').is_file()); self.assertTrue((plugin/'bin/a2ui').stat().st_mode & 0o111)


class DirectoryPackagingTest(unittest.TestCase):
    plugin = ROOT / 'plugins/visualise-directory'

    def test_directory_plugin_has_no_launcher_or_fetch_instructions(self):
        skills = self.plugin / 'skills'
        self.assertTrue(skills.is_dir())
        self.assertFalse((self.plugin / 'bin').exists())
        self.assertFalse((self.plugin / 'hooks').exists())
        for path in self.plugin.rglob('*'):
            if path.is_file() and path.suffix in {'.md', '.json', '.sh'}:
                with self.subTest(path=path):
                    self.assertNotRegex(path.read_text(), r'\b(?:curl|wget|download)\b|bin/a2ui')

    def test_directory_skill_stops_when_a2ui_is_missing(self):
        skill = self.plugin / 'skills/visualise/SKILL.md'
        self.assertTrue(skill.is_file())
        setup = skill.read_text().split('## First: push the skeleton', 1)[0]
        self.assertIn('command -v a2ui', setup)
        self.assertIn('https://github.com/Facets-cloud/visualise-plugin/releases', setup)
        self.assertIn('stop', setup)
