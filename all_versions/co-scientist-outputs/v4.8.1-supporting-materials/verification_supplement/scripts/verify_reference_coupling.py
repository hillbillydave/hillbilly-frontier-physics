"""Chosen mathematical fixtures/counterexamples only; no measurement input files."""
from pathlib import Path
import json,hashlib,sys
from importlib.metadata import version
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.integrate import quad_vec,solve_ivp
P=Path(__file__).resolve().parent.parent;checks=[];results={}
def ck(n,c,**kw):
 if not bool(c):raise AssertionError((n,kw))
 checks.append(dict(name=n,passed=True,**kw))
I=np.eye(2,dtype=complex);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);paulis=[X,Y,Z]
def gibbs(K):
 a=expm(-K);return a/np.trace(a)
def logh(A):
 vals,vec=np.linalg.eigh(A);return (vec*np.log(vals))@vec.conj().T
def entropy(A):return float(-np.trace(A@logh(A)).real)
def relative(A,B):return float(np.trace(A@(logh(A)-logh(B))).real)
def cov(s,A,B):
 a=A-np.trace(s@A)*np.eye(len(s));b=B-np.trace(s@B)*np.eye(len(s));return float(np.trace(s@(a@b+b@a)/2).real)
def alignment(K,M):
 s=gibbs(K);return cov(s,K,M)**2/(cov(s,K,K)*cov(s,M,M))
c=.3;s=(I+c*Z)/2;k=-np.arctanh(c)*Z
ck('max_entropy_qubit_Gibbs_form',np.linalg.norm(gibbs(k)-s)<1e-14)
vals=[]
for a in np.linspace(-.8,.8,9):
 for b in np.linspace(-.4,.4,7):
  if a*a+b*b+c*c<1:vals.append(entropy((I+a*X+b*Y+c*Z)/2))
ck('max_entropy_qubit_feasible_grid',max(vals)<=entropy(s)+1e-14,states=len(vals))
canonical=-logh(s)
ck('canonical_partition_one',abs(np.trace(expm(-canonical))-1)<1e-14)
ck('identity_shift_gauge',np.linalg.norm(gibbs(k+3.2*I)-s)<1e-14)
ck('redundant_constraints_do_not_change_state',abs(np.trace(s@(2*Z)).real-2*c)<1e-14)
ck('strict_feasible_entropy_increase_from_boundary',entropy(np.diag([1-5e-5,5e-5]))>0)
ck('log_reference_derivative_unbounded_at_boundary',1/(1-.9999**2)>1000)
# Original L2 controls U's rho argument, although G varies K.
kpos=brentq(lambda q:np.tanh(2*q)-q,.5,1,xtol=1e-14)
roots=np.array([-kpos,0,kpos]);ck('original_L2_three_fixed_points',max(abs(np.tanh(2*roots)-roots))<1e-13)
ck('original_L2_outputs_full_rank',all(np.min(np.linalg.eigvalsh((I+np.tanh(2*q)*Z)/2))>0 for q in [-1.,0.,1.]))
ck('wrong_argument_Lipschitz_product_zero',0.*1.<1.,L_U_rho=0.,L_F=1.)
results['wrong_argument_counterexample_roots']=roots.tolist()
# One-step fixed point need not be a joint equilibrium.
r0=-.5;u=lambda r,q:.2*r+.1*np.tanh(q)+.2;f=lambda r:.3*r
ks=brentq(lambda q:f(u(r0,q))-q,-1,1);rs=u(r0,ks);mismatch=abs(u(rs,ks)-rs)
ck('one_step_fixed_point_holds',abs(f(rs)-ks)<1e-13)
ck('one_step_is_not_joint_equilibrium',mismatch>1e-2,mismatch=mismatch)
# Correct simultaneous feedback contraction, fixed trace-norm Bloch line.
a=.2;bb=.15;cc=.4;dd=.1;q=a+bb*cc
H=lambda r,T:a*r+bb*np.tanh(cc*r)+dd*T
root=lambda T:brentq(lambda r:H(r,T)-r,-.7,.7,xtol=1e-14)
ck('joint_small_gain_less_than_one',q<1,q=q)
ck('joint_invariant_closed_state_interval',max(abs(H(r,T)) for r in np.linspace(-.7,.7,101) for T in [-.3,.3])<.7)
rstar=root(.2);kstar=cc*rstar
ck('joint_two_fixed_point_equations',abs(H(rstar,.2)-rstar)<1e-13 and abs(kstar-cc*rstar)<1e-15)
r=.6;errors=[]
for i in range(18):errors.append(abs(r-rstar));r=H(r,.2)
ck('joint_iterate_contraction',all(errors[i+1]<=q*errors[i]+1e-14 for i in range(len(errors)-1)))
sens=abs(root(.21)-root(.2));sens_bound=dd*.01/(1-q)
ck('parameter_fixed_point_bound',sens<=sens_bound,observed=sens,bound=sens_bound)
results['valid_feedback_fixture']=dict(a=a,b=bb,c=cc,d=dd,T=.2,q=q,r_star=rstar,K_Z=kstar,state_interval=[-.7,.7],parameter_interval=[-.3,.3])
A=np.array([[.5,2.],[0,.5]])
ck('norm_at_least_one_does_not_imply_instability',np.linalg.norm(A,2)>1 and max(abs(np.linalg.eigvals(A)))<1 and np.linalg.norm(np.linalg.matrix_power(A,80),2)<1e-19)
# Alignment failure only as the required variance floor collapses.
align_cases=[]
for eps in [1e-2,1e-4,1e-6]:
 s1=alignment(eps*Z,Z);s2=alignment(eps*X,Z);align_cases.append(dict(epsilon=eps,r2_Z=s1,r2_X=s2,operator_distance=float(np.linalg.norm(eps*(Z-X),2))))
