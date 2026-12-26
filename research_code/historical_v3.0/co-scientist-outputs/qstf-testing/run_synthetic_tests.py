"""Synthetic numerical checks, not observational or physical validation.
Run from workspace root: python3 co-scientist-outputs/qstf-testing/run_synthetic_tests.py
"""
from pathlib import Path
import csv
import math
import sys
import numpy as np
from scipy.special import expit

OUT = Path(__file__).parent
OUT.mkdir(parents=True, exist_ok=True)
checks = []

def check(name, condition, detail):
    checks.append(dict(test=name, status='PASS' if bool(condition) else 'FAIL', detail=detail))

def hann(k):
    if not isinstance(k, int) or k < 1:
        raise ValueError('k must be a positive integer')
    j = np.arange(-k, k+1)
    w = 1 + np.cos(np.pi*j/k)
    return w/w.sum()

def smooth_valid(residual, k):
    r = np.asarray(residual, dtype=float)
    if r.ndim != 1 or len(r) < 2*k+3 or not np.isfinite(r).all():
        raise ValueError('Need finite 1D residuals and at least 2k+3 samples')
    return np.convolve(np.abs(r), hann(k), mode='valid')

def weight(s, ref=1e-6, a=0., quiet=1e-6, width=.2e-6, floor=None):
    s = np.asarray(s, dtype=float)
    if not np.isfinite(s).all() or np.any(s < 0):
        raise ValueError('S must be finite and nonnegative')
    if not all(math.isfinite(float(v)) for v in (ref,a,quiet,width)) or ref <= 0 or a < 0 or width <= 0:
        raise ValueError('Require finite ref > 0, a >= 0, width > 0, quiet finite')
    if floor is not None:
        if not math.isfinite(floor) or floor <= 0:
            raise ValueError('floor must be finite and positive')
        s = np.maximum(s, floor)
    if np.any(s <= 0):
        raise ValueError('Undefined inverse residual; positive S or declared floor required')
    return ref/s*(1+a*expit((quiet-s)/width))

def integrate(t, s, **kwargs):
    t = np.asarray(t, dtype=float)
    s = np.asarray(s, dtype=float)
    if t.ndim != 1 or s.shape != t.shape or len(t) < 2 or not np.isfinite(t).all() or not np.all(np.diff(t)>0):
        raise ValueError('Times must be finite, strictly increasing, and match S')
    f = weight(s, **kwargs)
    span = float(t[-1]-t[0])
    duration = float(np.trapezoid(f,t))
    return duration, duration/span, span

def rejects(fn):
    try:
        fn()
    except ValueError:
        return True
    return False

for k in (1,2,8,32):
    w = hann(k)
    ok = np.all(w >= 0) and np.allclose(w,w[::-1],atol=1e-15) and abs(w.sum()-1)<1e-14 and np.argmax(w)==k and abs(w[0])+abs(w[-1])<1e-14
    check(f'hann_k_{k}',ok,'Nonnegative, symmetric, normalized; center maximum; endpoints zero')
