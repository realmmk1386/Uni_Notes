# Skill: Persian RTL & Math Quality Audit

## Self-Check Checklist (Run before finalizing any session)
1. **Bidi & Sign Check:** Ensure negative numbers (`-9.8`), intervals, units (`m/s²`), and inline math (`$v = v_0 + at$`) are strictly wrapped in `dir="ltr"` or KaTeX delimiters so minus signs never jump to the wrong side in Persian sentences.
2. **Parentheses & Mixed Text:** Check that English terms inside Persian sentences (e.g., `(Dimensional Analysis)`) do not break punctuation alignment.
3. **Image Path Verification:** Confirm every `<img src="...">` points to an actual existing file inside `../raw/...` with exact case-sensitive filename.
4. **KaTeX Syntax Audit:** Verify there are no unclosed `$` or `$$` blocks, no raw LaTeX leaking as plain text, and no Persian words accidentally placed inside math mode without `\text{...}`.
5. **Overflow Check:** Ensure wide equations use `overflow-x: visible` with proper scaling or multi-line `\begin{aligned}` so nothing gets clipped on A4 width.