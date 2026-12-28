"""Optional maintainer step. See assets/python-paths/type/README.md for the source fonts."""
import argparse
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

from python_paths import LABELS, START, TYPE, family


def build(source, dest, chars, name, weight):
    font = TTFont(source, recalcTimestamp=False)
    points = set(map(ord, chars)) - {0x200c, 0x200d, 0x200f}
    missing = points - font.getBestCmap().keys()
    if missing:
        raise ValueError(f"{name} missing {''.join(map(chr, sorted(missing)))}")

    options = subset.Options()
    options.hinting = False
    options.name_IDs += [13, 14]
    cutter = subset.Subsetter(options)
    cutter.populate(unicodes=points | {0x200c, 0x200d})
    cutter.subset(font)
    if "fvar" in font:
        axis = (450, 800) if name == "manrope" else 510
        axes = {a.axisTag: axis if a.axisTag == "wght" else a.defaultValue
                for a in font["fvar"].axes}
        instantiateVariableFont(font, axes, inplace=True)
    # Give each modified subset its own internal names, including the static faces.
    style = "Bold" if weight == 700 else "Regular"
    family_name = "SenPai " + name
    full = family_name + " " + style
    for key, value in {1: family_name, 2: style, 3: full, 4: full, 6: full.replace(" ", "-")}.items():
        font["name"].setName(value, key, 3, 1, 0x409)
    font.flavor = "woff2"
    dest.parent.mkdir(parents=True, exist_ok=True)
    font.save(dest)


def characters(rows):
    for row in rows:
        yield from row if isinstance(row, str) else characters(row)


def make_fonts(sources, output, extra=None):
    sets = {}
    for lang in LABELS:
        strings = [LABELS[lang], START[lang], (extra or {}).get(lang, [])]
        letters = set(characters(strings))
        letters.update("Python 012")
        letters.update({"fa": "۰۱۲", "ar": "٠١٢"}.get(lang, ""))
        sets.setdefault(family(lang), set()).update(letters)
    for name, letters in sets.items():
        if name == "arabic":
            for weight, style in ((400, "Regular"), (700, "Bold")):
                build(sources / f"Arad-{style}.ttf", output / f"{name}-{weight}.woff2",
                      letters, name, weight)
        else:
            build(sources / f"{name}.ttf", output / f"{name}.woff2", letters, name, None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("sources", type=Path)
    args = parser.parse_args()
    make_fonts(args.sources, TYPE)
