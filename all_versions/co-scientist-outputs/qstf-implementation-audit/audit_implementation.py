"""Audit the QSTF prototypes without modifying them or their existing outputs."""
from pathlib import Path
import ast, contextlib, csv, difflib, hashlib, io, json, math, platform, tempfile, warnings
from decimal import Decimal
from collections import Counter
import numpy as np
import pandas as pd
import scipy
from scipy.special import expit

OUT=Path(__file__).parent; OUT.mkdir(parents=True,exist_ok=True)
real=Path('co-scientist-outputs/qstf-real-data/analyze_residuals.py')
synth=Path('co-scientist-outputs/qstf-testing/run_synthetic_tests.py')
wide=Path('co-scientist-outputs/qstf-wideband/inspect_wideband.py')
checks=[]

def record(name,status,expected,observed,scope):
    checks.append(dict(check=name,status=status,expected=expected,observed=str(observed),scope=scope))

def load_functions(path,names,optimize=0):
    tree=ast.parse(path.read_text())
    nodes=[n for n in tree.body if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef)) and n.name in names]
    env=dict(np=np,expit=expit,math=math)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),'exec',optimize=optimize),env)
    return env

rf=load_functions(real,{'kernel_matrix','summarize'})
sf=load_functions(synth,{'hann','weight','integrate','smooth_valid'})
wf=load_functions(wide,{'flag','param_values'})

def capture(fn):
    with warnings.catch_warnings(record=True) as warns:
        warnings.simplefilter('always')
        try:
            out=fn()
            return None,out,'; '.join(str(w.message) for w in warns)
        except Exception as e:
            return type(e).__name__,str(e),'; '.join(str(w.message) for w in warns)

# Challenge the actual real-data helper, not a rewritten weight function.
t=np.array([0.,1.]);s=np.array([1e-6,1e-6])
for name,kw in [('negative_reference',{'ref':-1e-6}),('negative_boost',{'a':-3.}),('zero_width',{'width':0.}),('infinite_reference',{'ref':np.inf}),('zero_floor',{'floor':0.})]:
    ss=np.zeros(2) if name=='zero_floor' else s
    err,val,warn=capture(lambda kw=kw,ss=ss:rf['summarize'](t,ss,**kw))
    record('real_rejects_'+name,'PASS' if err in ('ValueError','TypeError') else 'FAIL','Explicit invalid-parameter exception',f'exception={err}; ratio={val.get("ratio") if isinstance(val,dict) else val}; warnings={warn}','actual real-data helper; adversarial input, not current defaults')
# Equivalent invalid parameter checks in the separate synthetic helper.
for name,kw in [('negative_reference',{'ref':-1e-6}),('negative_boost',{'a':-3.}),('zero_width',{'width':0.}),('infinite_reference',{'ref':np.inf}),('zero_floor',{'floor':0.})]:
    err,val,warn=capture(lambda kw=kw:sf['weight'](s,**kw))
    record('synthetic_rejects_'+name,'PASS' if err=='ValueError' else 'FAIL','ValueError',err,'separate synthetic helper')
err,val,warn=capture(lambda:rf['kernel_matrix'](np.array([0.,1.]),0.))
record('real_rejects_zero_halfwidth','PASS' if err in ('ValueError','TypeError') else 'FAIL','Explicit positive-halfwidth validation',f'exception={err}; finite={np.isfinite(val).all() if isinstance(val,np.ndarray) else None}; warnings={warn}','actual real-data smoother; adversarial input')
# Assert-only checks can disappear under optimized Python.
err,val,warn=capture(lambda:rf['summarize'](t,np.array([-1e-6,-1e-6])))
record('negative_S_normal_python','PASS' if err else 'FAIL','Reject negative smoothed values',err,'real helper compiled normally')
opt=load_functions(real,{'summarize'},optimize=2)
err,val,warn=capture(lambda:opt['summarize'](t,np.array([-1e-6,-1e-6])))
record('negative_S_optimized_python','PASS' if err else 'FAIL','Reject negative smoothed values even under Python -O',f'exception={err}; ratio={val.get("ratio") if isinstance(val,dict) else val}','actual real helper compiled with optimize=2')
# Supplied pipeline creates identical smoothed values for duplicate times;
# standalone helper nevertheless has no conflicting-duplicate check.
dup1=rf['summarize'](np.array([0.,0.,1.]),np.array([1e-6,100e-6,1e-6]))['ratio']
dup2=rf['summarize'](np.array([0.,0.,1.]),np.array([100e-6,1e-6,1e-6]))['ratio']
record('conflicting_duplicate_times','PASS' if np.isclose(dup1,dup2) else 'FAIL','Reject conflicting duplicates or apply explicit order-independent aggregation',f'ratios {dup1} and {dup2} after swapping equal-time records','real summarize helper; latent, not reproduced in current smoothed catalog')
# Exercise actual timing parser loop in isolation, without running the writer.
tree=ast.parse(wide.read_text())
outer=next(n for n in tree.body if isinstance(n,ast.For))
loop=next(n for n in outer.body if isinstance(n,ast.For) and isinstance(n.target,ast.Tuple))
class FixturePath:
    def __init__(self,text):self.text=text
    def read_text(self):return self.text
    def __str__(self):return 'fixture.wb.tim'
