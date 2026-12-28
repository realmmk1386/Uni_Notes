"""Check both README layouts against the translated course and project examples."""
import base64
from html import escape
from pathlib import Path
import re
import unittest
from xml.etree import ElementTree

from tools import python_paths


ROOT = Path(__file__).resolve().parents[1]
GUIDES = {"en": ROOT / "README.md", "fa": ROOT / "README.fa.md"}
GUIDES.update({p.stem.split(".")[1]: p for p in (ROOT / "docs/i18n").glob("README.*.md")})


class GuideDiagrams(unittest.TestCase):
    def test_self_contained_script_fonts(self):
        used = set()
        for lang in GUIDES:
            with self.subTest(lang=lang):
                name = python_paths.family(lang)
                files = list(python_paths.TYPE.glob(name + "*.woff2"))
                self.assertEqual(len(files), 2 if lang in ("ar", "fa") else 1)
                used.update(files)
                svg = python_paths.render(lang, mobile=True)
                encoded = re.findall(r'data:font/woff2;base64,([^"]+)', svg)
                faces = {base64.b64decode(item, validate=True) for item in encoded}
                self.assertEqual(faces, {path.read_bytes() for path in files})
                self.assertTrue(all(face.startswith(b"wOF2") for face in faces))
        self.assertEqual(used, set(python_paths.TYPE.glob("*.woff2")))

    def test_shortcuts_visible_before_faq(self):
        for lang, path in GUIDES.items():
            with self.subTest(lang=lang):
                body = path.read_text(encoding="utf-8")
                self.assertIn('href="#shortcuts"', body)
                intro, section = body.split('<a id="shortcuts"></a>')
                self.assertEqual(intro.count("<details>"), intro.count("</details>"))
                section = section.split('<a id="notebook"></a>')[0]
                self.assertNotIn("<details>", section)
                for command in ("`:progress`", "`:roadmap`", "`●●○`"):
                    self.assertIn(command, section)

    def test_diagrams_match_guides_and_source(self):
        self.assertEqual(set(GUIDES), set(python_paths.LABELS))
        self.assertEqual(set(GUIDES), set(python_paths.START))
        for lang, path in GUIDES.items():
            body = path.read_text(encoding="utf-8").split('<a id="course"></a>')[1]
            course = body.split('<a id="shortcuts"></a>')[0]
            prefix = "" if path.parent == ROOT else "../../"
            for opening in (True, False):
                name = ("start." if opening else "") + lang
                base = prefix + "assets/python-paths/" + name
                with self.subTest(lang=lang, diagram=name):
                    self.assertIn(f'<source media="(max-width: 720px)" srcset="{base}.mobile.svg">', course)
                    for mobile in (False, True):
                        target = python_paths.OUT / (name + (".mobile.svg" if mobile else ".svg"))
                        actual = target.read_text(encoding="utf-8")
                        self.assertEqual(actual, python_paths.render(lang, mobile, opening),
                                         f"Rebuild {target.name} with tools/python_paths.py")
                        root = ElementTree.fromstring(actual)
                        self.assertEqual(root.get("{http://www.w3.org/XML/1998/namespace}lang"), lang)
                        self.assertEqual(int(root.get("height")) > int(root.get("width")), mobile)
                        desc = root.findtext("{*}desc")
                        self.assertTrue(desc)
                        self.assertIn(escape(desc), course.split(f'<img src="{base}.svg"')[1].split('>')[0])
