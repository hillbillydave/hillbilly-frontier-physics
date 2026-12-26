# v4.7 source-format build kit

**Author and Framework Developer: David E. Blackwell.** This is a limited format-build kit, not the full research-program archive or a public software release.

## Contents and independence

`full_paper.md` is the final edition source. Four builder scripts produce PDF, DOCX and standalone TeX directly from it. No sibling edition, assembler, cohort data, reserved outcomes or numerical verification suite is required. Do not run the historical edition-reconstruction script: it is deliberately not included.

## Dependencies

Provide Python 3 with the packages in `requirements-observed.txt`, Node.js with the packages in `package.json`, Pandoc, and the native WeasyPrint stack (including its required font/text libraries). The observed runtime used Python 3.14.4, Node 22, DejaVu Serif/Sans/Sans Mono fonts and the existing Linux sandbox. Availability on another platform and a fresh installation have not been tested. Dependency declarations are not vendored dependencies or an installation guarantee.

When using Co-scientist, install missing packages through its supported `cos-install` mechanism; this kit does not install anything automatically. Outside Co-scientist, provision these dependencies using your environment's supported package tooling. Do not assume a ZIP bundles the dependencies.

## Run and outputs

From the extracted kit folder run `python3 scripts/build_documents.py` after verifying `SHA256SUMS.json`. Outputs are `full_paper.pdf`, `full_paper.docx`, `full_paper.tex`, build logs and document-check JSONs in that folder. The builder locates manuscript files relative to itself, not a sibling edition.

- `render_math.cjs` first resolves ordinary local Node packages. For an existing nonstandard dependency location, optional `COS_MATHJAX_PACKAGE` is the **absolute path to a package.json** from which MathJax can be resolved. Its workspace fallback is only a sandbox convenience, not a portable dependency.
- Optional `COS_WORD_VALIDATOR` is the path to a compatible full Word-schema validator script. If no validator is available, XML parsing and math-property repairs still run, but `Word_schema_validation_pass` is **null**, not true. The original delivered DOCX passed the full local validator.
- The PDF uses static mathematical SVG; it needs no viewer JavaScript or LaTeX installation.
- TeX is exported and parsed with Pandoc, **not compiled**. The recorded LuaLaTeX recommendation is for a separately provisioned external environment; no LaTeX engine is bundled.

Fresh extraction was tested using already-installed dependencies, with MathJax explicitly pointed to the existing sandbox package and the optional full-schema validator deliberately absent. This tests removal of the sibling-manuscript dependency, not clean installation, cross-platform layout or binary byte identity. PDF/DOCX metadata, font metrics and pagination can differ across systems.

**License selection and public deposit remain pending.** No new permission grant or public DOI is asserted.