def parse_fixture(text):
    env=dict(path=FixturePath(text),nominal='TEST',label='TEST',counts=Counter(),cuts=Counter(),be=Counter(),obs=Counter(),times=[],unc=[],directives=[],dmcomplete=0,records=[],hits=[],Decimal=Decimal,flag=wf['flag'])
    exec(compile(ast.Module(body=[loop],type_ignores=[]),str(wide),'exec'),env)
    return env
for name,text in [('bad_mjd','obs.ff 1400 not_an_mjd 1 ao -pp_dm 1 -pp_dme .1'),('nan_frequency','obs.ff nan 58000 1 ao -pp_dm 1 -pp_dme .1'),('missing_dm_value','obs.ff 1400 58000 1 ao -pp_dm -pp_dme .1')]:
    err,val,warn=capture(lambda text=text:parse_fixture(text))
    if err:
        passed=True;observed='exception='+err
    elif name=='bad_mjd':
        passed=False;observed=f'active count={val["counts"]["active"]}; recorded as directives={val["directives"]}'
    elif name=='nan_frequency':
        passed=not val['records'];observed=f'active count={val["counts"]["active"]}; frequency={val["records"][0]["frequency_mhz"] if val["records"] else None}'
    else:
        passed=val['dmcomplete']==0;observed=f'dmcomplete={val["dmcomplete"]}; pp_dm={val["records"][0]["pp_dm"] if val["records"] else None}'
    record('wideband_parser_'+name,'PASS' if passed else 'FAIL','Explicit invalid-row error or invalid metadata not counted as valid',observed,'actual wideband parser loop on fixture; not a report of malformed uploaded data')

# Re-execute original source content with __file__ redirected into scratch directories.
# This changes only OUT=Path(__file__).parent; uploaded inputs stay at their true paths.
scratch=Path(tempfile.mkdtemp(prefix='qstf-implementation-audit-'))
rerun_dirs={}
for label,path in [('real',real),('synthetic',synth),('wideband',wide)]:
    dest=scratch/label;dest.mkdir()
    env=dict(__name__='__main__',__file__=str(dest/path.name))
    stdout=io.StringIO()
    with contextlib.redirect_stdout(stdout):
        exec(compile(path.read_text(),str(path),'exec'),env)
    rerun_dirs[label]=dest
    record('rerun_'+label,'PASS','Original script finishes against current inputs with outputs redirected to scratch','completed without changing original output files','whole-script execution')
for label,path,files in [('real',real,['qstf_catalog.csv','qstf_sensitivity.csv','source_inventory.csv','candidate_window_records.csv','real-data-report.md']),('synthetic',synth,['test_results.csv','synthetic_scenarios.csv','synthetic-test-report.md']),('wideband',wide,['wideband_input_inventory.csv','wideband_candidate_window.csv','wideband-readiness-report.md'])]:
    for name in files:
        expected=path.parent/name;actual=rerun_dirs[label]/name
        same=expected.read_bytes()==actual.read_bytes()
        record('reproduce_'+name,'PASS' if same else 'FAIL','Byte-identical regenerated artifact', 'identical' if same else 'different','artifact reproducibility; images not byte-compared')
        if not same and name.endswith('.md'):
            delta=''.join(difflib.unified_diff(expected.read_text().splitlines(True),actual.read_text().splitlines(True),fromfile='published',tofile='regenerated'))
            (scratch/(label+'-report-diff.txt')).write_text(delta)

# Independently recalculate every real-data setting with local neighbor sums,
# not the dense kernel helper and not the synthetic pipeline.
previous=pd.read_csv(real.parent/'qstf_sensitivity.csv')
repro=[]
for p in sorted(Path('uploads').glob('*_NG15yr_nb.avg.res')):
    pulsar=p.name.split('_NG15yr')[0]
    v=np.loadtxt(p);v=v[np.argsort(v[:,0],kind='stable')]
    times=v[:,0]
    fields=[('unwhitened',v[:,2])]+([('provided_white',v[:,3])] if v.shape[1]==5 else [])
    for hw in (30.,90.,180.):
        for field,r_us in fields:
            sm=np.empty(len(times))
            for i,ti in enumerate(times):
                left=np.searchsorted(times,ti-hw,side='right');right=np.searchsorted(times,ti+hw,side='left')
                delta=times[left:right]-ti
                ww=.5*(1+np.cos(np.pi*delta/hw))
                sm[i]=np.dot(ww,np.abs(r_us[left:right])*1e-6)/ww.sum()
            ut,idx=np.unique(times,return_index=True);sv=sm[idx];dt=np.diff(ut)
            cfg=[(0.,1e-12),(9.,1e-12)]+([(0.,1e-9),(0.,1e-8)] if hw==90 else [])
            for a,eps in cfg:
                ss=np.maximum(sv,eps)
                # Independent, overflow-safe log-sum-exp expression.
                boost=1+a*np.exp(-np.logaddexp(0.,(ss-1e-6)/(.2e-6)))
                fv=1e-6/ss*boost
                integral=sum(float((fv[i]+fv[i+1])*.5*dt[i]) for i in range(len(dt)))
                q=integral/(ut[-1]-ut[0])
                rows=previous[(previous.pulsar==pulsar)&(previous.residual_field==field)&(previous.halfwidth_days==hw)&(previous.added_boost==a)&(previous.floor_s==eps)]
                assert len(rows)==1
                old=float(rows.ratio.iloc[0]);rel=abs(q-old)/abs(old)
                repro.append(dict(pulsar=pulsar,residual_field=field,halfwidth_days=hw,added_boost=a,floor_s=eps,published_ratio=old,independent_ratio=q,relative_difference=rel,status='PASS' if rel<1e-11 else 'FAIL'))