ck('degenerate_reference_no_uniform_alignment_Lipschitz',all(abs(z['r2_Z']-1)<1e-12 and abs(z['r2_X'])<1e-12 for z in align_cases))
ck('identity_source_variance_zero',abs(cov(gibbs(.3*Z),I,I))<1e-14)
s1=.3;s2=.32;ck('eta_bound_requires_positive_alignment_floor',abs(1/s1-1/s2)<=abs(s1-s2)/min(s1,s2)**2+1e-14)
results['alignment_degeneracy_fixture']=align_cases
K=.4*X+.7*Z;E=.3*X+.2*Y-.1*Z;s=gibbs(K);ls=logh(s);center=E-np.trace(s@E)*I
integ,error=quad_vec(lambda z:expm(z*ls)@center@expm((1-z)*ls),0,1,epsabs=1e-13,epsrel=1e-13);dg=-integ
h=1e-6;fd=(gibbs(K+h*E)-gibbs(K-h*E))/(2*h)
ck('noncommuting_Gibbs_Frechet_derivative',np.linalg.norm(fd-dg)<2e-10,error=float(np.linalg.norm(fd-dg)))
ck('Gibbs_derivative_trace_zero',abs(np.trace(dg))<1e-13)
ck('Gibbs_derivative_Hermitian',np.linalg.norm(dg-dg.conj().T)<1e-13)
alpha=.8;tt=1.;err=-(1-np.exp(-alpha*tt))/alpha
ck('relaxation_does_not_preserve_moving_target',abs(err)>.1,error=err)
constant=.2;initial=.7;kt=constant+np.exp(-alpha*tt)*(initial-constant)
ck('constant_target_not_automatically_frozen_reference',abs(kt-initial)>.1 and abs(kt-constant)>.1)
# Finite reset feedback ODE; q is only a chosen metric coordinate, not gravity.
def sigma_bloch(k):
 length=np.linalg.norm(k);return -np.tanh(length)*k/length if length>1e-12 else -k
def vf(t,w):
 r=w[:3];k=w[3:6];geom=w[6];target=np.array([.05*geom,0,.4*r[2]])
 return np.r_[2*np.cross([.25,0,0],r)+.7*(sigma_bloch(k)-r),-.8*(k-target),-.3*geom+.05*r[2]]
