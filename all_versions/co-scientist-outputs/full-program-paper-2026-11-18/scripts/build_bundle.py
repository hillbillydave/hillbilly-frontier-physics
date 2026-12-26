"""Package available project material without opening reserved measurement bodies."""
from pathlib import Path
import argparse,hashlib,json,shutil,subprocess,tempfile,time,zipfile,re,sys,platform
from datetime import datetime,timezone
from importlib.metadata import version,PackageNotFoundError
P=Path(__file__).resolve().parent.parent.relative_to(Path.cwd())
PREFIX='hillbilly_frontier_full_program'
SKIP={'__pycache__','node_modules','.git','.slots','dist','skill-state','.pytest_cache'}
SOURCE_PDF=Path('.academia-profile/pdfs/academia-164986777.pdf')
DUPLICATE=Path('co-scientist-outputs/hillbilly-uncertainty/reproducibility_bundle.zip')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def duplicate_check():
 if not DUPLICATE.exists():return False
 with zipfile.ZipFile(DUPLICATE) as z:
  for n in z.namelist():
   q=DUPLICATE.parent/n
   if not q.is_file() or hashlib.sha256(z.read(n)).hexdigest()!=sha(q):return False
 return True

def sources():
 redundant=duplicate_check();found=[];excluded=[]
 for p in Path('co-scientist-outputs').rglob('*'):
  if not p.is_file():continue
  if P in p.parents:continue
  if any(part in SKIP for part in p.parts):continue
  if redundant and p==DUPLICATE:
   excluded.append({'path':str(p),'reason':'All 18 members byte-identical to included unpacked files; duplicate container omitted.'});continue
  found.append(p)
 for p in Path('apps').rglob('*'):
  if not p.is_file() or any(part in SKIP or part=='output' for part in p.parts):continue
  if p.name.startswith('.env'):continue
  found.append(p)
 if SOURCE_PDF.is_file():found.append(SOURCE_PDF)
 return sorted(set(found)),excluded

TESTS=[
 ('gravity',['python3','co-scientist-outputs/gravity-derivation-v1/verify_gravity.py'],'co-scientist-outputs/gravity-derivation-v1/verification_results.json'),
 ('thermal',['python3','co-scientist-outputs/thermal-closure-c1-v1/verify_thermal_closure.py'],'co-scientist-outputs/thermal-closure-c1-v1/verification_results.json'),
 ('T2',['python3','co-scientist-outputs/reduction-t2-v1/verify_reduction.py'],'co-scientist-outputs/reduction-t2-v1/verification_results.json'),
 ('fixed_rate',['python3','co-scientist-outputs/many-state-gksl-t3-v1/verify_many_state.py'],'co-scientist-outputs/many-state-gksl-t3-v1/verification_results.json'),
 ('source_dependent',['python3','co-scientist-outputs/source-dependent-gksl-t3-v1/verify_source_dependent.py'],'co-scientist-outputs/source-dependent-gksl-t3-v1/verification_results.json'),
 ('qstf_self_test',['python3','co-scientist-outputs/qstf-workflow-v2/software/qstf_cli.py','self-test'],None),
 ('shared_core',['python3','-m','unittest','discover','-s','co-scientist-outputs/unified-research-audit/repair_bundle','-p','test_repair_core.py'],None),
 ('CMS',['python3','-m','unittest','discover','-s','co-scientist-outputs/odim-full-audit/repair_package','-p','test_odim_fixed.py'],None),
 ('cohort_metadata',['python3','co-scientist-outputs/qstf-confirmatory-cohort-v1/scripts/verify_record.py'],None),
 ('bridges',['python3','co-scientist-outputs/unified-research-audit/v1.1/verify_bridges.py'],'co-scientist-outputs/unified-research-audit/v1.1/bridge_verification.json')]

