#!/usr/bin/env python3
"""
Uni_Notes Modular PDF Builder
-----------------------------
Compiles all `sessions/s*.html` files in a course folder into a single,
A4 print-ready fantasy-academic PDF using Playwright (Chromium) + KaTeX.

Usage:
    python shared/build_pdf.py Physics1
    python shared/build_pdf.py Chemistry1 --title "شیمی عمومی ۱"
    python shared/build_pdf.py Physics1 --keep-html
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import List, Optional, Tuple

from playwright.sync_api import sync_playwright

SHARED_DIR = Path(__file__).resolve().parent
ROOT_DIR = SHARED_DIR.parent
STYLE_CSS_PATH = SHARED_DIR / "style.css"

PERSIAN_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")

DEFAULT_COURSES = {
    "physics1": {
        "title": "فیزیک عمومی ۱",
        "subtitle": "جزوه جامع و خودآموز • رمزگشایی تخته استاد، پیش‌نیازهای پایه و حل تشریحی مسائل",
        "code": "PHYS 101",
    },
    "physics2": {
        "title": "فیزیک عمومی ۲",
        "subtitle": "جزوه جامع الکتریسیته و مغناطیس • درس‌نامه کامل، نمودارهای برداری و مسائل حل‌شده",
        "code": "PHYS 102",
    },
    "chemistry1": {
        "title": "شیمی عمومی ۱",
        "subtitle": "جزوه جامع و خودآموز • ساختار ماده، استوکیومتری، پیوندها و واکنش‌های شیمیایی",
        "code": "CHEM 101",
    },
}


@dataclass
class HeadingItem:
    anchor_id: str
    title: str


@dataclass
class SessionData:
    index: int
    filename: str
    session_label: str
    anchor_id: str
    title: str
    body_html: str
    extra_styles: str = ""
    headings: List[HeadingItem] = field(default_factory=list)


def to_persian_digits(value: int | str) -> str:
    return str(value).translate(PERSIAN_DIGITS)


def natural_sort_key(path: Path) -> List[object]:
    parts = re.split(r"(\d+)", path.stem.lower())
    return [int(part) if part.isdigit() else part for part in parts]


def strip_html_tags(raw_html: str) -> str:
    text = re.sub(r"<[^>]+>", " ", raw_html)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def resolve_course_dir(course_arg: str) -> Path:
    candidate = Path(course_arg)
    if candidate.name == course_arg:
        nested = ROOT_DIR / "Courses" / course_arg
        if nested.is_dir():
            return nested.resolve()
    if candidate.is_dir():
        return candidate.resolve()
    under_root = ROOT_DIR / course_arg
    if under_root.is_dir():
        return under_root.resolve()
    raise FileNotFoundError(
        f"Course folder '{course_arg}' not found (checked '{candidate}' and '{under_root}')."
    )


def load_course_metadata(
    course_dir: Path, title_override: Optional[str], subtitle_override: Optional[str]
) -> dict:
    key = course_dir.name.lower()
    meta = dict(
        DEFAULT_COURSES.get(
            key,
            {
                "title": course_dir.name,
                "subtitle": "جزوه جامع و خودآموز دانشگاهی • درس‌نامه ساختاریافته و حل مسائل",
                "code": course_dir.name.upper(),
            },
        )
    )

    course_json = course_dir / "course.json"
    if course_json.is_file():
        try:
            loaded = json.loads(course_json.read_text(encoding="utf-8"))
            if isinstance(loaded, dict):
                meta.update({k: v for k, v in loaded.items() if v})
        except (OSError, json.JSONDecodeError) as exc:
            print(f"[WARNING] Could not parse {course_json}: {exc}", file=sys.stderr)

    if title_override:
        meta["title"] = title_override
    if subtitle_override:
        meta["subtitle"] = subtitle_override
    return meta


def discover_session_files(course_dir: Path) -> List[Path]:
    sessions_dir = course_dir / "sessions"
    if not sessions_dir.is_dir():
        raise FileNotFoundError(f"Sessions directory not found: {sessions_dir}")

    files = [
        p
        for p in sessions_dir.iterdir()
        if p.is_file()
        and p.suffix.lower() == ".html"
        and p.name.lower().startswith("s")
        and not p.name.startswith((".", "_"))
    ]
    files.sort(key=natural_sort_key)
    return files


def extract_html_parts(raw_html: str) -> Tuple[str, str, Optional[str]]:
    """Return (body_html, extra_head_styles, html_title) from a full doc or fragment."""
    title_match = re.search(r"<title[^>]*>(.*?)</title>", raw_html, re.IGNORECASE | re.DOTALL)
    html_title = strip_html_tags(title_match.group(1)) if title_match else None

    style_blocks = re.findall(r"<style[^>]*>.*?</style>", raw_html, re.IGNORECASE | re.DOTALL)
    extra_styles = "\n".join(style_blocks)

    body_match = re.search(r"<body[^>]*>(.*)</body>", raw_html, re.IGNORECASE | re.DOTALL)
    if body_match:
        body_html = body_match.group(1).strip()
    else:
        # Remove head-only tags if fragment accidentally included them without <body>
        body_html = re.sub(r"<style[^>]*>.*?</style>", "", raw_html, flags=re.IGNORECASE | re.DOTALL).strip()

    return body_html, extra_styles, html_title


def rewrite_image_paths(body_html: str, session_file: Path) -> str:
    """Resolve local relative <img src="..."> paths against session_file.parent to file:// URIs."""
    img_pattern = re.compile(r'(<img\b[^>]*?\bsrc\s*=\s*)(["\'])([^"\']+)\2', re.IGNORECASE)

    def _replace(match: re.Match[str]) -> str:
        prefix, quote, src = match.group(1), match.group(2), match.group(3).strip()
        if src.startswith(("http://", "https://", "data:", "file://", "#")):
            return match.group(0)

        resolved = (session_file.parent / src).resolve()
        if resolved.is_file():
            return f"{prefix}{quote}{resolved.as_uri()}{quote}"

        print(
            f"[WARNING] Missing image in {session_file.name}: '{src}' (expected at {resolved})",
            file=sys.stderr,
        )
        return match.group(0)

    return img_pattern.sub(_replace, body_html)