check('hann_known_k2',np.allclose(hann(2),[0,.25,.5,.25,0]),str(hann(2).tolist()))
r = np.full(101,2e-6)
check('smoothing_constant',np.allclose(smooth_valid(r,8),2e-6,rtol=1e-13,atol=0),'Valid-window convolution preserves a constant residual magnitude')
check('smoothing_sign_symmetry',np.allclose(smooth_valid(r,8),smooth_valid(-r,8),rtol=0,atol=0),'R and -R give identical quiet statistics')
t = np.linspace(0,1000,101)
s = np.full_like(t,2e-6)
d,q,span = integrate(t,s)
check('constant_analytic_baseline',abs(q-.5)<1e-13 and abs(d-500)<1e-10,f'T_Q={d:.12g} s; ratio={q:.12g}; exact 500 s and 0.5')
db,qb,_ = integrate(t,s,a=9)
expected = .5*(1+9*expit(-5))
check('constant_analytic_boost',abs(qb-expected)<1e-13,f'Computed ratio={qb:.12g}; analytic={expected:.12g}')
sg = np.geomspace(1e-10,1e-3,1000)
check('weight_decreases_with_S',all(np.all(np.diff(weight(sg,a=a))<0) for a in (0,1,9)), 'Strictly decreasing across 1000 positive S values at a=0,1,9')
boosted = weight(sg,a=9)
baseline = weight(sg,a=0)
check('weight_increases_with_added_boost',np.all(boosted>=baseline) and float(weight(1e-6,a=9))>float(weight(1e-6,a=0)),'Nondecrease over full range and strict increase at the threshold; far-tail sigmoid can round to zero in floating-point arithmetic')
check('unamplified_is_inverse_residual',np.allclose(weight(sg,a=0),1e-6/sg,rtol=1e-14),'a=0 retains S_ref/S; it does not remove residual dependence')
check('reference_scaling',np.allclose(weight(sg,ref=3e-6,a=9),3*weight(sg,a=9),rtol=1e-14),'Tripling S_ref triples the weight')
check('boost_numerical_extremes',np.isfinite(weight(np.array([1e-15,1.]),a=1e4,width=1e-15)).all(),'Stable sigmoid avoids exponential overflow for extreme arguments')
check('zero_without_floor_rejected',rejects(lambda: weight([0.])), 'Zero S is rejected rather than silently integrated')
fz = float(weight(np.array([0.]),floor=1e-9)[0])
check('zero_with_declared_floor',math.isfinite(fz) and abs(fz-1000)<1e-10,f'S=0, epsilon=1e-9 s, a=0 gives weight {fz:.12g}')
check('floor_plateau',np.all(weight([0,1e-12,1e-10],floor=1e-9)==fz),'All values below a declared floor share the same weight')
check('negative_S_rejected',rejects(lambda: weight([-1e-6],floor=1e-9)),'Negative S remains an error even with a floor')
check('invalid_parameters_rejected',all(rejects(lambda kw=kw:weight([1e-6],**kw)) for kw in ({'ref':0},{'a':-1},{'width':0},{'floor':0})),'Reject zero reference, negative a, zero width, and zero floor')
check('nonfinite_input_rejected',rejects(lambda:weight([np.nan])) and rejects(lambda:integrate([0,np.inf],[1e-6,1e-6])),'NaN S and infinite times rejected')
check('invalid_times_rejected',all(rejects(lambda tt=tt:integrate(tt,[1e-6,1e-6])) for tt in ([1,1],[1,0])),'Duplicate/zero-span and decreasing times rejected')
# Exact analytic integral: S(t)=S_ref*(1+t/T), a=0 -> T_Q=T*ln(2).
errs=[]
for n in (17,33,65,129):
    tt=np.linspace(0,1000,n)
    dd,_,_=integrate(tt,1e-6*(1+tt/1000))
    errs.append(abs(dd-1000*np.log(2)))
orders=[math.log(errs[i]/errs[i+1],2) for i in range(3)]
check('quadrature_second_order',min(orders)>1.98 and max(orders)<2.02, 'Trapezoid observed orders: '+', '.join(f'{p:.6f}' for p in orders))
# Irregular times: manually computed trapezoid, no resampling implied.
ti=np.array([0.,1.,4.,10.]); si=np.array([1.,2.,4.,2.])*1e-6
expected_d=sum((1e-6/si[i]+1e-6/si[i+1])/2*(ti[i+1]-ti[i]) for i in range(3))
di,qi,sp=integrate(ti,si)
check('irregular_time_quadrature',abs(di-expected_d)<1e-13,f'Integration uses actual spacings; T_Q={di:.12g} s')
check('coordinate_identity',abs(di-qi*sp)<1e-13,'T_Q = ratio × span is an integrity identity, not independent validation')
# Numerical units test: convert all time-valued variables, including residual scales.
ds,qs,ss=integrate(ti/86400,si/86400,ref=1e-6/86400,quiet=1e-6/86400,width=.2e-6/86400,a=9,floor=1e-12/86400)
d0,q0,s0=integrate(ti,si,a=9,floor=1e-12)
check('consistent_time_unit_conversion',abs(qs-q0)<1e-12 and abs(ds*86400-d0)<1e-11,'Convert integration time, residuals, reference, quiet threshold, width, and floor together')