def tests():
 files,_=sources();logs=P/'reproduction_logs';logs.mkdir(exist_ok=True);rows=[]
 with tempfile.TemporaryDirectory(prefix='full-program-reproduction-') as temp:
  root=Path(temp)
  for p in files:
   q=root/p;q.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,q)
  for label,cmd,record in TESTS:
   tick=time.monotonic()
   try:
    run=subprocess.run(cmd,cwd=root,capture_output=True,text=True,timeout=420);text=run.stdout+run.stderr;code=run.returncode
   except subprocess.TimeoutExpired as e:
    text=str(e);code=124
   log=logs/(label+'.log');log.write_text(text)
   row={'component':label,'command':cmd,'exit_status':code,'success':code==0,'seconds':round(time.monotonic()-tick,3),'log':'reproduction_logs/'+log.name,'check_count':None}
   if code==0:
    if record:
     obj=json.loads((root/record).read_text());checks=obj.get('checks');row['check_count']=obj.get('check_count',len(checks) if checks is not None else None)
     if isinstance(checks,dict) and all(isinstance(v,bool) for v in checks.values()):row['all_named_checks_pass']=all(checks.values())
     row['fresh_result_sha256']=sha(root/record)
    else:
     counts=re.findall(r'Ran (\d+) tests?',text)
     if counts:row['check_count']=int(counts[-1])
     elif label=='cohort_metadata':row['check_count']=len(json.loads(run.stdout)['checks'])
   rows.append(row);print(label,code,row['check_count'],flush=True)
 report={'created_at':datetime.now(timezone.utc).isoformat(),'scope':'Fresh component consistency checks on an isolated copy; no new physical validation or confirmatory measurement analysis.','original_workspace_checkpoints_modified':False,'reserved_measurement_bodies_requested_or_opened':False,'tests':rows,'all_commands_pass':all(r['success'] for r in rows),'not_rerun':['300,000-draw galaxy stress ensembles','all historical application/Monte Carlo runs','original long GPU warp run','reserved-cohort confirmatory analysis'],'counting_note':'Counts belong to components, not pooled scientific evidence; bridge checks internally rerun shared-core and CMS tests.','environment':{'python':sys.version,'platform':platform.platform(),'packages':{n:version(n) for n in ['numpy','scipy','sympy','pandas','matplotlib','lxml','pypdf']}}}
 (P/'reproduction_report.json').write_text(json.dumps(report,indent=2)+'\n')
 return report

