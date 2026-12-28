"""Rebuild the localized Python diagrams for the README guides with Python 3.9+."""

import base64
import json
from functools import lru_cache
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "python-paths"
TYPE = OUT / "type"
LABELS = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
START = json.loads(Path(__file__).with_name("course_start.json").read_text(encoding="utf-8"))
INK = "#151a25"
ROUTES = (
    ("chart", "#ffcb4b", "#fff3c9"),
    ("server", "#86c5ff", "#e0f1ff"),
    ("photos", "#78dabb", "#dcf8ed"),
)

# The drawings share the paper, dark outlines and red plane of learning-path.svg.
ART = """
<defs>
  <pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse">
    <circle cx="4" cy="4" r="1.1" fill="#dccfb9"/>
  </pattern>
  <g id="spark" fill="#ef432d"><path d="M0-15Q0 0 11 0Q0 0 0 15Q0 0-11 0Q0 0 0-15"/></g>
  <g id="plane" stroke-width="2.8" stroke-linejoin="round">
    <path d="M-39-21 41 0-30 23-19 2Z" fill="#ef432d"/>
    <path d="M-19 2 41 0-10 12-30 23Z" fill="#a92822"/>
    <path d="M-19 2 41 0-12-3Z" fill="#fffdf5" stroke-width="1.6"/>
  </g>
"""
PROJECT_ART = """
  <g id="chart" class="sketch">
    <path d="M-79 44H83" stroke-width="4"/>
    <path fill="#fffdf5" d="M-67 44V16h23v28m14 0V2h23v42m14 0v-31h23v31m14 0v-62h23v62Z"/>
    <path fill="#ffb02e" d="M-30 44V2h23v42zm74 0v-62h23v62z"/>
    <path d="M-68-2-20-24 14-9 68-47m-26 5 26-5-9 24" stroke-width="5"/>
    <circle cx="-20" cy="-24" r="6" fill="#ff6447"/><circle cx="14" cy="-9" r="6" fill="#ff6447"/>
    <path d="M-53 34v-9M-16 34V13M21 34v-9M57 34V-8" stroke-width="2"/>
  </g>
  <g id="server" class="sketch">
    <rect x="-85" y="-39" width="103" height="78" rx="8" fill="#fffdf5"/>
    <path d="M-84-19H17M-46-1l-12 11 12 11m24-22 12 11-12 11m-8-25-10 29"/>
    <path d="M-73-29h1m8 0h1m8 0h1" stroke-width="5"/>
    <path d="M19-8h16l-6-6m6 27H19l6 6" stroke="#151a25"/>
    <g fill="#4a8fdb">
      <rect x="42" y="-35" width="52" height="31" rx="6"/>
      <rect x="42" y="6" width="52" height="31" rx="6"/>
    </g>
    <circle cx="55" cy="-19" r="5" fill="#b9ffd9"/><circle cx="55" cy="21" r="5" fill="#b9ffd9"/>
    <path d="M70-19h12M70 21h12"/>
  </g>
  <g id="photos" class="sketch">
    <path fill="#25ad89" d="M-73 37v-59q0-7 7-7h38l12 11h81q8 0 8 8v47Z"/>
    <g transform="rotate(-12)"><path fill="#fffdf5" d="M-50-47H8v65h-58Z"/><path fill="#86c5ff" d="M-42-38H0V0h-42Z"/></g>
    <g transform="rotate(10)"><path fill="#fffdf5" d="M-8-48h69v69H-8Z"/><path fill="#fcb7a5" d="M0-40h53V1H0Z"/>
    <circle cx="13" cy="-28" r="6" fill="#ffdf61" stroke-width="2"/><path d="M0-6l14-10 8 6 14-17L53-7V1H0Z" fill="#27ae85" stroke-width="2"/></g>
    <path fill="#ffc946" d="M-73 44-62-4q1-5 7-5h126q7 0 6 7L65 39q-1 5-7 5Z"/>
    <path d="M-43 9h33M-45 19h19" stroke-width="4"/>
  </g>
"""
STYLE = """
</defs>
<style>
  text { font-family: SenPai, sans-serif; fill: #151a25 }
  .sketch, .line { fill: none; stroke: #151a25; stroke-width: 3; stroke-linejoin: round; stroke-linecap: round }
</style>
"""


