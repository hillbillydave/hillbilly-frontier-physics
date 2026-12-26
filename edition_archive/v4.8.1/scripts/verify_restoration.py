"""Deterministic synthetic/component checks only. No observational files opened."""
from pathlib import Path
import json,hashlib,sys
from importlib.metadata import version
import numpy as np
from scipy.special import softmax
from scipy.optimize import brentq,linprog
from scipy.integrate import quad
P=Path(__file__).resolve().parent.parent
checks=[]
def ck(n,c,**kw):
 if not bool(c):raise AssertionError((n,kw))
 checks.append(dict(name=n,passed=True,**kw))
def D(p,q):return float(np.sum(p*np.log(p/q)))
K=1.2*np.array([0.,.8,1.9]);sig=softmax(-K);mu=sig@K;v=sig@((K-mu)**2);M=np.array([1.,-.4,.7]);gamma=.8;p_reset=.35
# Uniform reset closure is exact for every state, including off-diagonal perturbations.
B=gamma*p_reset*(mu*np.ones(3)-K)
ck('reset_adjoint_span',np.max(abs(B-(-gamma*p_reset*K+gamma*p_reset*mu)))<1e-15)
ck('reset_span_residual_zero',np.linalg.norm(B-np.column_stack([np.ones(3),K])@np.linalg.lstsq(np.column_stack([np.ones(3),K]),B,rcond=None)[0])<1e-14)
def proj(r):
 m=r@K
 a=brentq(lambda x:softmax(-K+x*K)@K-m,-50,50,xtol=1e-14)
 return softmax(-K+a*K)
# Best affine-in-K subtraction in operator norm: linear programming in diagonal case.
obj=np.array([0.,0.,1.]);AA=[];bb=[]
for k,m in zip(K,M):AA.extend([[-1,-k,-1],[1,k,-1]]);bb.extend([-m,m])
sol=linprog(obj,A_ub=AA,b_ub=bb,bounds=[(None,None),(None,None),(0,None)],method='highs');ck('M_affine_residual_LP_success',sol.success)
CM=np.sqrt(2)*sol.fun
split=[];ratios=[];closure=[]
for J in np.linspace(.1,.7,13):
 target=softmax(-K+J*M)
 for a in np.linspace(0,1,41):
  rho=(1-a)*sig+a*target;rp=proj(rho);delta=D(rho,rp);red=D(rp,sig)
  split.append(abs(D(rho,sig)-red-delta));rm=(rho-rp)@M;closure.append(abs((rho-rp)@B/np.sqrt(v)))
  if delta>1e-12:ratios.append(abs(rm)/np.sqrt(delta))
