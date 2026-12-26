"""Package limited verification and format-build support; no full-program release."""
from pathlib import Path
import ast,json,hashlib,shutil,zipfile,sys,subprocess
from importlib.metadata import version
P=Path(__file__).resolve().parent.parent
S=P.parent/'v4.7-supporting-materials';S.mkdir(exist_ok=True)
suites=[('verify_theorems.py','theorem_checks.json',32),('verify_source_maps.py','source_map_checks.json',24),('verify_reconciliation.py','reconciliation_checks.json',61),('verify_restoration.py','restoration_checks.json',22),('verify_reference_coupling.py','reference_coupling_checks.json',38),('verify_precision_closures.py','precision_closure_checks.json',41)]
hashfile=lambda x:hashlib.sha256(x.read_bytes()).hexdigest()
license_text='# Release approval pending\n\nNo new license or permission grant is made by this packaging step. David E. Blackwell must approve licensing and third-party notices before a public release. Existing third-party rights remain applicable. The historical peaceful-use document does not automatically license this supplement. Delivery in a private workspace is not a public deposit.\n'
def bundle(folder,name):
 manifest={str(x.relative_to(folder)):hashfile(x) for x in sorted(folder.rglob('*')) if x.is_file() and x.name!='SHA256SUMS.json'}
 (folder/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2)+'\n')
 zpath=S/name
 with zipfile.ZipFile(zpath,'w',zipfile.ZIP_DEFLATED) as z:
  for x in sorted(folder.rglob('*')):
   if x.is_file():z.write(x,Path(folder.name)/x.relative_to(folder))
 return dict(path=str(zpath.relative_to(Path.cwd())),sha256=hashfile(zpath),files=len(manifest)+1)
v=S/'verification_supplement';(v/'scripts').mkdir(parents=True,exist_ok=True);(v/'expected').mkdir(exist_ok=True);(v/'sections').mkdir(exist_ok=True)
(v/'sections/README.md').write_text('Generated tables are written here by the retained suites.\n')
shutil.copy2(P/'full_paper.md',v/'full_paper.md')
for script,report,n in suites:
 shutil.copy2(P/'scripts'/script,v/'scripts'/script);shutil.copy2(P/report,v/'expected'/report)
# Reuse the already-tested manifest/numerical-comparison runner, not its obsolete README.
old=P.parent/'v4.6-publication-readiness-audit/scripts/prepare_verification_supplement.py'
runner=next(ast.literal_eval(n.value) for n in ast.parse(old.read_text()).body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='runner' for t in n.targets))
(v/'run_verification.py').write_text(runner)
(v/'suites.json').write_text(json.dumps(suites,indent=2)+'\n')
(v/'requirements-observed.txt').write_text('\n'.join(f'{x}=={version(x)}' for x in ['numpy','scipy'])+'\n')
(v/'environment_observed.json').write_text(json.dumps(dict(python=sys.version,packages={x:version(x) for x in ['numpy','scipy']}),indent=2)+'\n')
(v/'LICENSE_PENDING.md').write_text(license_text)
(v/'README.md').write_text(f'''# v4.7 limited mathematical verification supplement

**Author and Framework Developer: David E. Blackwell.** AI assistance and source-specific credits are disclosed in the included manuscript.

This bundle reproduces six finite synthetic/structural suites: 32 + 24 + 61 + 22 + 38 + 41 = **218 checks**. It does not reproduce every historical computation, certify all proofs, derive a physical source or gravity model, or provide an empirical replication. No held-out measurements, outcomes or full historical program archive are included.

Manuscript SHA-256: `{hashfile(P/'full_paper.md')}`.

## Run

1. Extract the archive. Keep the ZIP **outside** the extracted `verification_supplement` folder: a retained suite checks for no root-level ZIP.
2. Provide Python 3, NumPy and SciPy. Observed versions are recorded, not a clean-install guarantee.
3. In the extracted folder run `python3 run_verification.py` without optimization flags.
4. Inspect `verification_run.json`, root JSON reports and `run_logs/`.

Before executing, the runner verifies every input SHA-256. It compares all reported checks/counts and numerical values against the included reports using relative and absolute tolerances of 1e-8; only keys named `date` and `environment` may differ. These are reproducibility tolerances, not empirical thresholds. The scripts themselves retain their existing seeds, numerical tolerances and fixture definitions; edition labels alone differ from v4.6.

A fresh-extraction execution was tested in the existing sandbox, not a clean dependency installation or independent analyst environment. Format builders are in a **separate** build kit.

**Public deposit, release license and author release approval remain pending.** No new public DOI is claimed.
''')
k=S/'source_format_build_kit';(k/'scripts').mkdir(parents=True,exist_ok=True)
shutil.copy2(P/'full_paper.md',k/'full_paper.md')
for f in ['build_documents.py','render_pdf.py','render_math.cjs','make_reference.cjs']:shutil.copy2(P/'scripts'/f,k/'scripts'/f)
(k/'requirements-observed.txt').write_text('\n'.join(f'{x}=={version(x)}' for x in ['pypdf','lxml','weasyprint'])+'\n')
(k/'package.json').write_text(json.dumps(dict(name='hillbilly-frontier-v47-format-build',version='4.7.0',private=True,dependencies={'docx':'9.15.3','mathjax-full':'3.2.2'}),indent=2)+'\n')
(k/'LICENSE_PENDING.md').write_text(license_text)
(k/'README.md').write_text('''# v4.7 source-format build kit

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
''')
records=[bundle(v,'verification_supplement_v4.7.zip'),bundle(k,'source_format_build_kit_v4.7.zip')]
(S/'package_manifest.json').write_text(json.dumps(records,indent=2)+'\n')
print(json.dumps(records,indent=2))
