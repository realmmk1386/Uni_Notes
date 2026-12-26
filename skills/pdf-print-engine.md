# Skill: A4 PDF Print & Pagination Engine

## Engine & Rendering
Use Python `playwright` (Chromium headless) inside `shared/build_pdf.py` to compile the final HTML into A4 PDF.

## Mandatory Print Rules
1. **Wait for Assets:** Before calling `page.pdf()`, explicitly wait for `document.fonts.ready`, all `<img>` tags to finish loading, and KaTeX auto-render to complete (`wait_until="networkidle"` + small safety delay).
2. **Smart Page Breaks:**
   - Apply `break-inside: avoid; page-break-inside: avoid;` to all study boxes (`.box-*`), whiteboard photo cards, SVG diagrams, and formula blocks so nothing ever splits awkwardly across two pages.
   - Apply `break-after: avoid;` to all headings (`h1, h2, h3`) so a title never sits orphaned at the bottom of a page.
3. **Margins & Running Headers/Footers:**
   - Set `@page { size: A4; margin: 18mm 15mm 20mm 15mm; }`.
   - Use Playwright's `display_header_footer=True` to add a minimal, elegant header (course name in Vazirmatn) and footer (Persian page numbers `صفحه X از Y`).
4. **Auto Cover & TOC:** Dynamically generate a full-bleed fantasy-academic Cover Page (page 1) and an automatic Table of Contents listing all sessions and major headings (page 2), followed by `page-break-after: always`.