def extract_session_number(path: Path, fallback_index: int) -> str:
    match = re.search(r"(\d+)", path.stem)
    num = int(match.group(1)) if match else fallback_index
    return f"جلسه {to_persian_digits(num)}"


def process_headings_and_title(
    body_html: str, session_index: int, fallback_title: str
) -> Tuple[str, str, List[HeadingItem]]:
    """Extract session title, ensure h2 headings have anchor IDs, and collect TOC items."""
    h1_match = re.search(r"<h1\b[^>]*>(.*?)</h1>", body_html, re.IGNORECASE | re.DOTALL)
    if h1_match:
        session_title = strip_html_tags(h1_match.group(1)) or fallback_title
    else:
        session_title = fallback_title

    headings: List[HeadingItem] = []
    h2_counter = 0
    h2_pattern = re.compile(r"(<h2\b([^>]*)>)(.*?)(</h2>)", re.IGNORECASE | re.DOTALL)

    def _replace_h2(match: re.Match[str]) -> str:
        nonlocal h2_counter
        h2_counter += 1
        open_tag, attrs, inner, close_tag = (
            match.group(1),
            match.group(2),
            match.group(3),
            match.group(4),
        )
        clean_title = strip_html_tags(inner)
        id_match = re.search(r'\bid\s*=\s*(["\'])([^"\']+)\1', attrs, re.IGNORECASE)
        if id_match:
            anchor_id = id_match.group(2)
        else:
            anchor_id = f"sec-{session_index}-{h2_counter}"
            open_tag = f'<h2 id="{anchor_id}"{attrs}>'

        if clean_title:
            headings.append(HeadingItem(anchor_id=anchor_id, title=clean_title))
        return f"{open_tag}{inner}{close_tag}"

    updated_body = h2_pattern.sub(_replace_h2, body_html)
    return updated_body, session_title, headings


