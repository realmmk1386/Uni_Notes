"""Read one Uni_Notes source as plain text, without loading assets or executing JS."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def sources(root, course):
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", course):
        raise ValueError("Invalid course name")
    folder = root / "Courses" / course
    if not folder.exists() and not folder.is_symlink():
        folder = root / course  # Support older checkouts.
    if folder.resolve() != folder or not folder.is_dir():
        raise ValueError("Unknown or linked course folder")
    files = {}
    for pattern in ("sessions/s*.html", "chapter*/Chapter*-Complete.html"):
        for path in folder.glob(pattern):
            if path.resolve() != path or not path.is_file():
                continue
            key = path.stem if path.parent.name == "sessions" else path.parent.name
            if re.fullmatch(r"(?:s|chapter)[0-9]+", key):
                if key.startswith("chapter") and path.stem.lower() != key + "-complete":
                    continue
                files[key] = path
    return dict(sorted(files.items(), key=lambda k: (k[0].startswith("chapter"),
                                                     int(re.search(r"[0-9]+", k[0])[0]))))


class Outline(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = None

    def handle_starttag(self, tag, attrs):
        if self.skip:
            return
        if tag in ("script", "style", "svg", "head", "template", "nav"):
            self.skip = tag
        elif tag in ("h1", "h2", "h3"):
            self.parts.append([])
        elif tag in ("br", "p", "li", "tr", "div", "td", "th") and self.parts:
            self.parts[-1].append("\n")

    def handle_endtag(self, tag):
        if tag == self.skip:
            self.skip = None
        elif not self.skip and self.parts and tag in ("h1", "h2", "h3"):
            self.parts[-1].append("\n")

    def handle_data(self, data):
        if self.parts and not self.skip:
            self.parts[-1].append(data)

    def sections(self):
        for part in self.parts:
            yield "\n".join(line.strip() for line in "".join(part).splitlines() if line.strip())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("course")
    parser.add_argument("source", nargs="?")
    parser.add_argument("section", nargs="?", type=int)
    args = parser.parse_args()
    try:
        files = sources(ROOT, args.course)
        if not files:
            parser.error("No session or chapter HTML found")
        if not args.source:
            for key, path in files.items():
                print(key, path.relative_to(ROOT))
            return
        if args.source not in files:
            parser.error("Choose one of " + ", ".join(files))
        outline = Outline()
        outline.feed(files[args.source].read_text(encoding="utf-8"))
        outline.close()
        sections = list(outline.sections())
        if args.section is None:
            for i, body in enumerate(sections, 1):
                print(i, body.partition("\n")[0])
        elif 1 <= args.section <= len(sections):
            print(sections[args.section - 1])
        else:
            parser.error("Unknown section")
    except (ValueError, OSError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
