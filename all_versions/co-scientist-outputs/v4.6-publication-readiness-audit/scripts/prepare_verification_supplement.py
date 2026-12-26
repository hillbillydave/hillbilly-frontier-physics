from pathlib import Path
import shutil,json,hashlib,zipfile,sys
from importlib.metadata import version
P=Path(__file__).resolve().parent.parent;BASE=P.parent/'full-program-paper-2026-11-20-v4.6';out=P/'verification_supplement';(out/'scripts').mkdir(parents=True,exist_ok=True);(out/'expected').mkdir(exist_ok=True)
suites=[('verify_theorems.py','theorem_checks.json',32),('verify_source_maps.py','source_map_checks.json',24),('verify_reconciliation.py','reconciliation_checks.json',61),('verify_restoration.py','restoration_checks.json',22),('verify_reference_coupling.py','reference_coupling_checks.json',38),('verify_precision_closures.py','precision_closure_checks.json',41)]
(out/'sections').mkdir(exist_ok=True)
(out/'sections/README.md').write_text('Generated mathematical tables are written into this directory by the retained source-map and reconciliation suites.\n')
shutil.copy2(BASE/'full_paper.md',out/'full_paper.md')
for script,report,n in suites:shutil.copy2(BASE/'scripts'/script,out/'scripts'/script);shutil.copy2(BASE/report,out/'expected'/report)
(out/'requirements-observed.txt').write_text('\n'.join(f'{x}=={version(x)}' for x in ['numpy','scipy'])+'\n')
(out/'environment_observed.json').write_text(json.dumps(dict(python=sys.version,packages={x:version(x) for x in ['numpy','scipy']}),indent=2)+'\n')
(out/'suites.json').write_text(json.dumps(suites,indent=2)+'\n')
(out/'LICENSE_PENDING.md').write_text('# License decision required\n\nNo new license or permission grant is made by this packaging step. The author must approve appropriate licensing and third-party notices before public release. Existing source and manuscript rights/disclosures remain applicable. An archive delivered in a private workspace is not a public software deposit.\n')
(out/'README.md').write_text('''# v4.6 mathematical verification supplement

**Framework Author and Developer: David E. Blackwell.** Computational/editorial assistance is disclosed in the included manuscript. Framework labels do not transfer credit for established mathematical methods.

## Scope

This limited supplement reproduces six finite verification suites (32/24/61/22/38/41 checks), not the entire historical research program. It contains the frozen Markdown needed by structural tests, unmodified edition-local verification scripts and expected JSON reports. It does **not** contain reserved measurements, pulsar predictions, outcomes, personal declarations, the earlier full archive, manuscript-format builders or a physical validation study.

The manuscript SHA-256 is `66b6b79269ff4dc7b69fed036f3aa9fdb9de63f8bfd7e62a9081743d0dbfaac2`.

## Running

1. Extract the archive. Keep the internal folder structure and keep the ZIP itself **outside** the extracted `verification_supplement` directory: the retained historical theorem suite checks that its own root has no ZIP.
2. Use a Python environment with NumPy and SciPy. The exact observed versions are in `environment_observed.json` and `requirements-observed.txt`. Package availability and compatibility on another platform have not been certified; no installer is run by this bundle.
3. From the extracted folder run `python3 run_verification.py` without Python optimization flags.
4. Inspect `verification_run.json`, the regenerated root-level reports and `run_logs/`.

The runner checks the input manifest before execution, runs each suite in a subprocess, checks all named assertions and counts, and compares reported numerical fields with the supplied reports using declared floating-point tolerances. Dates and recorded environment strings may differ. Numerical tolerance is a software reproducibility check, not an empirical significance criterion. This packaging test is software re-execution, not independent empirical replication.

## Limits and release work

The source-format builder is intentionally not included: its current implementation needs the sibling v4.5 source, Pandoc/Node/WeasyPrint and an environment-specific Word validator. Consequently this is a **verification supplement**, not a standalone PDF/DOCX build package or a complete reproduction of all historical results cited in the monograph.

**Not publicly deposited. License and release approval pending.** Before claiming public availability, the author must approve rights/licensing, upload a versioned release to an accessible repository, obtain its immutable URL/DOI and checksum, and test retrieval/run from that public release. Add an appropriate software citation then; no public DOI is invented here.
''')
runner='''from pathlib import Path
import json,hashlib,subprocess,sys,math
P=Path(__file__).resolve().parent
if sys.flags.optimize:raise SystemExit('Run without -O: retained structural assertions must be enabled.')
manifest=json.loads((P/'SHA256SUMS.json').read_text())
for rel,digest in manifest.items():
 if hashlib.sha256((P/rel).read_bytes()).hexdigest()!=digest:raise SystemExit('Checksum mismatch: '+rel)
(P/'run_logs').mkdir(exist_ok=True)
results=[]
def same(a,b,key=''):
 if key in {'date','environment'}:return True
 if isinstance(a,bool) or isinstance(b,bool):return a==b
 if isinstance(a,(float,int)) and isinstance(b,(float,int)):return math.isclose(a,b,rel_tol=1e-8,abs_tol=1e-8)
 if isinstance(a,dict) and isinstance(b,dict):return set(a)==set(b) and all(same(a[k],b[k],k) for k in a)
 if isinstance(a,list) and isinstance(b,list):return len(a)==len(b) and all(same(x,y) for x,y in zip(a,b))
 return a==b
for script,report,n in json.loads((P/'suites.json').read_text()):
 run=subprocess.run([sys.executable,str(P/'scripts'/script)],capture_output=True,text=True,cwd=P)
 (P/'run_logs'/(script+'.log')).write_text(run.stdout+run.stderr)
 if run.returncode:raise SystemExit('Suite failed: '+script)
 actual=json.loads((P/report).read_text());expected=json.loads((P/'expected'/report).read_text())
 ok=actual['checks_passed']==n and all(x.get('passed',x.get('pass',False)) for x in actual['checks']) and same(actual,expected)
 results.append(dict(script=script,report=report,expected_checks=n,passed=ok))
 if not ok:raise SystemExit('Report comparison failed: '+report)
out=dict(scope='Limited synthetic verification only; not empirical replication',input_manifest_verified=True,numeric_relative_tolerance=1e-8,numeric_absolute_tolerance=1e-8,all_pass=True,suites=results,publicly_deposited=False)
(P/'verification_run.json').write_text(json.dumps(out,indent=2)+'\\n');print(json.dumps(out,indent=2))
'''
(out/'run_verification.py').write_text(runner)
manifest={str(x.relative_to(out)):hashlib.sha256(x.read_bytes()).hexdigest() for x in sorted(out.rglob('*')) if x.is_file() and x.name!='SHA256SUMS.json'}
(out/'SHA256SUMS.json').write_text(json.dumps(manifest,indent=2)+'\n')
zipname=P/'verification_supplement_v4.6.zip'
with zipfile.ZipFile(zipname,'w',zipfile.ZIP_DEFLATED) as z:
 for x in sorted(out.rglob('*')):
  if x.is_file():z.write(x,Path('verification_supplement')/x.relative_to(out))
print(json.dumps(dict(archive=str(zipname),sha256=hashlib.sha256(zipname.read_bytes()).hexdigest(),files=len(manifest)+1),indent=2))
