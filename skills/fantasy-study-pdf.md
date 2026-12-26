# Skill: Fantasy Arcane-Academic Persian PDF Designer

## Aesthetic & Theme ("Modern Arcane Academy")
Design an enchanting, visually engaging fantasy-academic study guide that feels like a clean, modern illustrated grimoire / sci-fantasy academy handbook — vibrant enough to make studying addictive, yet ultra-clean and easy on the eyes for long reading sessions.

## Technical Requirements
- **RTL & Fonts:** `dir="rtl"` on HTML. Load `Vazirmatn` (weights 300–800) from Google Fonts for Persian, and `KaTeX` (auto-render) for all math/chemical formulas (always `dir="ltr"`).
- **PDF Engine:** Convert HTML to PDF using Python `playwright` (Chromium) with `format="A4"`, `print_background=True`, and wait for fonts + KaTeX to finish rendering before printing.

## Visual Palette & Components (in `shared/style.css`)
- **Page Canvas:** Soft warm parchment/ivory tint (`#FBF9F5`) with subtle ornamental corner borders (thin gold `#D4AF37` or muted violet `#7C3AED` hairlines), keeping text crisp in deep ink (`#1E1B2E`).
- **Headers:** Fantasy-styled section banners with subtle gradients (Deep Indigo `#312E81` to Royal Plum `#581C87`), gold accent underline, and decorative Unicode/SVG emblems (✦, ❖, ⚗️, ⚡).
- **Color-Coded Study Boxes (with rounded corners, soft drop shadows, `break-inside: avoid`):**
  1. `.box-concept` (**📜 کتیبه دانش / تعریف علمی**): Soft Royal Blue (`#EEF2FF`), `#4F46E5` right border.
  2. `.box-formula` (**✨ طلسم فرمول / رابطه کلیدی**): Soft Violet-Gold (`#F5F3FF`), `#7C3AED` border, centered large KaTeX formula with variable legend below.
  3. `.box-prereq` (**🗝️ کلید پایه — یادآوری دبیرستان و راهنمایی**): Warm Golden Amber (`#FFFBEB`), `#D97706` right border. Designed to feel like a helpful side-quest tip.
  4. `.box-example` (**⚔️ میدان تمرین / مثال حل‌شده**): Soft Emerald (`#ECFDF5`), `#059669` right border, step-by-step numbered solution.
  5. `.box-tip` (**🔮 راز تخته استاد / نکته امتحانی**): Soft Rose-Magenta (`#FDF2F8`), `#DB2777` right border.
- **Whiteboard Photo Cards:** Framed like illustrated plates (`border: 2px solid #E2D9C8`, `border-radius: 14px`, soft shadow, `max-width: 88%`, centered, `break-inside: avoid`).
- **Inline SVG Diagrams:** Styled with the same indigo/gold/emerald palette, crisp strokes, and `Vazirmatn` font so Persian labels render flawlessly.
- **Cover Page & Auto TOC:** Generated dynamically by `build_pdf.py` with a fantasy title banner, course name, session list, and clean page breaks (`page-break-after: always`).