"""Keep the two optional course views consistent across tutor and learner guides."""
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]
SHORTCUTS = {":progress", ":roadmap"}


class Shortcuts(unittest.TestCase):
    def test_chat_and_workspace_share_the_visual_rules(self):
        def rules(name):
            body = (ROOT / name).read_text(encoding="utf-8")
            return body.split("## Course views\n", 1)[1].split(
                "Viewing either report leaves the lesson, permissions and pending work unchanged.", 1)[0]

        guide = rules("teaching/ROUTE.md")
        self.assertEqual(guide, rules("adapters/CHAT.md"))
        for mark in ("●", "○", "◐", "✓", "▶", "↷"):
            self.assertIn(mark, guide)

    def test_only_two_course_shortcuts(self):
        for name in ("AGENTS.md", "teaching/ROUTE.md", "adapters/CHAT.md",
                     "docs/SKILL-DESIGN.md", "README.md", "README.fa.md", "adapters/STARTER.md"):
            with self.subTest(path=name):
                body = (ROOT / name).read_text(encoding="utf-8")
                self.assertEqual(set(re.findall(r"`([:/][a-z-]+)\b", body)), SHORTCUTS)

    def test_localized_guides_and_host_commands(self):
        for path in (ROOT / "docs/i18n").glob("README.*.md"):
            with self.subTest(path=path.name):
                text = path.read_text(encoding="utf-8")
                self.assertEqual(set(re.findall(r"`([:/][a-z-]+)\b", text)), SHORTCUTS)
        # This one belongs to OpenCode, outside the Academy vocabulary.
        self.assertIn("`/models`", (ROOT / "adapters/README.md").read_text(encoding="utf-8"))
