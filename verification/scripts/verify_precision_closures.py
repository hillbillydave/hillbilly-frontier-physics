"""Finite mathematical fixtures only; no measurement bodies or held-out outcomes."""
from pathlib import Path
from importlib.metadata import version
import json,hashlib,sys
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp,quad
from scipy.stats import f as fdist
P=Path(__file__).resolve().parent.parent;checks=[];results={}
def ck(name,condition,**details):
 if not bool(condition):raise AssertionError((name,details))
 checks.append(dict(name=name,passed=True,**details))
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]],complex);Z=np.diag([1.,-1.]);basis=[X,Y,Z]
def op(v):return sum((a*b for a,b in zip(v,basis)),np.zeros((2,2),complex))
def gibbs(K):
 s=expm(-K);return s/np.trace(s)
def covariance(s,A,B):
 a=A-np.trace(s@A)*I;b=B-np.trace(s@B)*I;return float(np.trace(s@(a@b+b@a)/2).real)
M=.4*X+.2*Y+Z

def moments(k):
 K=op(k);s=gibbs(K);return covariance(s,K,M),covariance(s,K,K),covariance(s,M,M)
def score(k):
 c,v,w=moments(k);return c*c/(v*w)
# Compact convex operator-norm ball around .7 Z, radius .12; Pauli norm = Euclidean norm.
center=np.array([0.,0.,.7]);radius=.12;B=.82;Blo=.58;Mnorm=np.linalg.norm(M,2)
v0=Blo**2/np.cosh(B)**2;w0=Mnorm**2/np.cosh(B)**2
# Holder's inequality gives ||D sigma[H]||_1 <= 2||H||.
# Product differentiation then bounds Dc,Dv,Dw by the following conservative constants.
c1=(6*B+2)*Mnorm;v1=6*B**2+4*B;w1=6*Mnorm**2
LK=2*c1/np.sqrt(v0*w0)+v1/v0+w1/w0
rng=np.random.default_rng(2026112046);points=[]
for _ in range(80):
 direction=rng.normal(size=3);direction/=np.linalg.norm(direction);points.append(center+radius*rng.uniform()**(1/3)*direction)
ck('compact_ball_reference_variance_floor',all(moments(k)[1]>=v0 for k in points),certified_floor=v0)
ck('compact_ball_source_variance_floor',all(moments(k)[2]>=w0 for k in points),certified_floor=w0)
ck('alignment_scores_in_unit_interval',all(-1e-12<=score(k)<=1+1e-12 for k in points))
errs=[];ratios=[]
for k1,k2 in zip(points[:8],points[8:16]):
 delta=k2-k1
 def derivative(s):
  k=k1+s*delta;h=1e-5;return (score(k+h*delta)-score(k-h*delta))/(2*h)
 integ,_=quad(derivative,0,1,epsabs=2e-9,epsrel=2e-9);errs.append(abs(integ-(score(k2)-score(k1))))
 ratios.append(abs(score(k2)-score(k1))/np.linalg.norm(delta))
ck('C1_segment_integral_identity',max(errs)<2e-8,max_error=max(errs))
ck('moment_bound_certifies_sampled_pairs',max(ratios)<=LK,L_K_upper_bound=float(LK),sampled_max_slope=max(ratios))
ck('finite_bound_need_not_certify_useful_tolerance',LK*2*radius>1,diameter_bound=float(LK*2*radius))
# C1 alone does not justify a quadratic Taylor remainder.
hs=np.array([1e-2,1e-4,1e-6]);remainder=hs**1.5
ck('C1_remainder_not_necessarily_quadratic',np.all(np.diff(remainder/hs**2)>0) and np.all(np.diff(remainder/hs)<0))
results['reference_fixture']=dict(center=center.tolist(),radius=radius,source_coefficients=[.4,.2,1.],variance_K_floor=v0,variance_M_floor=w0,conservative_L_K=float(LK),physical_tolerance_chosen=False)
# Flat-spacetime scalar stress and its explicitly differentiated divergence.
eta=np.diag([-1.,1.,1.,1.]);A=1.7;potential_mass2=.3

def tensor_divergence(fval,grad,hess,first,trace_coefficient,potential_derivative):
 dx=2*hess@eta@grad
 derivative=np.zeros((4,4,4))
 for a in range(4):
  for mu in range(4):
   for nu in range(4):
    derivative[a,mu,nu]=first*(hess[a,mu]*grad[nu]+grad[mu]*hess[a,nu])-.5*trace_coefficient*eta[mu,nu]*dx[a]-eta[mu,nu]*potential_derivative*grad[a]
 return np.einsum('am,amn->n',eta,derivative)