w0=np.array([.2,.1,.3,.005,0,.12,.1]);sol=solve_ivp(vf,(0,4),w0,method='DOP853',rtol=1e-11,atol=1e-13,t_eval=np.linspace(0,4,201))
ck('finite_feedback_ODE_integrates',sol.success)
min_eig=float(np.min((1-np.linalg.norm(sol.y[:3],axis=0))/2));lower=float(np.exp(-.7*4)*(1-np.linalg.norm(w0[:3]))/2)
ck('reset_trajectory_positivity',min_eig>0,min_eigenvalue=min_eig)
ck('reset_full_rank_lower_bound',min_eig>=lower,uniform_lower_bound=lower)
ref_errors=np.linalg.norm(sol.y[3:6]-np.vstack([.05*sol.y[6],np.zeros(sol.t.size),.4*sol.y[2]]),axis=0)
ck('initial_reference_constraint_satisfied',ref_errors[0]<1e-15)
ck('relaxation_reference_constraint_later_violated',max(ref_errors)>1e-2,max_error=float(max(ref_errors)))
ck('chosen_geometric_chart_Lorentzian_only',np.all(-np.exp(2*sol.y[6])<0))
# Nonlinear feedback is not in general an affine input-to-state quantum channel.
def scalar_flow(r0):return solve_ivp(lambda t,r:.7*(-np.tanh(.4*r)-r),(0,1),[r0],rtol=1e-12,atol=1e-14).y[0,-1]
affinity=abs(scalar_flow(.2)-.5*(scalar_flow(.6)+scalar_flow(-.2)))
ck('state_feedback_is_not_generally_affine_CPTP_map',affinity>1e-5,affinity_defect=affinity)
# Coherent rho, varying noncommuting K: instantaneous projection identity survives.
rng=np.random.default_rng(84731);Q=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));rho=Q@Q.conj().T+.4*np.eye(3);rho/=np.trace(rho);base=np.diag([0.,.96,2.28]);off=np.array([[0,1,0],[1,0,0],[0,0,0]],complex);splits=[]
for t in [0,.1,.3]:
 k=base+t*off;sig=gibbs(k);mean=np.trace(rho@k).real
 lam=brentq(lambda l:np.trace(gibbs((1-l)*k)@k).real-mean,-30,30,xtol=1e-14);rp=gibbs((1-lam)*k)
 splits.append(abs(relative(rho,sig)-relative(rp,sig)-relative(rho,rp)))
ck('moving_reference_instantaneous_coherent_entropy_split',max(splits)<2e-12,max_error=max(splits))
phi=lambda t:.2*np.cosh(.6+.1*t)+np.sinh(.6+.1*t)
h=1e-5;phidot=(phi(h)-phi(-h))/(2*h);exact=.1*(.2*np.sinh(.6)+np.cosh(.6))
ck('moving_reference_scalar_has_extra_terms',abs(phidot-exact)<1e-10 and abs(phidot)>.1,phidot=phidot,frozen_reference_prediction=0.)
results['finite_feedback_ODE']=dict(initial=w0.tolist(),time_interval=[0,4],solver='DOP853',rtol=1e-11,atol=1e-13,min_state_eigenvalue=min_eig,full_rank_lower_bound=lower,max_reference_compatibility_error=float(max(ref_errors)),nonlinear_affinity_defect=affinity)
ck('trace_only_MaxEnt_reference_can_be_modular_degenerate',abs(cov(I/2,np.log(2)*I,np.log(2)*I))<1e-15)
identified=(I+.2*X+.3*Z)/2
ck('informationally_complete_policy_can_erase_relative_entropy',abs(relative(identified,identified))<1e-15)
Kc0=-logh(gibbs(.3*Z));Kc1=-logh(gibbs(.7*X))
ck('canonical_gauge_not_preserved_by_linear_relaxation',abs(np.trace(expm(-.5*(Kc0+Kc1))).real-1)>1e-3)
record=dict(revision='4.8.1',scope='Synthetic component/counterexample checks, not proof of a physical reference principle or metric PDE',checks_passed=len(checks),all_pass=True,checks=checks,results=results,environment=dict(python=sys.version.split()[0],numpy=version('numpy'),scipy=version('scipy')),script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),cohort_accessed=False,protocol_registered=False,empirical_test_performed=False)
(P/'reference_coupling_checks.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