def family(lang):
    return {"fa": "arabic", "ar": "arabic", "ja": "notosansjp", "ko": "notosanskr",
            "zh-CN": "notosanssc", "hi": "notosansdevanagari"}.get(lang, "manrope")


@lru_cache(maxsize=None)
def fonts(name):
    # SVG images in GitHub READMEs cannot load external font files.
    faces = [("", "450 800" if name == "manrope" else "500")]
    if name == "arabic":
        faces = [("-400", "400"), ("-700", "700")]
    rules = []
    for suffix, weights in faces:
        raw = (TYPE / f"{name}{suffix}.woff2").read_bytes()
        data = base64.b64encode(raw).decode("ascii")
        rules.append(f'@font-face{{font-family:SenPai;font-weight:{weights};'
                     f'src:url("data:font/woff2;base64,{data}") format("woff2")}}')
    return "\n".join(rules)


def draw_start(svg, labels, mobile, rtl, text, box, art):
    title, unsure, subject, decided, fit, reflect, choice, steps = labels
    width = 540 if mobile else 1080
    mid = width // 2

    def connector(d, dotted=False):
        dash = ' stroke-dasharray="6 8"' if dotted else ""
        flip = f' transform="translate({width} 0) scale(-1 1)"' if rtl else ""
        svg.append(f'<path class="line" d="{d}"{dash}{flip}/>')

    def panel(x, y, w, h, color):
        box(x+4, y+5, w, h, INK)
        box(x, y, w, h, color, stroke=3)

    # The undecided and committed routes bypass the example conversation.
    if mobile:
        connector("M70 52H41Q22 52 22 71V466M22 166H63M22 315H63M22 464H63")
        connector("M270 525v55M270 793v15q0 10 10 10h226q14 0 14 14v159q0 13-13 13H283q-13 0-13 13v19M270 1128v264")
        connector("M260 554l10 10 10-10M260 1014l10 10 10-10")
        options = [(unsure, 0), (decided, 2), (subject, 1)]
    else:
        connector("M540 76V321M192 135v-15q0-16 16-16H872q16 0 16 16v15")
        connector("M192 245v22q0 18-18 18H48q-18 0-18 18V659q0 18 18 18h195")
        connector("M888 245v22q0 18 18 18h126q18 0 18 18V659q0 18-18 18H837")
        connector("M225 668l10 9-10 9M855 668l-10 9 10 9")
        connector("M530 300l10 10 10-10M540 577V630M530 605l10 10 10-10")
        connector("M540 723v10q0 15-15 15H156q-15 0-15 15v12M132 761l9 9 9-9")
        options = [(unsure, 0), (subject, 1), (decided, 2)]

    panel(mid-208, 20, 416, 62, "#fffdf6")
    text(mid, 61, title, 26, 800)
    art("spark", mid-236 if mobile and rtl else mid+236, 46, .8)
    if not mobile:
        art("spark", 151, 59, 1.15)
        art("spark", 173, 40, .5)
        svg.append(f'<g stroke="{INK}">')
        art("plane", 942, 49, 1.1, -14)
        svg.append('</g>')

    for pos, (option, color_id) in enumerate(options):
        x = (33 if rtl else 51) if mobile else 30+346*(2-pos if rtl else pos)
        y = 104+149*pos if mobile else 128
        w = 456 if mobile else 324
        panel(x, y, w, 128, "#fffefa")
        svg.append(f'<path d="M{x} {y+49}v-31q0-18 18-18h{w-36}q18 0 18 18v31Z" '
                   f'fill="{ROUTES[color_id][1]}" stroke="{INK}" stroke-width="3"/>')
        text(x+w//2, y+33, option[0], 24 if mobile else 21, 800)
        for k, line in enumerate(option[1:]):
            text(x+w//2, y+81+30*k, line, 22 if mobile else 20, 500)
        if mobile:
            svg.append(f'<circle cx="{width-22 if rtl else 22}" cy="{y+62}" '
                       f'r="6" stroke="{INK}" stroke-width="3" fill="{ROUTES[color_id][1]}"/>')

    # The dashed branch is a detour by consent. It never gates the brief.
    if mobile:
        x, y, w = 20, 577, 500
        side, top, sw = 50, 837, 440
        connector("M270 806V850", True)
    else:
        x, y, w = (406 if rtl else 74), 323, 600
        side, top, sw = (74 if rtl else 708), 347, 298
        connector("M665 438H722", True)
    panel(x, y, w, 220 if mobile else 252, "#e0f1ff")
    cx = x+w//2
    text(cx, y+34, fit[0], 26, 800)
    for k, line in enumerate(fit[1:]):
        cy = y+(67 if mobile else 74)+(33 if mobile else 38)*k
        reply = k in (1, 4)
        if reply:
            box(x+20, cy-23, w-40, 31, "#fffefa", 15)
        text(cx, cy, line, 20 if mobile else 22, 700 if reply else 500)

    panel(side, top, sw, 153 if mobile else 199, "#ffdfd6")
    text(side+sw//2, top+(36 if mobile else 49), reflect[0], 22, 800)
    for k, line in enumerate(reflect[1:]):
        text(side+sw//2, top+(72+29*k if mobile else 94+32*k), line, 22 if mobile else 19, 500)
    art("spark", side+sw-10, top+5, .95)

    y, w = (1028, 500) if mobile else (626, 582)
    panel(mid-w//2, y, w, 99, "#dcf8ed")
    text(mid, y+40, choice[0], 26, 800)
    text(mid, y+76, choice[1], 22, 500)
    for i, step in enumerate(steps):
        if mobile:
            x, y, w = 74, 1160+72*i, 392
            if i:
                connector(f"M262 {y-16}l8 8 8-8")
        else:
            x, y, w = 21+265*(3-i if rtl else i), 776, 239
            if i:
                connector(f"M{265*i} 801h17m-7-7 7 7-7 7")
        box(x, y, w, 49, "#fffefa", 24, 2.5)
        text(x+w//2, y+32, step, 22 if mobile else 18, 700)


def render(lang, mobile, opening=False):
    project, *paths = LABELS[lang]
    rtl = lang in ("ar", "fa")
    width, height = (480, 814) if mobile else (1080, 596)
    if opening:
        width, height = (540, 1450) if mobile else (1080, 850)
    mid = width // 2
    title = "Python · " + " / ".join(row[0] for row in paths)
    desc = " · ".join(" — ".join(row) for row in paths)
    if opening:
        title, *rows = START[lang]
        desc = " · ".join(" ".join(row) for row in rows)
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description" xml:lang="{lang}">',
        f'<title id="title">{escape(title)}</title><desc id="description">{escape(desc)}</desc>',
        ART, "" if opening else PROJECT_ART,
        STYLE.replace("<style>", "<style>\n" + fonts(family(lang))),
        '<rect width="100%" height="100%" rx="24" fill="#fff8eb"/>',
        '<rect width="100%" height="100%" rx="24" fill="url(#grid)"/>',
    ]

    def text(x, y, label, size, weight=600, align="middle", local=True):
        direction = "rtl" if rtl and local else "ltr"
        svg.append(f'<text direction="{direction}" x="{x}" y="{y}" text-anchor="{align}" '
                   f'font-size="{size}" font-weight="{weight}">{escape(label)}</text>')

    def box(x, y, w, h, color, radius=18, stroke=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
                   f'fill="{color}" stroke="{INK}" stroke-width="{stroke}"/>')

    def art(name, x, y, scale=1, angle=0):
        svg.append(f'<use href="#{name}" transform="translate({x} {y}) scale({scale}) rotate({angle})"/>')

    if opening:
        draw_start(svg, START[lang], mobile, rtl, text, box, art)
        return "\n".join([*svg, "</svg>", ""])

    # Draw the branches behind the root and the illustrations.
    if mobile:
        if rtl:
            svg.append('<g transform="translate(480 0) scale(-1 1)">')
        svg.append('<path class="line" d="M159 48H42Q23 48 23 67V674Q23 683 32 683H59M23 221H60M23 452H60"/>')
        if rtl:
            svg.append('</g>')
    else:
        svg.append('<path class="line" d="M540 76V137M194 137V117Q194 104 207 104H873Q886 104 886 117V137"/>')
        svg.append('<path d="M185 128h18l-9 12Zm346 0h18l-9 12Zm346 0h18l-9 12Z" fill="#151a25"/>')
        svg.append('<path class="line" stroke-dasharray="5 8" d="M723 51Q823 93 841 45C856 2 798 31 846 56Q896 80 950 49"/>')
        for x, y, k in [(102, 52, 1.2), (126, 40, .55), (377, 71, .8), (655, 26, .65)]:
            art("spark", x, y, k)
    box(mid-103, 23, 214, 62, INK, 31)
    box(mid-108, 18, 214, 62, "#fffdf6", 31, 3)
    svg.append(f'<g transform="translate({mid-65} 49)" class="sketch">'
               '<path d="M-13-6l-7 7 7 7M13-6l7 7-7 7M4-13-4 13" stroke-width="5"/></g>')
    text(mid+24, 60, "Python", 34, 800, local=False)
    svg.append(f'<g stroke="{INK}">')
    art("plane", (63 if rtl else width-65) if mobile else 990, 46, .83 if mobile else 1.15, -16)
    svg.append('</g>')

    for i, (row, (icon, accent, tint)) in enumerate(zip(paths, ROUTES)):
        heading, first, second, result = row
        x = (23 if rtl else 48) if mobile else 30 + 346 * (2-i if rtl else i)
        y = 112 + 231*i if mobile else 145
        w, h = (409, 211) if mobile else (324, 426)
        if mobile:
            svg.append(f'<circle cx="{457 if rtl else 23}" cy="{y+109}" r="6" stroke="{INK}" stroke-width="3" fill="{accent}"/>')
        svg.append(f'<g transform="translate({x} {y})">')
        box(5, 6, w, h, INK)
        box(0, 0, w, h, "#fffefa", stroke=3)
        cap = 58 if mobile else 159
        svg.append(f'<path d="M0 {cap}V18Q0 0 18 0H{w-18}Q{w} 0 {w} 18V{cap}Z" '
                   f'fill="{accent}" stroke="{INK}" stroke-width="3"/>')
        if mobile:
            art(icon, 61 if rtl else w-61, 30, .44)
            text(w//2 + (40 if rtl else -40), 38, heading, 25, 800)
        else:
            art(icon, w//2, 65, .94)
            text(w//2, 141, heading, 26, 800)
            art("spark", 49, 42, .76)
            art("spark", 273, 94, .55)

        # Place the step numbers and their rail on the reading edge.
        cx = w-33 if rtl else 33
        y1, y2 = (84, 121) if mobile else (199, 255)
        svg.append(f'<path class="line" d="M{cx} {y1}V{y2}"/>')
        for n, line, cy in [(1, first, y1), (2, second, y2)]:
            svg.append(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{tint}" stroke="{INK}" stroke-width="2"/>')
            digit = {"fa":"۰۱۲", "ar":"٠١٢"}.get(lang, "012")[n]
            text(cx, cy+6, digit, 17, 700)
            text(w-59 if rtl else 59, cy+7, line, 21 if mobile else 19, 500, "start")
        if mobile:
            box(12, 146, w-24, 53, tint, 11)
            text(w//2, 180, result, 21, 700)
        else:
            box(13, 300, w-26, 112, tint, 13)
            text(w//2, 338, project, 17, 600)
            text(w//2, 380, result, 20, 750)
        svg.append("</g>")
    return "\n".join([*svg, "</svg>", ""])


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for locale in LABELS:
        for compact in (False, True):
            for prefix in ("", "start."):
                target = OUT / (prefix + locale + (".mobile.svg" if compact else ".svg"))
                target.write_text(render(locale, compact, opening=bool(prefix)), encoding="utf-8")
