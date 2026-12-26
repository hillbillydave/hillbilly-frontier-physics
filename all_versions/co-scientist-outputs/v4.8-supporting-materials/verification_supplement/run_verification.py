from pathlib import Path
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
(P/'verification_run.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
