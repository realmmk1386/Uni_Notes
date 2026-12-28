# Diagram type

The diagrams embed local WOFF2 subsets so each desktop and mobile SVG works on its own. The "SenPai" family names identify modified subsets. The originals are available under the [SIL Open Font License](OFL.txt).

| Script | Source | Filename expected by the subset tool |
| --- | --- | --- |
| Persian and Arabic | [Arad 2.500](https://github.com/MohamadDarvishi/Arad) | `Arad-Regular.ttf`, `Arad-Bold.ttf` |
| English, Spanish, French, German, Portuguese and Turkish | [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope) | `manrope.ttf` |
| Hindi | [Noto Sans Devanagari](https://github.com/google/fonts/tree/main/ofl/notosansdevanagari) | `notosansdevanagari.ttf` |
| Simplified Chinese | [Noto Sans SC](https://github.com/google/fonts/tree/main/ofl/notosanssc) | `notosanssc.ttf` |
| Japanese | [Noto Sans JP](https://github.com/google/fonts/tree/main/ofl/notosansjp) | `notosansjp.ttf` |
| Korean | [Noto Sans KR](https://github.com/google/fonts/tree/main/ofl/notosanskr) | `notosanskr.ttf` |

For text changes, download the source TTFs into a separate directory. Use the variable versions of Manrope and Noto Sans. In a separate environment with fontTools 4.60.2 and Brotli 1.1.0, run `python3 tools/subset_diagram_fonts.py /path/to/sources` before rebuilding the diagrams. Layout-only changes use the checked-in subsets with no extra dependencies.