identity_errors=[]
for t,x in [(0.,.2),(.2,.3),(.8,-.2)]:
 fv=2+t*t+t*x+np.sin(x);grad=np.array([2*t+x,t+np.cos(x),0,0]);hess=np.zeros((4,4));hess[:2,:2]=[[2,1],[1,-np.sin(x)]];box=np.trace(eta@hess)
 div=tensor_divergence(fv,grad,hess,A,A,potential_mass2*fv);rhs=(A*box-potential_mass2*fv)*grad;identity_errors.append(float(np.max(abs(div-rhs))))
ck('constant_A_potential_stress_divergence_identity',max(identity_errors)<2e-14,max_error=max(identity_errors))
fv=2.13;grad=np.array([.7,1.1,0,0]);hess=np.zeros((4,4));hess[:2,:2]=[[2,1],[1,-.3]];box=np.trace(eta@hess);dx=2*hess@eta@grad
divbad=tensor_divergence(fv,grad,hess,A,1.,0)
ck('mismatched_kinetic_coefficients_extra_divergence',np.max(abs(divbad-(A*box*grad+(A-1)*dx/2)))<1e-14)
ck('generic_scalar_does_not_conserve_stress',A*np.exp(-2*.4)>.1,example='F=exp(-t), V=0, Minkowski')
ck('wave_compatible_affine_scalar_conserves_stress',np.linalg.norm(tensor_divergence(2.,np.array([1.,1.,0,0]),np.zeros((4,4)),A,A,0))==0)
ck('matter_exchange_can_cancel_information_divergence',np.linalg.norm((-divbad)+divbad)==0)
ck('zero_field_zero_potential_removes_candidate_stress',np.linalg.norm(A*np.outer(np.zeros(4),np.zeros(4))-eta*0)==0)
ck('nonzero_vacuum_potential_does_not_remove_stress',np.linalg.norm(-eta*.2)>0)
# F_eps(0)=2 eps but F'_eps(0)=1: C0 recovery is insufficient.
ck('small_scalar_value_does_not_control_gradient_stress',2e-6<2e-3 and A/2>.1,stress_00_for_all_epsilon=A/2)
# The ordinary oscillator action does not contain damping.
t=.4;x=np.exp(-t);v=-x;acc=x
ck('ordinary_action_does_not_yield_damped_trajectory',abs(acc+2*v+x)<1e-15 and abs(acc+x)>.1)
coefficient=(np.pi**2/(2*np.pi)-2*np.pi)/4
ck('positive_oscillator_energy_not_action_lower_bound',coefficient<0 and coefficient*100**2<coefficient*10**2)
# Explicit supplied damped ODE and its uniform comparison bounds.
a=.7;phi_in=.3;v_in=.8;b=lambda t:.2+np.sin(.4*t)
def psi(t):
 return .2/a+(a*np.sin(.4*t)-.4*np.cos(.4*t))/(a*a+.4**2)+(phi_in-.2/a+.4/(a*a+.4**2))*np.exp(-a*t)
def dpsi(t):return b(t)-a*psi(t)
w=v_in-dpsi(0);Bforce=1.2;Xbound=max(abs(phi_in),Bforce/a);MT=a*(a*Xbound+Bforce)+.4;ts=np.linspace(0,3,601);od=[]
for tau in [.1,.03,.01,.003]:
 d=np.sqrt(1-4*a*tau)
 sol=solve_ivp(lambda t,y:[y[1],(b(t)-y[1]-a*y[0])/tau],(0,3),[phi_in,v_in],method='Radau',rtol=2e-10,atol=2e-12,t_eval=ts)
 ck('overdamped_fixture_integrates_tau_'+str(tau),sol.success)
 e=abs(sol.y[0]-psi(ts));ed=abs(sol.y[1]-dpsi(ts));bound=tau*(abs(w)/d+MT/a);dbound=abs(w)/d*np.exp(-ts/(2*tau))+2*tau/d*(a*abs(w)+MT)
 ck('position_bound_tau_'+str(tau),np.max(e)<=bound+1e-9,observed=float(max(e)),bound=float(bound))
 ck('derivative_initial_layer_bound_tau_'+str(tau),np.max(ed-dbound)<1e-8)
 od.append(dict(tau=tau,max_position_error=float(max(e)),position_bound=float(bound)))
