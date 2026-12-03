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
        self.assertEqual(codex['version'],'0.3.3'); self.assertEqual(claude['version'],'0.3.3')
        self.assertEqual(codex['skills'],'./skills/')
        self.assertEqual(codex_market['plugins'][0]['source']['path'],'./plugins/visualise')
        self.assertEqual(claude_market['plugins'][0]['source'],'./plugins/visualise')
        self.assertTrue((plugin/'skills/visualise/SKILL.md').is_file()); self.assertFalse((plugin/'bin/render.py').exists()); self.assertTrue((plugin/'bin/a2ui').is_file()); self.assertTrue((plugin/'bin/a2ui').stat().st_mode & 0o111)