ck('Gibbs_entropy_split_533_states',max(split)<2e-12,max_error=max(split))
ck('static_M_Pinsker_bound',max(ratios)<=CM+1e-9,max_ratio=max(ratios),C_M=CM)
ck('reset_dynamic_residual_533_states',max(closure)<1e-13,max_abs=max(closure))
# Static response requires a source-dependent target; a fixed sigma has no such response.
h=1e-5;fd=(softmax(-K+h*M)@K-softmax(-K-h*M)@K)/(2*h*np.sqrt(v));cov=sig@((K-mu)*(M-sig@M))
ck('driven_target_susceptibility',abs(fd-cov/np.sqrt(v))<2e-10,numerical=fd,predicted=float(cov/np.sqrt(v)))
ck('fixed_target_source_blind',np.array_equal(softmax(-K),sig))
# Restored affine-chart coefficient, fixed reference at exp(-K0).
k0=np.array([0.,1.,2.]);p0=softmax(-k0);m0=p0@k0;v0=p0@((k0-m0)**2);C=np.sqrt(np.sum(np.array([1.,4.,1.])/p0));e=np.array([1.,-2.,1.])/C;n=p0*(k0-m0)/np.sqrt(v0)
ck('affine_tangent_trace',abs(sum(e))<1e-15)
ck('affine_tangent_energy',abs(e@k0)<1e-15)
ck('affine_reference_orthogonality',abs(sum(e*n/p0))<1e-15)
phi=1e-4;der=e@np.log((p0+phi*n)/p0);coef=-1/(v0*C)
ck('affine_second_order_coefficient',abs(der/phi**2-coef)<2e-4,estimated=float(der/phi**2),analytic=float(coef))
# Gibbs gap derivative: central finite difference along a valid reset direction.
rho=.6*sig+.4*softmax(-K+.5*M);dr=.7*(softmax(-K+.3*M)-rho)
def gap(r):return D(r,proj(r))
h=2e-5;numeric=(gap(rho+h*dr)-gap(rho-h*dr))/(2*h);identity=dr@np.log(rho/proj(rho))
ck('restored_gap_derivative_identity',abs(numeric-identity)<1e-9,numerical=float(numeric),identity=float(identity))
# User's memory example and the sharper finite-time factor.
g=.25;gb=5.;t=10.;omega=.5
R=quad(lambda u:g*g*np.exp(-gb*u)*(np.sin(omega*(t-u))-np.sin(omega*t)),0,t,epsabs=1e-14)[0]
bound=g*g*omega/gb**2;finite=bound*(1-(1+gb*t)*np.exp(-gb*t))
ck('memory_example_value',abs(abs(R)-2.323883143526139e-4)<1e-14,value=abs(R))
ck('memory_example_bound',abs(R)<=finite<=bound,bound=bound,finite_bound=finite)
ck('memory_regime_parameter',omega/gb==.1,epsilon_memory=omega/gb)
ck('projection_cosine_arithmetic',abs(.2206**2-.04866436)<1e-15,variance_fraction=.2206**2)
# Full specification is ours, not an attempted reconstruction of an unspecified user's seed.
seed=20261119;rng=np.random.default_rng(seed);train=rng.normal(size=(13,80));future=rng.normal(size=(13,40));shifted=future.copy();shifted[:6]*=1.45
null=np.var(future,axis=1,ddof=0)/np.var(train,axis=1,ddof=0);alt=np.var(shifted,axis=1,ddof=0)/np.var(train,axis=1,ddof=0)
ck('synthetic_array_dimensions',train.shape==(13,80) and future.shape==(13,40))
ck('paired_scale_ratio',np.allclose(alt[:6],1.45**2*null[:6]))
ck('unchanged_other_sources',np.array_equal(alt[6:],null[6:]))
ck('synthetic_variance_denominators_positive',np.all(np.var(train,axis=1)>0))
expected_null=(39/40)*(80/77);expected_shift=expected_null*(7+6*1.45**2)/13
ck('iid_null_expectation_above_one',expected_null>1,expectation=expected_null)
# Fixed s=0 derivative and coefficient cancellation checked above; generic claims remain unproved.
bench=dict(beta=1.2,E=[0.,.8,1.9],K=K.tolist(),M=M.tolist(),J_grid=np.linspace(.1,.7,13).tolist(),segment_weights=np.linspace(0,1,41).tolist(),states_tested=len(split),max_entropy_split_error=max(split),max_static_M_residual_over_sqrt_gap=max(ratios),static_M_bound=CM,max_dynamic_reset_residual=max(closure),memory_abs_R10=abs(R),memory_bound=bound,synthetic_seed=seed,synthetic_train_epochs=80,synthetic_future_epochs=40,synthetic_shifted_sources=6,synthetic_null_mean_ratio=float(null.mean()),synthetic_shift_mean_ratio=float(alt.mean()),iid_expected_null_ratio=expected_null,iid_expected_shift_ratio=expected_shift,variance_share_from_reported_cosine=.2206**2)
record=dict(revision='4.8.1',scope='Synthetic/algebraic/component checks, not physical or empirical validation',checks_passed=len(checks),checks=checks,benchmark=bench,user_numbers_not_independently_reproduced={'entropy_split_8.84e-14':'M, state grid and implementation not supplied; own fully specified fixture reported instead','residual_ratio_0.1411':'M/generator/residual definition missing; reset dynamic residual is exactly zero','cosine_0.2206':'operator and metric not supplied; squared-cosine arithmetic only is checked','synthetic_means_0.81_1.24':'seed, exact shifted subset and full algorithm missing; own fixture reported instead'},cohort_accessed=False,held_out_outcomes_opened=False,thresholds_invented=False)
record['environment']={'python':sys.version.split()[0],'numpy':version('numpy'),'scipy':version('scipy'),'rng':'NumPy default_rng / PCG64'}
record['script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
(P/'restoration_checks.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps(bench,indent=2));print('Passed',len(checks),'new scoped checks')