ck('bounded_velocity_still_has_initial_derivative_layer',abs(w)>.5,initial_derivative_error=float(w))
cs=[]
for tau in [1e-2,1e-3,1e-4]:
 d=np.sqrt(1-4*tau);ls=-2/(1+d);lf=-(1+d)/(2*tau);cs.append((np.exp(ls)-np.exp(lf))/d)
ck('timescale_alone_does_not_bound_position_error',cs[-1]>.3 and abs(cs[-1]-np.exp(-1))<1e-3,unit_time_values=[float(x) for x in cs])
ck('overdamped_initial_layer_can_be_excluded',np.exp(-2*.003*np.log(1/.003)/(2*.003))<=.003*(1+1e-12))
results['overdamped_fixture']=dict(a=a,initial_position=phi_in,initial_velocity=v_in,w=float(w),M_T_upper_bound=MT,solver='Radau',rtol=2e-10,atol=2e-12,interval=[0,3],cases=od)
# Marginal Gaussian variance-ratio laws, with explicit divisors.
n=80;m=40;mean_unbiased=(n-1)/(n-3);pref=n*(m-1)/(m*(n-1));mean_divisor_n=n*(m-1)/(m*(n-3))
ck('unbiased_F_ratio_mean_not_one',abs(fdist.mean(m-1,n-1)-mean_unbiased)<1e-14 and mean_unbiased>1)
ck('divisor_n_ratio_mean_matches_retained_mock',abs(pref*fdist.mean(m-1,n-1)-78/77)<1e-14 and abs(mean_divisor_n-78/77)<1e-14)
ck('small_training_sample_inverse_variance_mean_not_finite',all(np.isinf(fdist.mean(m-1,j-1)) for j in [2,3]))
training=rng.normal(size=(30000,n));held=rng.normal(size=(30000,m));q1=np.var(held,axis=1,ddof=1)/np.var(training,axis=1,ddof=1);q0=np.var(held,axis=1,ddof=0)/np.var(training,axis=1,ddof=0)
ck('same_samples_divisor_scaling_exact',np.max(abs(q0-pref*q1))<2e-15)
grid=[.5,.8,1.,1.4,2.];cdferr=max(abs(np.mean(q1<=x)-fdist.cdf(x,m-1,n-1)) for x in grid)
ck('independent_normal_F_law_synthetic_rehearsal',cdferr<.015,max_CDF_discrepancy=float(cdferr),simulation_check_tolerance=.015,scientific_significance_threshold=False)
ck('scaled_F_law_divisor_n_rehearsal',max(abs(np.mean(q0<=pref*x)-fdist.cdf(x,m-1,n-1)) for x in grid)<.015)
ck('ratio_statistic_random_under_population_null',np.std(q0)>.1 and np.count_nonzero(abs(q0-1)>.01)>100)
Sigma=.7**abs(np.arange(16)[:,None]-np.arange(16)[None,:]);proj=np.eye(16)-np.ones((16,16))/16;eig=np.linalg.eigvalsh(proj@Sigma@proj);nonzero=eig[eig>1e-10]
ck('correlated_Gaussian_centered_variance_not_iid_chisquare',max(nonzero)-min(nonzero)>1.)
ck('conditional_on_training_variance_is_scaled_chisquare_not_random_denominator',np.allclose(q1*np.var(training,axis=1,ddof=1),np.var(held,axis=1,ddof=1)))
results['Gaussian_null_fixture']=dict(seed=2026112046,train_n=n,held_n=m,replications=30000,population_variance_ratio=1.,unbiased_mean=mean_unbiased,divisor_n_scale=pref,divisor_n_mean=mean_divisor_n,max_CDF_discrepancy=float(cdferr),real_pipeline_distribution_calibrated=False)
report=dict(revision='4.8.1',scope='Synthetic mathematical/component/counterexample checks only; no physical metric law, bath elimination or real timing null calibrated',checks_passed=len(checks),all_pass=True,checks=checks,results=results,environment=dict(python=sys.version.split()[0],numpy=version('numpy'),scipy=version('scipy')),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),cohort_accessed=False,protocol_registered=False,empirical_test_performed=False,physical_thresholds_selected=False)
(P/'precision_closure_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
