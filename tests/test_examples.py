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
            "service-dashboard.json": {"StatGroup", "Tabs", "Grid", "GridItem", "Button"},
        }
        for filename, required in expected.items():
            with self.subTest(filename=filename):
                self.assertTrue((EXAMPLES / filename).is_file())
                self.assertTrue(required <= components(EXAMPLES / filename))
                page = json.loads((EXAMPLES / filename).read_text())
                self.assertTrue(
                    any(
                        item["component"] == "Button" and item.get("onClick")
                        for item in page[-1]["updateComponents"]["components"]
                    ),
                    f"{filename} should include an interactive drill-down button",
                )
                update_file = EXAMPLES / filename.replace(".json", "-update.json")
                self.assertTrue(update_file.is_file(), f"missing clicked state: {update_file.name}")
                update_ops = json.loads(update_file.read_text())
                update = next(op["updateComponents"] for op in update_ops if "updateComponents" in op)
                self.assertEqual(update["surfaceId"], page[0]["createSurface"]["surfaceId"])
                self.assertTrue(any(item["id"] == "root" for item in update["components"]))
                self.assertTrue(any(item["id"] != "root" for item in update["components"]))

        readme = (EXAMPLES / "README.md").read_text()
        version = json.loads((ROOT / "plugins/visualise/.claude-plugin/plugin.json").read_text())["version"]
        self.assertIn(f"# Visualise {version}", (ROOT / "README.md").read_text())
        self.assertTrue((EXAMPLES / "agent-task-tracker-progress-update.json").is_file())
        for filename in expected:
            self.assertIn(filename, readme)
        self.assertIn("docs/images/example-agent-task-tracker.png", readme)


if __name__ == "__main__":
    unittest.main()
