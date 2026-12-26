# Standalone LaTeX — checkpoint monograph v3.0

`paper/full_paper.tex` is a standalone article-class source with the monograph's six parts, main chapters, technical appendices and embedded bibliography. No separate `.bib` file is required. The generated section structure follows the numbered manuscript headings rather than claiming a journal-specific template.

## Compile

LuaLaTeX is recommended because the retained technical text includes Unicode symbols. With the required fonts available, run twice from the directory containing the source:

```bash
lualatex full_paper.tex
lualatex full_paper.tex
```

For Overleaf, upload `full_paper.tex`, choose LuaLaTeX and compile. The preamble requests DejaVu Serif, DejaVu Sans Mono and Latin Modern Math; substitute installed equivalents if necessary. No external figure files are needed for the mathematical displays.

## What was and was not verified

The source was exported by Pandoc and parsed back to a mathematical document tree. Math-object counts, standalone structure and the embedded bibliography were checked. No TeX compiler was available in the build environment: compilation, font availability on another system, pagination and LaTeX table layout remain untested.

The supplied PDF was rendered separately using semantic HTML, MathJax self-contained SVG and WeasyPrint. It is not a LaTeX-compiled PDF and has no viewer-side JavaScript requirement. Its pagination need not match either Word or a future LaTeX build.

The final boxed research question is a display in LaTeX/PDF, but an editable bordered prose paragraph in Word. That presentation difference avoids invalid converter-generated Word math markup; it does not change a theorem or formula.

To regenerate all formats, use the v3.0 `scripts/build_documents.py` command in the main README. The frozen v2.3 technical source and current monograph core are included in the archive. Bibliographic source titles retain their historical wording and attribution.