# Paired synthetic white-noise scenarios. No real backend labels or source identities.
rng=np.random.default_rng(20261117)
n=2049; k=8; trials=200
base_t=np.linspace(0,30*86400,n)
valid_t=base_t[k:-k]
scenario_rows=[]
for trial in range(trials):
    unit_noise=rng.normal(size=n)
    for sigma_us in (.5,1.,2.):
        smooth=smooth_valid(unit_noise*sigma_us*1e-6,k)
        for a in (0.,9.):
            dd,qq,ss=integrate(valid_t,smooth,a=a,floor=1e-12)
            scenario_rows.append(dict(experiment='white_noise_only',trial=trial,sigma_us=sigma_us,added_boost=a,floor_s=1e-12,ratio=qq,T_Q_s=dd,span_s=ss))
# Isolate floor effects on identical data containing an artificial quiet plateau.
plateau=np.full(n,1e-6); plateau[n//3:2*n//3]=0
ps=smooth_valid(plateau,k)
for eps in (1e-12,1e-9,1e-8,1e-7):
    dd,qq,ss=integrate(valid_t,ps,a=0,floor=eps)
    scenario_rows.append(dict(experiment='artificial_zero_plateau',trial=0,sigma_us='',added_boost=0,floor_s=eps,ratio=qq,T_Q_s=dd,span_s=ss))

summary=[]
for a in (0.,9.):
    for sig in (.5,1.,2.):
        vals=np.array([row['ratio'] for row in scenario_rows if row['experiment']=='white_noise_only' and row['added_boost']==a and row['sigma_us']==sig])
        summary.append((a,sig,float(np.median(vals)),float(np.quantile(vals,.025)),float(np.quantile(vals,.975))))
# A predeclared algebraic control on this baseline; not a discovery significance test.
rat=[]
for sig in (.5,1.,2.):
    rat.append(np.array([row['ratio'] for row in scenario_rows if row['experiment']=='white_noise_only' and row['added_boost']==0 and row['sigma_us']==sig]))
check('paired_noise_scale_control',np.allclose(rat[0],2*rat[1],rtol=1e-13) and np.allclose(rat[1],2*rat[2],rtol=1e-13),'At a=0 with inactive floor, scaling identical residuals inversely scales every ratio')

for name, rows in [('test_results.csv',checks),('synthetic_scenarios.csv',scenario_rows)]:
    with (OUT/name).open('w',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
passed=sum(r['status']=='PASS' for r in checks)
lines=['# QSTF corrected specification — synthetic numerical tests','',
'**Test date:** 17 November 2026. **Scope:** numerical verification and synthetic noise controls only; no real pulsar observations or physical proper-time model were tested.','',
f'## Summary: {passed}/{len(checks)} checks passed','',
'The prototype reproduces the analytic controls and expected invariances tested here. This is evidence that this implementation follows the selected equations in these cases—not evidence that QSTF measures physical time dilation or identifies a new source population.','',
'## 1. Numerical implementation tested','',
'- **Smoothing** — normalized centered Hann kernel, k = 8 for simulations (17 samples); valid windows only, discarding eight samples at each end. No padding, clipping, or timing-model fit.',
'- **Integration** — composite trapezoid of sampled weights using actual time spacings. Linear interpolation of the weights is implicit; this does not test integrating the nonlinear weight of a continuously interpolated S.',
'- **Integration support** — simulation span is the retained valid-window interval, not the full original 30-day input interval. No missing observations or gaps occur in the Monte Carlo runs. The separate irregular-time control does not validate a scientific gap model.',
'- **Parameters** — S_ref = 1 microsecond; S_q = 1 microsecond; w = 0.2 microsecond; added boost a = 0 or 9; epsilon = 10^-12 seconds unless varied explicitly. These are declared synthetic test settings, not recovered manuscript settings.',
'- **Implementation scope** — standalone Python prototype, not a comparison with the missing original QSTF code. Uses a numerically stable logistic function.',
'', '## 2. Analytic and defensive checks','',
'The detailed CSV records kernel normalization and shape, constant-field analytic solutions, sign symmetry, monotonicity, the unamplified baseline, reference scaling, sigmoid extremes, floor behavior, invalid-input rejection, time ordering, quadrature convergence, the coordinate identity, and consistent unit conversion.','',
f'The analytic quadrature control S(t) = S_ref × (1 + t/1000 s), with a = 0, has exact T_Q = 1000 ln(2) seconds. Observed refinement orders were {", ".join(f"{p:.6f}" for p in orders)}; this tests the integration rule with supplied S, not smoothing accuracy on observational data.','',
'## 3. Noise-only experiment','',
'Generated 200 independent standard-Gaussian sequences (seed 20261117), each sampled at 2,049 equally spaced times over 30 days. For each trial, the same realization was multiplied by residual scales of 0.5, 1, and 2 microseconds. Each was smoothed and processed at a = 0 and a = 9. All data are synthetic; there is no gravitational signal, astrophysical population, or physical proper-time effect in this generator. White-noise residuals are an elementary control, not a calibrated PTA noise model.','',
'| Added boost a | Synthetic residual sigma (microseconds) | Median r_Q | 2.5th percentile | 97.5th percentile |',
'|---:|---:|---:|---:|---:|']
for a,sig,med,lo,hi in summary:
    lines.append(f'| {a:g} | {sig:g} | {med:.6g} | {lo:.6g} | {hi:.6g} |')
lines += ['',
'Percentiles are the central 95% spread across synthetic realizations, not confidence intervals on observed pulsars or calibrated detection thresholds. Trials are independent; the six scenarios within each trial are paired, not independent.','',
'**Interpretation:** ordered groups arise from noise amplitude and the statistic alone. In the unamplified baseline, the ratios follow inverse scale exactly for these paired, inactive-floor inputs. This confirms a built-in dependence, not the manuscript’s historical dataset ranking. Turning off added boost does not remove that dependence.','',
'## 4. Floor sensitivity stress test','',
'An additional artificial series contains a central zero-residual plateau. It is a numerical stress case, not an observed event. The same series was processed at a = 0 with four floors.','',
'| Floor epsilon (seconds) | r_Q |','|---:|---:|']
for row in scenario_rows:
    if row['experiment']=='artificial_zero_plateau':
        lines.append(f'| {row["floor_s"]:.0e} | {row["ratio"]:.8g} |')
lines += ['',
'**Interpretation:** a positive floor makes the result finite but can set its magnitude when substantial quiet regions reach the floor. Thus a large ratio alone is not evidence of an astrophysical anomaly. This test does not establish that the original orphan or reported extremes were floor-driven.','',
'## 5. What remains untested','',
'- **Real observations** — NANOGrav/EPTA measurements, real backends, matched pulsars, the claimed ordering, and the orphan candidate.',
'- **Original implementation** — numerical equivalence to the unavailable code and its preprocessing.',
'- **Analysis choices** — observational window selection, realistic gaps, red/chromatic noise, timing-model fitting, reference calibration, clustering, and outlier false-alarm rates.',
'- **Physics** — a measurement model relating T_Q to physical proper time and an independent prediction that distinguishes it from known measurement effects.','',
'## Next empirical step','',
'Provide the original script/notebook and source timing files, or a provenance-documented residual table with pulsar, group_id, mjd, residual_s, and backend. The current uploads contain only the PDF. The synthetic tests can then become a baseline for a real-data reconstruction rather than a substitute for it.','',
'## Reproducibility','',
'The script `co-scientist-outputs/qstf-testing/run_synthetic_tests.py` generates this report and both CSV files. Run it from the workspace root with Python, NumPy, and SciPy. It does not fetch data or modify the manuscript.','',
'Outputs: `test_results.csv` has one row per numerical check; `synthetic_scenarios.csv` has 1,200 paired white-noise scenario rows plus four floor-stress rows. No observational inference or significance p-value is reported.']
if passed != len(checks):
    lines += ['', '## Failed checks', ''] + [f'- {r["test"]}: {r["detail"]}' for r in checks if r['status']=='FAIL']
(OUT/'synthetic-test-report.md').write_text('\n'.join(lines)+'\n')
print(f'{passed}/{len(checks)} checks passed')
for a,sig,med,lo,hi in summary: print('a',a,'sigma_us',sig,'median',med,'spread',lo,hi)
for row in scenario_rows:
    if row['experiment']=='artificial_zero_plateau':print('floor',row['floor_s'],'ratio',row['ratio'])
if passed != len(checks):
    for r in checks:
        if r['status']=='FAIL': print('FAIL',r)
    sys.exit(1)
