# v4.8.1 source-format build kit

**Author and Framework Developer: David E. Blackwell.** Read RIGHTS_NOTICE.md, the original IBPUL-X.1 PDF and license_review.md. Custom use restrictions, potential prototype benefits and unresolved legal/third-party compatibility issues are disclosed. Inclusion is not a public deposit, universal rights clearance or an OSI-open-source claim.

## Scope

Build PDF, DOCX and standalone TeX directly from the included Markdown and original license. No sibling manuscript, historical assembler, cohort, held-out outcomes or full research-program archive is required. The PDF contains 170 main-manuscript pages followed by the original license’s 23 pages. Word/Markdown/TeX include the application notice and must remain with the separate original license PDF; its full text is not editable text inside those formats.

## Dependencies and run

Provide Python 3 with packages in requirements-observed.txt; Node.js with the packages in package.json; Pandoc; the native WeasyPrint text/font libraries; and DejaVu Serif/Sans/Sans Mono fonts. Observed runtime: Python 3.14.4 and Node 22 in the existing Linux sandbox. Dependencies are declared, not vendored or installed by this kit. In Co-scientist use its supported cos-install process for missing packages; elsewhere use supported environment provisioning.

Verify SHA256SUMS.json, then in the extracted folder run `python3 scripts/build_documents.py`. Outputs are full_paper.pdf/.docx/.tex, logs, document_checks.json, pdf_render_checks.json and license_attachment_checks.json. The original license file is required and its hard-coded SHA-256 is checked before PDF assembly. Appended license page-content streams are compared against the original after assembly.

Optional environment variables:

- COS_MATHJAX_PACKAGE: absolute path to a package.json from which an existing MathJax installation can be resolved. Ordinary local Node resolution is preferred; the workspace fallback is not a portable dependency guarantee.
- COS_WORD_VALIDATOR: path to a compatible full Word-schema validator script. When absent/unavailable, XML checks and math-property repairs still run and full schema validation is recorded as null, not passed. The delivered master DOCX passed the local full validator.

The PDF uses static SVG without viewer JavaScript or LaTeX. TeX is exported and Pandoc-parsed, not compiled; a separately provisioned LuaLaTeX environment is recommended for external compilation.

Fresh extraction was tested using installed dependencies, explicitly pointing MathJax at the existing package and deliberately omitting the optional full-schema validator. This tests build independence and truthful validation reporting, not clean installation, cross-platform pagination or binary byte identity. No license text has been amended or newly signed.
