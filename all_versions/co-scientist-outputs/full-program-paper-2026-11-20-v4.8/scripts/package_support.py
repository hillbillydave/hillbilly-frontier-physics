"""Limited v4.8 packages with original X.1 and explicit rights/compatibility limits."""
from pathlib import Path
import json,hashlib,shutil,zipfile,sys
from importlib.metadata import version
P=Path(__file__).resolve().parent.parent;S=P.parent/'v4.8-supporting-materials';S.mkdir(exist_ok=True)
suites=[('verify_theorems.py','theorem_checks.json',32),('verify_source_maps.py','source_map_checks.json',24),('verify_reconciliation.py','reconciliation_checks.json',61),('verify_restoration.py','restoration_checks.json',22),('verify_reference_coupling.py','reference_coupling_checks.json',38),('verify_precision_closures.py','precision_closure_checks.json',41)]
h=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
def shared(folder):
 for name in ['full_paper.md','LICENSE_IBPUL-X.1_original.pdf','RIGHTS_NOTICE.md','license_review.md','revision_summary.md']:shutil.copy2(P/name,folder/name)
def bundle(folder,name):
 manifest={str(x.relative_to(folder)):h(x) for x in sorted(folder.rglob('*')) if x.is_file() and x.name!='SHA256SUMS.json'}
 (folder/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2)+'\n')
 out=S/name
 with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
  for x in sorted(folder.rglob('*')):
   if x.is_file():z.write(x,Path(folder.name)/x.relative_to(folder))
 return dict(path=str(out.relative_to(Path.cwd())),sha256=h(out),files=len(manifest)+1)
v=S/'verification_supplement';(v/'scripts').mkdir(parents=True,exist_ok=True);(v/'expected').mkdir(exist_ok=True);(v/'sections').mkdir(exist_ok=True);shared(v)
(v/'sections/README.md').write_text('Generated numerical tables are written here by retained suites.\n')
for script,report,n in suites:shutil.copy2(P/'scripts'/script,v/'scripts'/script);shutil.copy2(P/report,v/'expected'/report)
shutil.copy2(P.parent/'v4.7-supporting-materials/verification_supplement/run_verification.py',v/'run_verification.py')
(v/'suites.json').write_text(json.dumps(suites,indent=2)+'\n')
(v/'requirements-observed.txt').write_text('\n'.join(f'{x}=={version(x)}' for x in ['numpy','scipy'])+'\n')
(v/'environment_observed.json').write_text(json.dumps(dict(python=sys.version,packages={x:version(x) for x in ['numpy','scipy']}),indent=2)+'\n')
(v/'README.md').write_text(f'''# v4.8 limited verification supplement

**Author and Framework Developer: David E. Blackwell.** Read RIGHTS_NOTICE.md, the complete original IBPUL-X.1 PDF and license_review.md before reuse or redistribution. The author has selected the custom peaceful-use instrument for author-controlled contributions; third-party rights, prior permissions and unresolved legal/compatibility questions remain separate. This is not a claim of OSI-approved open-source licensing or legal clearance. No public deposit is claimed.

This bundle covers six finite synthetic/structural suites, **218 checks**, not the full historical program, global proof certification or empirical replication. No held-out measurement bodies/outcomes are included.

Manuscript SHA-256: `{h(P/'full_paper.md')}`.

## Run

Extract the ZIP and keep the archive outside the extracted verification_supplement folder: the retained theorem suite checks for no root-level ZIP. Provide Python 3, NumPy and SciPy; observed versions are recorded. Run `python3 run_verification.py` in the extracted folder without Python optimization flags.

The runner verifies SHA-256 for all supplied input files, runs six suites, checks their counts and assertions, then compares reports with the expected JSON. Relative and absolute numerical comparison tolerances are 1e-8; only date/environment keys may differ. These are software reproducibility tolerances, not empirical decision thresholds. Inspect verification_run.json, regenerated reports and run_logs/.

Fresh extraction was tested using the installed sandbox dependencies, not a clean install, independent analyst or public retrieval. Scientific verifier definitions/seeds/tolerances are unchanged; only edition/report strings changed from v4.7. Format builders are in the separate source-format kit.
''')
k=S/'source_format_build_kit';(k/'scripts').mkdir(parents=True,exist_ok=True);shared(k)
for f in ['build_documents.py','render_pdf.py','render_math.cjs','make_reference.cjs']:shutil.copy2(P/'scripts'/f,k/'scripts'/f)
(k/'requirements-observed.txt').write_text('\n'.join(f'{x}=={version(x)}' for x in ['pypdf','lxml','weasyprint'])+'\n')
(k/'package.json').write_text(json.dumps(dict(name='hillbilly-frontier-v48-format-build',version='4.8.0',private=True,dependencies={'docx':'9.15.3','mathjax-full':'3.2.2'}),indent=2)+'\n')
(k/'README.md').write_text('''# v4.8 source-format build kit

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
''')
records=[bundle(v,'verification_supplement_v4.8.zip'),bundle(k,'source_format_build_kit_v4.8.zip')]
(S/'package_manifest.json').write_text(json.dumps(records,indent=2)+'\n');print(json.dumps(records,indent=2))