reprodf=pd.DataFrame(repro)
record('independent_all_real_ratios','PASS' if (reprodf.status=='PASS').all() else 'FAIL','All setting ratios agree to relative tolerance 1e-11',f'{int((reprodf.status=="PASS").sum())}/{len(reprodf)}; max relative difference={reprodf.relative_difference.max():.6g}','independent local-neighbor smoother and explicit interval sum')

# Audit current wideband records separately from adversarial parser fixtures.
actual_records=[]
for path in sorted(Path('uploads').glob('*.wb.tim')):
    actual_records.extend(parse_fixture(path.read_text())['records'])
finite_metadata=all(math.isfinite(r['frequency_mhz']) and math.isfinite(r['toa_uncertainty_us']) and Decimal(r['mjd']).is_finite() for r in actual_records)
record('current_wideband_numeric_metadata','PASS' if finite_metadata else 'FAIL','Finite frequency, uncertainty and numerical MJD in supplied timing rows',f'{len(actual_records)} active/commented rows scanned','current uploaded collection, including overlapping variants')
def valid_dm(r):
    try:return math.isfinite(float(r['pp_dm'])) and math.isfinite(float(r['pp_dme'])) and float(r['pp_dme'])>0
    except ValueError:return False
bad_dm=sum(not valid_dm(r) for r in actual_records if r['status']=='active')
record('current_wideband_dm_metadata','PASS' if bad_dm==0 else 'FAIL','Finite numeric DM and positive DM uncertainty in active supplied rows',f'{bad_dm} invalid active rows','current uploaded collection, including overlapping variants')
# Audit exposure to interpolation/gap policy.
base=pd.read_csv(real.parent/'qstf_catalog.csv');base=base[base.residual_field=='unwhitened']
window_inv=pd.read_csv(wide.parent/'wideband_input_inventory.csv')
directives_present=window_inv.unhandled_directives.astype('string').fillna('').ne('')
record('current_wideband_unhandled_directives','PASS' if not directives_present.any() else 'FAIL','No unhandled directives in this supplied collection',int(directives_present.sum()),'actual inventory; this is not a general parser test')
record('current_model_ntoa_checks','PASS' if window_inv.ntoa_matches_active.all() else 'FAIL','All associated models match active TOA counts',f'{int(window_inv.ntoa_matches_active.sum())}/{len(window_inv)}','count check only; not timing-model validation')
# Show precise interpolation-operator difference, not a bug against the declared choice.
trap=.5*(1+1/100);exact=math.log(100)/99
record('interpolation_operator_distinction','INFO','Distinguish linear weight from weight of linear S',f'two endpoints S/S_ref=1,100: mean trapezoid weight={trap}; integral mean for linearly interpolated S={exact}; quotient={trap/exact}','method sensitivity illustration; current report explicitly chooses weight interpolation')

with (OUT/'audit_checks.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(checks[0]));w.writeheader();w.writerows(checks)
reprodf.to_csv(OUT/'independent_ratio_checks.csv',index=False)
manifest=[]
for p in (real,synth,wide):
    src=p.read_text();tree=ast.parse(src)
    loc={n.name:f'{n.lineno}-{n.end_lineno}' for n in tree.body if isinstance(n,ast.FunctionDef)}
    manifest.append(dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),functions=loc))
summary=dict(check_count=len(checks),passes=sum(r['status']=='PASS' for r in checks),fails=sum(r['status']=='FAIL' for r in checks),info=sum(r['status']=='INFO' for r in checks),independent_rows=len(reprodf),independent_max_relative_difference=float(reprodf.relative_difference.max()),gap_median_pct=float(100*base.duration_fraction_gaps_over_90d.median()),gap_max_pct=float(100*base.duration_fraction_gaps_over_90d.max()),environment={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__,'pandas':pd.__version__},source_manifest=manifest,scratch=str(scratch))
# Scratch summary is for writing the review, not another user-facing artifact.
(scratch/'audit-summary.json').write_text(json.dumps(summary,indent=2))
print(json.dumps(summary,indent=2))
print('\nFAILED CONTRACT / REPRODUCIBILITY CHECKS')
for r in checks:
    if r['status']=='FAIL':print(r['check'],r['observed'])
