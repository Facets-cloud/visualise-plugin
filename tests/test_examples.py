import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def components(path):
    operations = json.loads(path.read_text())
    update = next(op["updateComponents"] for op in operations if "updateComponents" in op)
    return {component["component"] for component in update["components"]}


class ExamplesTest(unittest.TestCase):
    def test_readme_examples_are_visual_use_cases(self):
        expected = {
            "agent-task-tracker.json": {"Timeline", "Progress", "Button"},
            "pick-approach.json": {"ComparisonTable", "Diagram", "Button"},
            "pr-review.json": {"DataTable", "Diagram", "CheckBox"},
            "oauth-explainer.json": {"Diagram", "Timeline"},
        }
        for filename, required in expected.items():
            with self.subTest(filename=filename):
                self.assertTrue((EXAMPLES / filename).is_file())
                self.assertTrue(required <= components(EXAMPLES / filename))

        tracker_update = EXAMPLES / "agent-task-tracker-update.json"
        self.assertTrue(tracker_update.is_file())
        update_ops = json.loads(tracker_update.read_text())
        self.assertTrue(any("updateComponents" in op for op in update_ops))

        readme = (EXAMPLES / "README.md").read_text()
        for filename in expected:
            self.assertIn(filename, readme)
        self.assertIn("docs/images/example-agent-task-tracker.png", readme)


if __name__ == "__main__":
    unittest.main()
