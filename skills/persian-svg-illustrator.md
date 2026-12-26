# Skill: Persian Scientific SVG Illustrator

## Goal
Create crisp, publication-grade inline `<svg>` diagrams for physics and chemistry (kinematics graphs x-t/v-t/a-t, vector decomposition, free-body diagrams, unit conversion ladders, atomic models) that match the Arcane-Academic theme.

## Strict Rules
1. **No External Plotting Libraries:** Never use Matplotlib/Seaborn for Persian labels. Always generate clean, semantic inline `<svg viewBox="0 0 W H" width="100%">`.
2. **Persian Typography inside SVG:**
   - Always set `font-family="Vazirmatn, sans-serif"` on all `<text>` elements.
   - Use `direction="rtl"` and `unicode-bidi="plaintext"` for Persian labels.
   - Use clean Latin symbols (`x`, `t`, `v`, `a`, `θ`, `m/s²`) with `direction="ltr"` for axis variables and units.
3. **Zero Text Overlap:** Maintain at least `16px` padding between axis labels, tick numbers, curves, and annotations. Use subtle white/ivory halo (`paint-order: stroke; stroke: #FBF9F5; stroke-width: 4px;`) behind text that sits near gridlines.
4. **Visual Polish:**
   - Use smooth `<path>` curves, sharp `<marker>` arrowheads for vectors/axes, dashed helper lines (`stroke-dasharray="4 4"`), and shaded areas (e.g., area under a v-t graph = displacement) using translucent theme colors (`rgba(124, 58, 237, 0.15)`).