def load_sessions(session_files: List[Path]) -> List[SessionData]:
    sessions: List[SessionData] = []
    for idx, path in enumerate(session_files, start=1):
        raw = path.read_text(encoding="utf-8")
        body_html, extra_styles, html_title = extract_html_parts(raw)
        body_html = rewrite_image_paths(body_html, path)
        session_label = extract_session_number(path, idx)
        fallback_title = html_title or f"{session_label} ({path.stem})"
        updated_body, session_title, headings = process_headings_and_title(
            body_html, idx, fallback_title
        )
        sessions.append(
            SessionData(
                index=idx,
                filename=path.name,
                session_label=session_label,
                anchor_id=f"session-{idx}",
                title=session_title,
                body_html=updated_body,
                extra_styles=extra_styles,
                headings=headings,
            )
        )
    return sessions


def build_cover_html(meta: dict, sessions: List[SessionData]) -> str:
    session_count_fa = to_persian_digits(len(sessions))
    course_title = html.escape(meta["title"])
    course_subtitle = html.escape(meta["subtitle"])
    course_code = html.escape(meta.get("code", ""))

    return f"""
<section class="cover-page" aria-label="صفحه جلد">
  <div class="cover-frame">
    <div class="cover-top-badge">
      <span>✦</span>
      <span>آکادمی علوم پایه • جزوه جامع خودآموز</span>
      <span>✦</span>
    </div>

    <div class="cover-emblem">
      <svg width="110" height="110" viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <defs>
          <linearGradient id="crestGrad" x1="0%" y1="0%" x2="100%" y2="100%">
            <stop offset="0%" stop-color="#312E81"/>
            <stop offset="100%" stop-color="#581C87"/>
          </linearGradient>
        </defs>
        <circle cx="60" cy="60" r="54" fill="none" stroke="#D4AF37" stroke-width="2" stroke-dasharray="5 3"/>
        <circle cx="60" cy="60" r="46" fill="url(#crestGrad)" stroke="#7C3AED" stroke-width="2"/>
        <ellipse cx="60" cy="60" rx="34" ry="13" transform="rotate(30 60 60)" fill="none" stroke="#FDE68A" stroke-width="1.6" opacity="0.85"/>
        <ellipse cx="60" cy="60" rx="34" ry="13" transform="rotate(-30 60 60)" fill="none" stroke="#C4B5FD" stroke-width="1.6" opacity="0.85"/>
        <ellipse cx="60" cy="60" rx="34" ry="13" transform="rotate(90 60 60)" fill="none" stroke="#FDE68A" stroke-width="1.4" opacity="0.7"/>
        <circle cx="60" cy="60" r="6" fill="#D4AF37"/>
        <path d="M60 12 L63 22 L60 19 L57 22 Z" fill="#D4AF37"/>
        <path d="M60 108 L63 98 L60 101 L57 98 Z" fill="#D4AF37"/>
      </svg>
    </div>

    <div class="cover-banner">
      <div class="cover-course-code" dir="ltr">{course_code}</div>
      <h1 class="cover-title">{course_title}</h1>
      <p class="cover-subtitle">{course_subtitle}</p>
    </div>

    <div class="cover-divider">❖ ✦ ❖</div>

    <div class="cover-meta-grid">
      <div class="cover-meta-card">
        <div class="cover-meta-label">تعداد جلسات گردآوری‌شده</div>
        <div class="cover-meta-value">{session_count_fa} جلسه</div>
      </div>
      <div class="cover-meta-card">
        <div class="cover-meta-label">قالب و استاندارد چاپ</div>
        <div class="cover-meta-value" dir="ltr">A4 • Arcane Academic</div>
      </div>
      <div class="cover-meta-card">
        <div class="cover-meta-label">ساختار آموزشی</div>
        <div class="cover-meta-value">صفر تا صد + تخته استاد</div>
      </div>
    </div>

    <div class="cover-legend">
      <p class="cover-legend-title">راهنمای جعبه‌های دانشی در این جزوه</p>
      <div class="cover-legend-items">
        <span>📜 کتیبه دانش (تعریف علمی)</span>
        <span>✨ طلسم فرمول (روابط کلیدی)</span>
        <span>🗝️ کلید پایه (یادآوری دبیرستان)</span>
        <span>⚔️ میدان تمرین (مثال حل‌شده)</span>
        <span>🔮 راز تخته استاد (نکته امتحانی)</span>
      </div>
    </div>

    <div class="cover-footer">
      ساخته‌شده با موتور ماژولار جزوه‌سازی Uni_Notes • رندر دقیق ریاضی KaTeX و فونت Vazirmatn
    </div>
  </div>
</section>
""".strip()


