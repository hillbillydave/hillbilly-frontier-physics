# LaTeX source — version 2.3

`full_paper.tex` is a standalone manuscript with its full bibliography embedded. It requires no separate `.bib`, image files or custom style files. The corresponding PDF and Word reading copies are also included.

## Compile

Use **LuaLaTeX** (recommended) or XeLaTeX, not pdfLaTeX, because the prose contains Unicode mathematical characters. A normal full TeX Live or MiKTeX installation with the generated standard packages is needed. The source selects DejaVu Serif, DejaVu Sans Mono and Latin Modern Math; install those fonts or change the font names in the preamble to locally available Unicode fonts.

From the folder containing `full_paper.tex`:

```bash
lualatex -interaction=nonstopmode -halt-on-error full_paper.tex
lualatex -interaction=nonstopmode -halt-on-error full_paper.tex
```

Two runs populate cross-references and the table of contents. On Overleaf, upload the standalone `.tex`, set it as the main document and select LuaLaTeX.

## Verification and limits

The source was exported and parsed back with Pandoc, preserving all 187 display equations and the added inline notation. No TeX compiler is installed in the production environment, so **LaTeX compilation and its resulting page layout have not been tested**. The supplied PDF was generated from semantic HTML with self-contained MathJax SVG and WeasyPrint; it is not a LaTeX-compiled PDF. Generated LaTeX page count and layout may differ.

To rebuild all formats from the preserved v2.2 manuscript, run the v2.3 `scripts/build_documents.py` entry point identified in the main README. This exports the `.tex` without requiring a TeX compiler. Bibliographic source titles and original source credits remain unchanged.