README='''# Hillbilly Frontier Physics — full paper and available research code

**Version 2.0 · 18 November 2026 · Working draft, not a validated unified physical theory.**

## Start here

- `paper/full_paper.pdf`: full reading copy.
- `paper/full_paper.docx`: editable Word version with native equations.
- `paper/full_paper.md`: text source.
- `reproduction_report.json` and `reproduction_logs/`: exact fresh rerun commands, statuses and limitations.
- `MANIFEST.json`: payload file sizes and SHA-256 hashes; `project_inventory.json`: inclusion policy and coverage.

The manuscript integrates the initial framework audits, operational information geometry, QSTF definitions and software, the original nonminimal gravity variation, signed-coordinate choices, thermal C1 benchmark, T2 limitations, general adjoint observable-closure theorem, fixed-rate and source-dependent many-state tests, radial models, reserved-cohort gate, and collider/galaxy/resonance/optical/warp applications. Historical reports remain available rather than overwritten.

## Integrity first

Extract the ZIP, use its `hillbilly_frontier_full_program` folder as the working directory, then run:

```bash
python3 verify_integrity.py
```

Hashes verify the distributed snapshot, not physical validity or an author signature. Run this before scientific verifiers: verifiers intentionally rewrite their own result JSON files. `MANIFEST.json` and `SHA256SUMS` are outside the manifest's self-referential hash list; `SHA256SUMS` separately includes the manifest hash.

## Reproduce selected components

Run each command from that same extracted folder. The recent models use Python, NumPy, SciPy and SymPy. The full plotting/data scripts also use pandas, Matplotlib, requests and other module-local dependencies. `requirements.txt` records versions of the main dependencies used here; historical folders retain their own requirements and environment records. Install dependencies into an isolated environment with an appropriate package manager; Co-scientist installations must use its approved installer.

```bash
python3 co-scientist-outputs/gravity-derivation-v1/verify_gravity.py
python3 co-scientist-outputs/thermal-closure-c1-v1/verify_thermal_closure.py
python3 co-scientist-outputs/reduction-t2-v1/verify_reduction.py
python3 co-scientist-outputs/many-state-gksl-t3-v1/verify_many_state.py
python3 co-scientist-outputs/source-dependent-gksl-t3-v1/verify_source_dependent.py
python3 co-scientist-outputs/qstf-workflow-v2/software/qstf_cli.py self-test
python3 co-scientist-outputs/qstf-confirmatory-cohort-v1/scripts/verify_record.py
```

The fresh report also covers shared-core/CMS unit tests and the v1.1 bridge verifier. It does not claim every legacy simulation was regenerated. The 300,000 galaxy stress draws are included with the original seeds, distributions and source snapshots; these are stress/prior-predictive ensembles, not posterior draws. An earlier standalone uncertainty ZIP is omitted only when all 18 contents match the included unpacked files byte for byte.

## Full-code scope and historical material

All available research code/notebooks from the project output trees and available application source are supplied. Paths mirror the workspace to preserve relative references. Small historical ZIPs are retained because some contain unique scripts, release records or the frozen Git bundle. The QSTF release ZIP contains its historical Git bundle and exploratory reproduction helper; regression self-tests do not need private uploads. Old development/real-input commands may require external original inputs that are not redistributed.

The available `apps/refineYourWarpBubbleModel/solver.py` is a standalone numerical source; its notebook and front-end source are supplied. The front end depends on Co-scientist host components, which are not third-party packages bundled here. Three other historical app directories contain only their surviving requirements records; no missing UI source is claimed recovered. Installed packages, host services, caches, build products and `.git` directories are excluded. This is not an export of an entire private account.

The original informational-gravity source PDF is included at `.academia-profile/pdfs/academia-164986777.pdf` because the gravity provenance verifier hashes that exact source path. No other profile metadata is bundled.

## Reserved-data boundary

The reserved PPTA measurement bodies were not requested, opened, copied or bundled. The 26-file/13-source cohort manifests, hashes, access-history audit and offline metadata verifier are included. Existing declarations remain unsigned and no confirmatory outcome result is created. Previously inspected public/development exports are distinct from that reserved cohort. Raw uploaded collections and credentials are not included. Package membership is restricted to project outputs, available app source and the single provenance PDF.

## Rebuild the manuscript

From the extracted folder:

```bash
python3 co-scientist-outputs/full-program-paper-2026-11-18/scripts/build_documents.py
```

This needs Pandoc, Node with `docx`, LibreOffice, `lxml` and `pypdf`. It writes fresh files under the corresponding `co-scientist-outputs/full-program-paper-2026-11-18/` path, leaving the distributed `paper/` snapshot intact. The schema validator is optional outside Co-scientist and its execution status is recorded. Source formulas are preserved as editable Word mathematics; no page-image layout certification is claimed.

## Interpretation, attribution and rights

A = verified mathematical statement in its stated model; B = conditional physical assumption; C = unresolved; D = failed stronger claim. Passing formal tests, including counterexamples, does not validate gravity, spacetime, superconductivity or propulsion. T3 derives observable response/closure, not an effective action or an F(phi)R coupling. Physical source, bath, state/reference and gravitational matching remain separate obligations.

David E. Blackwell's attribution is carried from the earlier working draft. Joint resonance/field work credits Ian Beardsley. Authorship and declarations require human approval. Original datasets, quotations, papers and source snapshots retain their existing rights/notices; this archive adds no blanket license and creates no DOI or public deposit.
'''
INTEGRITY='''"""Verify the as-distributed extracted payload before running scientific scripts."""
from pathlib import Path
import json,hashlib,sys
root=Path(__file__).resolve().parent
manifest=json.loads((root/'MANIFEST.json').read_text());bad=[]
for entry in manifest['files']:
 p=root/entry['path']
 try:p.resolve().relative_to(root)
 except ValueError:bad.append(entry['path']);continue
 if not p.is_file() or p.stat().st_size!=entry['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:bad.append(entry['path'])
print(json.dumps({'files_checked':len(manifest['files']),'all_match':not bad,'mismatches':bad},indent=2))
sys.exit(bool(bad))
'''