def build_toc_html(sessions: List[SessionData]) -> str:
    cards: List[str] = []
    for session in sessions:
        sub_items = ""
        if session.headings:
            links = "\n".join(
                f'<li><a href="#{html.escape(h.anchor_id)}">{html.escape(h.title)}</a></li>'
                for h in session.headings
            )
            sub_items = f'<ul class="toc-sublist">{links}</ul>'

        cards.append(
            f"""
<div class="toc-session-card">
  <div class="toc-session-header">
    <a class="toc-session-link" href="#{html.escape(session.anchor_id)}">
      <span class="toc-session-num">{html.escape(session.session_label)}</span>
      <span>{html.escape(session.title)}</span>
    </a>
  </div>
  {sub_items}
</div>
""".strip()
        )

    cards_html = "\n".join(cards)
    return f"""
<section class="toc-page" aria-label="فهرست مطالب">
  <div class="toc-banner">
    <h1>❖ فهرست مطالب و نقشه یادگیری</h1>
    <span class="toc-badge">{to_persian_digits(len(sessions))} جلسه</span>
  </div>
  <div class="toc-list">
    {cards_html}
  </div>
</section>
""".strip()


def build_sessions_html(sessions: List[SessionData]) -> str:
    blocks: List[str] = []
    for session in sessions:
        blocks.append(
            f"""
<article class="session-section" id="{html.escape(session.anchor_id)}" data-session-file="{html.escape(session.filename)}">
  {session.body_html}
</article>
""".strip()
        )
    return "\n".join(blocks)


def compile_full_html(meta: dict, sessions: List[SessionData]) -> str:
    if not STYLE_CSS_PATH.is_file():
        raise FileNotFoundError(f"Shared stylesheet not found: {STYLE_CSS_PATH}")

    style_uri = STYLE_CSS_PATH.resolve().as_uri()
    extra_styles = "\n".join(s.extra_styles for s in sessions if s.extra_styles)
    cover_html = build_cover_html(meta, sessions)
    toc_html = build_toc_html(sessions)
    sessions_html = build_sessions_html(sessions)
    doc_title = html.escape(meta["title"])

    return f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{doc_title}</title>

  <!-- Vazirmatn Font (weights 300-800) -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">

  <!-- KaTeX Stylesheet -->
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">

  <!-- Shared Arcane-Academic Stylesheet -->
  <link rel="stylesheet" href="{style_uri}">
  {extra_styles}
</head>
<body>
  <div class="page-ornaments" aria-hidden="true">
    <span class="corner corner-tr"></span>
    <span class="corner corner-tl"></span>
    <span class="corner corner-br"></span>
    <span class="corner corner-bl"></span>
  </div>

  {cover_html}
  {toc_html}
  {sessions_html}

  <!-- KaTeX Scripts -->
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous"></script>
  <script>
    (function () {{
      function finalizeMath() {{
        if (typeof renderMathInElement === "function") {{
          renderMathInElement(document.body, {{
            delimiters: [
              {{ left: "$$", right: "$$", display: true }},
              {{ left: "$", right: "$", display: false }},
              {{ left: "\\\\(", right: "\\\\)", display: false }},
              {{ left: "\\\\[", right: "\\\\]", display: true }}
            ],
            throwOnError: false,
            strict: false
          }});
          document.querySelectorAll(".katex, .katex-display").forEach(function (el) {{
            el.setAttribute("dir", "ltr");
          }});
        }}
        window.__katexReady = true;
      }}

      if (document.readyState === "loading") {{
        document.addEventListener("DOMContentLoaded", finalizeMath);
      }} else {{
        finalizeMath();
      }}
    }})();
  </script>
