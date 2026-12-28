import subprocess
import tempfile
import unittest
from pathlib import Path

from tools.uni_notes import Outline, sources


class UniNotes(unittest.TestCase):
    def test_order_and_scope(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            for name in ("sessions/s10.html", "sessions/s2.html", "sessions/temp.html",
                         "chapter04/Chapter04-Complete.html", "raw/s01.html"):
                path = root / "Courses" / "Demo1" / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.touch()
            self.assertEqual(list(sources(root, "Demo1")), ["s2", "s10", "chapter04"])
            with self.assertRaises(ValueError):
                sources(root, "../Demo1")

    def test_sections(self):
        outline = Outline()
        outline.feed("<h1>درس</h1><script>alert()</script><h2>جرم</h2>"
                     "<p>$m=2$ &amp; $v=3$</p><svg><text>hidden</text></svg>")
        self.assertEqual(list(outline.sections()), ["درس", "جرم\n$m=2$ & $v=3$"])

    def test_local_files_ignored(self):
        names = ["Courses/Example1/summary.md", "Courses/New1/raw/photo.jpg",
                 "Chemistry1/books/book.pdf", "Physics1/raw/photo.jpg", "Math1/summary.md",
                 "New1/sessions/s01.html", "New1/chapter03/Chapter03-Complete.html",
                 "Academy/Courses/math1/NEXT.md", "PROJECT_HANDOFF.md", "Boards/board-test.png"]
        result = subprocess.check_output(["git", "check-ignore", "--no-index", *names],
                                         cwd=Path(__file__).resolve().parents[1], text=True)
        self.assertEqual(result.splitlines(), names)