def package():
 files,excluded=sources();(P/'README.md').write_text(README)
 env={}
 for n in ['numpy','scipy','sympy','pandas','matplotlib','requests','lxml','pypdf','openpyxl']:
  try:env[n]=version(n)
  except PackageNotFoundError:pass
 (P/'requirements.txt').write_text('\n'.join(n+'=='+v for n,v in env.items())+'\n')
 (P/'verify_integrity.py').write_text(INTEGRITY)
 inventory={'created_at':datetime.now(timezone.utc).isoformat(),'included_project_paths':len(files),'source_root_policy':['co-scientist-outputs excluding current destination, skill state and caches','available apps source excluding built/cached/runtime output','single original gravity PDF at its provenance path'],'excluded':excluded,'excluded_by_policy':['uploads and other raw/private roots','reserved PPTA measurement bodies','all profile metadata except the single source PDF','node_modules, .git, __pycache__, build outputs and runtime slots'],'available_code_note':'Includes surviving research code and notebooks; not recovery of missing historical UI or a standalone Co-scientist service export.','reserved_bodies_included':False}
 (P/'project_inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
 paper_sources={'scope':'Assembly provenance, not independent validation of every historical claim.','base_and_checkpoint_sources':[{'path':str(p),'sha256':sha(p)} for p in files if p.name in {'research_program_paper.md','gravity_derivation.md','thermal_closure.md','reduction_theorem.md','many_state_gksl.md','source_dependent_t3.md','paper_sources.json'}],'new_material':'Signed-coordinate bridge, general adjoint observable-closure proof and prediction-error bound, updated synthesis and conclusions.','foundational_metadata_checks':[{'title':'On the generators of quantum dynamical semigroups','author':'Göran Lindblad','year':1976,'doi':'10.1007/BF01608499','checked_with':'OpenAlex work lookup'},{'title':'Completely positive dynamical semigroups of N-level systems','authors':['Vittorio Gorini','Andrzej Kossakowski','E. C. G. Sudarshan'],'year':1976,'doi':'10.1063/1.522979','checked_with':'OpenAlex work lookup'}]}
 (P/'paper_sources.json').write_text(json.dumps(paper_sources,indent=2)+'\n')
 mappings={str(p):p for p in files}
 for ext in ['md','docx','pdf']:mappings['paper/full_paper.'+ext]=P/('full_paper.'+ext)
 for name in ['README.md','requirements.txt','verify_integrity.py','reproduction_report.json','project_inventory.json','document_checks.json','paper_sources.json']:
  mappings[name]=P/name
 for directory in ['scripts','reproduction_logs']:
  for p in (P/directory).rglob('*'):
   if p.is_file() and '__pycache__' not in p.parts:mappings[(str(P/p.relative_to(P)) if directory=='scripts' else str(p.relative_to(P)))]=p
 for name in ['pandoc_build.log','word_validation.log','pdf_build.log']:
  if (P/name).exists():mappings['document_build_logs/'+name]=P/name
 entries=[{'path':arc,'bytes':p.stat().st_size,'sha256':sha(p)} for arc,p in sorted(mappings.items())]
 manifest={'format_version':1,'scope':'As-distributed payload; excludes this manifest and SHA256SUMS to avoid self-reference.','files':entries}
 (P/'MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
 sums=''.join(e['sha256']+'  '+e['path']+'\n' for e in entries)+sha(P/'MANIFEST.json')+'  MANIFEST.json\n'
 (P/'SHA256SUMS').write_text(sums)
 mappings['MANIFEST.json']=P/'MANIFEST.json';mappings['SHA256SUMS']=P/'SHA256SUMS'
 target=P/'full_program_paper_and_code.zip'
 with zipfile.ZipFile(target,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
  for arc,p in sorted(mappings.items()):
   assert not arc.startswith('/') and '..' not in Path(arc).parts
   assert not arc.startswith('uploads/')
   z.write(p,PREFIX+'/'+arc)
 with zipfile.ZipFile(target) as z:
  assert z.testzip() is None
  assert len(set(z.namelist()))==len(z.namelist())
  for e in entries:assert hashlib.sha256(z.read(PREFIX+'/'+e['path'])).hexdigest()==e['sha256']
  with tempfile.TemporaryDirectory(prefix='full-program-extraction-') as temp:
   z.extractall(temp)
   run=subprocess.run(['python3','verify_integrity.py'],cwd=Path(temp)/PREFIX,capture_output=True,text=True,check=True)
 checks={'created_at':datetime.now(timezone.utc).isoformat(),'archive_bytes':target.stat().st_size,'archive_sha256':sha(target),'payload_files':len(entries),'zip_entries':len(mappings),'direct_code_or_notebook_files':sum(Path(a).suffix in {'.py','.ipynb','.ts','.tsx','.js','.cjs','.R','.r'} for a in mappings),'CRC_check_pass':True,'all_payload_hashes_match':True,'extracted_integrity_check':json.loads(run.stdout),'reserved_bodies_included':False,'source_PDF_SHA256':sha(SOURCE_PDF)}
 (P/'archive_checks.json').write_text(json.dumps(checks,indent=2)+'\n')
 print(json.dumps(checks,indent=2))

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--test',action='store_true');ap.add_argument('--package',action='store_true');args=ap.parse_args()
 if args.test:tests()
 if args.package:package()
