from pathlib import Path
import subprocess,json,csv,hashlib,platform,sys,os
import numpy as np,scipy
P=Path('co-scientist-outputs/qstf-workflow-v2');S=P/'software'
stage=Path(Path('/tmp/qstf_v2_stage.txt').read_text())
cli=['python3',str(S/'qstf_cli.py')]
legacy=[Path('co-scientist-outputs')/x for x in ['qstf-real-data/analyze_residuals.py','qstf-testing/run_synthetic_tests.py','qstf-wideband/inspect_wideband.py']]
hashfile=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
old_hashes={str(p):hashfile(p) for p in legacy}
summary={}
for name,args in [('unit',['self-test']),('residuals',['analyze','--input-dir','uploads','--config',str(S/'legacy_reproduction.json')]),('wideband',['inspect-wideband','--input-dir','uploads','--par-dir','uploads/wideband/par'])]:
 if name=='unit':
  run=subprocess.run(cli+args,capture_output=True,text=True);(stage/'final_unit_tests.log').write_text(run.stdout+run.stderr)
  if run.returncode:raise RuntimeError(run.stdout+run.stderr)
  summary[name]=json.loads(run.stdout)
 else:
  for tag in ['a','b']:
   out=stage/(name+'_'+tag)
   run=subprocess.run(cli+args+['--output',str(out),'--require-frozen'],capture_output=True,text=True)
   if run.returncode:raise RuntimeError(run.stdout+run.stderr)
   summary[name]=json.loads(run.stdout)
   manifest=json.loads((out/'manifest.json').read_text())
   assert manifest['code']['commit'] and manifest['code']['dirty'] is False
   for fname,h in manifest['outputs_sha256'].items():assert hashfile(out/fname)==h
  a=stage/(name+'_a');b=stage/(name+'_b')
  for path in a.iterdir():
   if path.name!='manifest.json':assert path.read_bytes()==(b/path.name).read_bytes(),path.name
  summary[name]['deterministic_export_and_report_files']=[p.name for p in sorted(a.iterdir()) if p.name!='manifest.json']

def key(r):return (r['pulsar'],r['residual_field'],float(r['halfwidth_days']),float(r['added_boost']),float(r.get('floor',r.get('floor_s'))))
new=list(csv.DictReader((stage/'residuals_a/qstf_sensitivity.csv').open()))
prior=Path('co-scientist-outputs/qstf-real-data/qstf_sensitivity.csv')
old=list(csv.DictReader(prior.open()));aa={key(r):r for r in new};bb={key(r):r for r in old}
assert len(aa)==len(bb)==728 and aa.keys()==bb.keys()
rows=[]
for k in sorted(aa):
 x=float(aa[k]['ratio']);y=float(bb[k]['ratio']);rel=abs(x-y)/abs(y)
 rows.append(dict(pulsar=k[0],residual_field=k[1],halfwidth_days=k[2],added_boost=k[3],floor_s=k[4],prior_ratio=y,repaired_ratio=x,relative_difference=rel))
maximum=max(r['relative_difference'] for r in rows);assert maximum<1e-11
with (stage/'ratio_comparison_728.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for p in legacy:assert hashfile(p)==old_hashes[str(p)]
# Verify every exact input snapshot against the live files after both runs.
count=0
for kind in ['residuals','wideband']:
 m=json.loads((stage/(kind+'_a')/'manifest.json').read_text())
 for r in m['inputs']:
  p=Path('uploads/wideband/par' if r['file'].endswith('.par') else 'uploads')/r['file']
  assert hashfile(p)==r['sha256'];count+=1
commit=subprocess.check_output(['git','-C',str(S),'rev-parse','HEAD'],text=True).strip()
tree=subprocess.check_output(['git','-C',str(S),'rev-parse','HEAD^{tree}'],text=True).strip()
assert not subprocess.check_output(['git','-C',str(S),'status','--porcelain','--untracked-files=all'],text=True).strip()
result={'scope':'Supported NG15yr residual exports plus FORMAT 1 metadata only; no predictive or physical validation',
 'code_commit':commit,'code_tree':tree,'clean_git_checkout':True,'checks':summary,
 'catalog_comparison':{'compared':728,'maximum_relative_difference':maximum,'tolerance':1e-11,'reference_csv_sha256':hashfile(prior)},
 'input_file_records_rehashed_after_run':count,'legacy_sources_unchanged_sha256':old_hashes,
 'environment':{'python':sys.version,'numpy':np.__version__,'scipy':scipy.__version__},
 'deferred':['Full wideband timing engine/model evaluation','Causal forecasting feature extraction and leakage tests',
 'Untouched held-out dataset and finalized externally registered protocol','Predictive baseline comparison','Original ODIM-U joint action variation']}
(P/'validation_results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