</body>
</html>
"""


def build_header_footer_templates(course_title: str) -> Tuple[str, str]:
    escaped_title = html.escape(course_title)
    header_template = f"""
    <div style="width:100%; font-family:'Vazirmatn','Tahoma',sans-serif; font-size:8pt; color:#6E6784;
                padding:0 15mm 4px 15mm; border-bottom:0.75px solid #E2D9C8;
                display:flex; justify-content:space-between; align-items:center; direction:rtl;">
      <span style="font-weight:700; color:#312E81;">✦ {escaped_title}</span>
      <span style="color:#7C3AED;">جزوه جامع خودآموز</span>
    </div>
    """.strip()

    footer_template = """
    <div style="width:100%; font-family:'Vazirmatn','Tahoma',sans-serif; font-size:8.5pt; color:#6E6784;
                padding:4px 15mm 0 15mm; border-top:0.75px solid #E2D9C8;
                display:flex; justify-content:center; align-items:center; direction:rtl;">
      <span>صفحه <span class="pageNumber"></span> از <span class="totalPages"></span></span>
    </div>
    """.strip()
    return header_template, footer_template


def render_pdf(compiled_html_path: Path, output_pdf_path: Path, course_title: str) -> None:
    header_template, footer_template = build_header_footer_templates(course_title)

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        try:
            page = browser.new_page()
            page.goto(compiled_html_path.resolve().as_uri(), wait_until="networkidle", timeout=60000)

            # Wait for Google Fonts (Vazirmatn)
            page.evaluate("() => document.fonts.ready")

            # Wait for all <img> tags to finish loading
            page.evaluate(
                """() => Promise.all(
                    Array.from(document.images).map(img =>
                        img.complete ? Promise.resolve() : new Promise(res => {
                            img.addEventListener('load', res, { once: true });
                            img.addEventListener('error', res, { once: true });
                        })
                    )
                )"""
            )

            # Wait for KaTeX auto-render completion
            try:
                page.wait_for_function("() => window.__katexReady === true", timeout=15000)
            except Exception:
                print("[WARNING] Timed out waiting for KaTeX readiness flag.", file=sys.stderr)

            # Small safety delay for final layout settling
            page.wait_for_timeout(450)

            page.pdf(
                path=str(output_pdf_path),
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
                display_header_footer=True,
                header_template=header_template,
                footer_template=footer_template,
            )
        finally:
            browser.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build an A4 Fantasy-Academic PDF from a course's sessions/s*.html files."
    )
    parser.add_argument(
        "course",
        help="Course folder name under Uni_Notes/Courses (e.g. Physics1, Chemistry1) or path to course directory.",
    )
    parser.add_argument("--title", help="Override Persian course title on the cover & header.")
    parser.add_argument("--subtitle", help="Override subtitle on the cover page.")
    parser.add_argument(
        "--keep-html",
        action="store_true",
        help="Keep the intermediate compiled HTML file instead of deleting it.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        course_dir = resolve_course_dir(args.course)
        session_files = discover_session_files(course_dir)
    except FileNotFoundError as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        return 1

    if not session_files:
        print(
            f"[ERROR] No 's*.html' files found inside '{course_dir / 'sessions'}'.",
            file=sys.stderr,
        )
        return 1

    meta = load_course_metadata(course_dir, args.title, args.subtitle)
    sessions = load_sessions(session_files)
    full_html = compile_full_html(meta, sessions)

    compiled_html_path = course_dir / (
        f"{course_dir.name}_compiled.html" if args.keep_html else ".build_compiled.html"
    )
    output_pdf_path = course_dir / f"{course_dir.name}_Full.pdf"

    print(f"Building PDF for '{course_dir.name}' ({len(sessions)} session(s))...")
    for s in sessions:
        print(f"  - {s.filename}: {s.title} ({len(s.headings)} subsections)")

    compiled_html_path.write_text(full_html, encoding="utf-8")
    try:
        render_pdf(compiled_html_path, output_pdf_path, meta["title"])
    finally:
        if not args.keep_html and compiled_html_path.exists():
            compiled_html_path.unlink()

    print(f"[OK] Saved PDF: {output_pdf_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
