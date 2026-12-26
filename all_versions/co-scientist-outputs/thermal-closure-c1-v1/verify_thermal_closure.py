"""C1 thermal benchmark checks; synthetic states only, no observational inputs."""
from pathlib import Path
from datetime import datetime, timezone
import json,hashlib
import sympy as S
import numpy as np
import scipy
from scipy.special import expit
from scipy.linalg import expm
P=Path(__file__).parent
checks={};errors={}
def symbolic(name,expr):
 ok=S.simplify(expr)==0;checks[name]=bool(ok)
 if not ok:raise AssertionError(name+': '+str(expr))
def numeric(name,error,tol):
 error=float(error);errors[name]={'maximum_absolute_error':error,'tolerance':tol};checks[name]=bool(np.isfinite(error) and error<=tol)
 if not checks[name]:raise AssertionError(name+': '+str(error))
def condition(name,value):
 checks[name]=bool(value)
 if not checks[name]:raise AssertionError(name)
q0=S.symbols('q0',positive=True);p0=1-q0;ss=S.sqrt(p0*q0);theta=S.symbols('theta',positive=True)
A=theta*S.diag(-q0,p0);sigma=S.diag(p0,q0);v=S.simplify(S.trace(sigma*A*A));n=S.diag(-ss,ss)
phi=S.symbols('phi',real=True);q=q0+ss*phi
symbolic('centered_modular_observable',S.trace(sigma*A))
symbolic('modular_variance',v-theta**2*p0*q0)
symbolic('tangent_trace_zero',S.trace(n))
symbolic('population_BKM_unit_norm',n[0,0]**2/p0+n[1,1]**2/q0-1)
symbolic('closure_exact_population_coordinate',S.trace((S.diag(1-q,q)-sigma)*A)/(theta*ss)-phi)
D=(1-q)*S.log((1-q)/p0)+q*S.log(q/q0)
symbolic('entropy_value_at_reference',D.subs(phi,0))
symbolic('entropy_linear_term_zero',S.diff(D,phi).subs(phi,0))
symbolic('entropy_quadratic_coefficient',S.diff(D,phi,2).subs(phi,0)/2-S.Rational(1,2))
symbolic('entropy_cubic_coefficient',S.diff(D,phi,3).subs(phi,0)/6-(q0-p0)/(6*ss))
symbolic('entropy_quartic_coefficient',S.diff(D,phi,4).subs(phi,0)/24-(p0**3+q0**3)/(12*p0*q0))
symbolic('exact_population_Fisher_pullback',S.diff(q,phi)**2*(1/q+1/(1-q))-p0*q0/(q*(1-q)))
r=S.symbols('r',positive=True)
symbolic('population_arclength_metric',S.diff(2*S.asin(S.sqrt(r)),r)**2-1/(r*(1-r)))
# Reference-parameter variation, with independent state population qstate.
qstate=S.symbols('qstate',real=True);qtheta=1/(1+S.exp(theta));stheta=S.sqrt(qtheta*(1-qtheta));C=(qstate-qtheta)/stheta
symbolic('closure_reference_parameter_derivative',S.diff(C,theta)-stheta-(1-2*qtheta)*C/2)
Dtheta=(1-qstate)*S.log((1-qstate)/(1-qtheta))+qstate*S.log(qstate/qtheta)
symbolic('entropy_reference_parameter_derivative',S.diff(Dtheta,theta)-(qstate-qtheta))
g,J=S.symbols('g J',real=True);qtarget=1/(1+S.exp(theta+g*J))
symbolic('thermal_target_linear_response',S.diff(qtarget,J).subs(J,0)+g*qtheta*(1-qtheta))
Gamma,gd,tt=S.symbols('Gamma gamma_d time',positive=True);qi,qt=S.symbols('qi qt',real=True)
qsol=qt+(qi-qt)*S.exp(-Gamma*tt)
symbolic('population_exact_solution',S.diff(qsol,tt)+Gamma*(qsol-qt))
cinit,E=S.symbols('cinit E',real=True);csol=cinit*S.exp((S.I*E-Gamma/2-gd)*tt)
symbolic('coherence_exact_solution',S.diff(csol,tt)-(S.I*E-Gamma/2-gd)*csol)
symbolic('transverse_norm_decay',S.diff(cinit**2*S.exp(-(Gamma+2*gd)*tt),tt)+(Gamma+2*gd)*cinit**2*S.exp(-(Gamma+2*gd)*tt))
w=S.symbols('omega',real=True);s0=S.symbols('s0',positive=True);chi=-Gamma*s0*g/(Gamma-S.I*w)
symbolic('retarded_frequency_susceptibility',(Gamma-S.I*w)*chi+Gamma*s0*g)
# Instantaneous-reference cancellation for a time-dependent linear drive.
js=S.Function('J')(tt);pf=S.Function('phi_fixed')(tt);pi=pf+s0*g*js
symbolic('instantaneous_reference_driven_by_source_derivative',(S.diff(pi,tt)+Gamma*pi).subs(S.diff(pf,tt),-Gamma*pf-Gamma*s0*g*js)-s0*g*S.diff(js,tt))
symbolic('fixture_entropy_cubic',((q0-p0)/(6*ss)).subs(q0,S.Rational(1,4))+S.sqrt(3)/9)
symbolic('fixture_entropy_quartic',((p0**3+q0**3)/(12*p0*q0)).subs(q0,S.Rational(1,4))-S.Rational(7,36))
# Numerical helpers retain both coherent and population directions.
def state(q,c):return np.array([[1-q,c],[np.conj(c),q]],dtype=complex)
def logm_h(rho):
 ev,U=np.linalg.eigh(rho)
 if ev.min()<=0:raise ValueError('Full-rank positive state required')
 return (U*np.log(ev))@U.conj().T
def relent(rho,sig):return float(np.trace(rho@(logm_h(rho)-logm_h(sig))).real)
def spectral_D(q,c,pref):
 R=np.sqrt((1-2*q)**2+4*abs(c)**2);vals=np.array([(1+R)/2,(1-R)/2])
 return float(np.sum(vals*np.log(vals))-(1-q)*np.log(1-pref)-q*np.log(pref))
def bkm(rho,X,Y):
 ev,U=np.linalg.eigh(rho);X=U.conj().T@X@U;Y=U.conj().T@Y@U
 coeff=np.empty((2,2))
 for i in range(2):
  for j in range(2):
   coeff[i,j]=1/ev[i] if abs(ev[i]-ev[j])<1e-12 else (np.log(ev[i])-np.log(ev[j]))/(ev[i]-ev[j])
 return float(sum(coeff[i,j]*X[i,j]*Y[j,i] for i in range(2) for j in range(2)).real)
def omega(rho,X):
 ev,U=np.linalg.eigh(rho);XX=U.conj().T@X@U;coef=np.empty((2,2))
 for i in range(2):
  for j in range(2):coef[i,j]=ev[i] if abs(ev[i]-ev[j])<1e-12 else (ev[i]-ev[j])/(np.log(ev[i])-np.log(ev[j]))
 return U@(coef*XX)@U.conj().T
rng=np.random.default_rng(20261118);fixture_theta=float(np.log(3));errs={k:[] for k in ['D','BKM','free_energy','unitary','K_response','metric_response','Hessian']}
for theta0 in [.05,.7,fixture_theta,3.,8.]:
 qr=float(expit(-theta0));pr=1-qr;sig=state(qr,0);scale=np.sqrt(pr*qr);ell=theta0/(pr-qr);AA=np.diag([-theta0*qr,theta0*pr]);VV=theta0**2*pr*qr
 for _ in range(8):
  qq=float(rng.uniform(.12,.88));cc=.4*np.sqrt(qq*(1-qq))*np.exp(1j*rng.uniform(-np.pi,np.pi));rho=state(qq,cc)
  errs['D'].append(abs(relent(rho,sig)-spectral_D(qq,cc,qr)))
  dq=float(rng.normal());dc=complex(rng.normal(),rng.normal());X=np.array([[-dq,dc],[np.conj(dc),dq]])
  errs['BKM'].append(abs(bkm(sig,X,X)-(dq*dq/(pr*qr)+2*ell*abs(dc)**2)))
  H=np.diag([0,theta0]);entropy=lambda rr:-float(np.trace(rr@logm_h(rr)).real)
  free=lambda rr:float(np.trace(rr@H).real)-entropy(rr)
  errs['free_energy'].append(abs(relent(rho,sig)-(free(rho)-free(sig)))) # beta_T=1 fixture
  raw=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2));herm=(raw+raw.conj().T)/2;U=expm(1j*herm)
  closure=lambda rr,sg,aa:float(np.trace((rr-sg)@aa).real)/np.sqrt(float(np.trace(sg@aa@aa).real))
  errs['unitary'].append(abs(closure(rho,sig,AA)-closure(U@rho@U.conj().T,U@sig@U.conj().T,U@AA@U.conj().T)))
  dK=herm;K=np.diag([0,theta0]);hh=1e-5
  thermal=lambda KK:expm(-KK)/np.trace(expm(-KK))
  numerical=(thermal(K+hh*dK)-thermal(K-hh*dK))/(2*hh)
  analytic=-omega(sig,dK-np.trace(sig@dK)*np.eye(2))
  errs['K_response'].append(float(np.max(abs(numerical-analytic))))
  # Full closure variation, including a noncommuting variation of K.
  hhh=2e-6;dR=X*.015
  def from_K(rr,KK):
   sg=thermal(KK);aa=KK-np.trace(sg@KK)*np.eye(2)
   return closure(rr,sg,aa)
  cval=closure(rho,sig,AA);dsig=analytic
  dvar=float((np.trace(dsig@AA@AA)+np.trace(sig@(AA@dK+dK@AA))).real)
  dC=float((np.trace((dR-dsig)@AA)+np.trace((rho-sig)@dK)).real)/np.sqrt(VV)-cval*dvar/(2*VV)
  nC=(from_K(rho+hhh*dR,K+hhh*dK)-from_K(rho-hhh*dR,K-hhh*dK))/(2*hhh)
  errs['metric_response'].append(abs(nC-dC))
  # Reference-independent entropy Hessian at the current coherent state.
  X=X*.01;hh=2e-4
  hes=(relent(rho+hh*X,sig)+relent(rho-hh*X,sig)-2*relent(rho,sig))/hh**2
  errs['Hessian'].append(abs(hes-bkm(rho,X,X)))
numeric('exact_coherent_relative_entropy',max(errs['D']),2e-12)
numeric('full_reference_BKM_metric',max(errs['BKM']),2e-9)
numeric('thermal_free_energy_identity',max(errs['free_energy']),2e-12)
numeric('joint_unitary_invariance_of_closure',max(errs['unitary']),5e-11)
numeric('noncommuting_modular_Gibbs_response',max(errs['K_response']),2e-8)
numeric('general_closure_first_variation',max(errs['metric_response']),3e-6)
numeric('coherent_entropy_Hessian_is_BKM',max(errs['Hessian']),2e-7)
# Direct GKSL generator and exact finite-time quantum channel.
qd_sym,lam_sym,deph_sym=S.symbols('qeq lambda_decay dephasing_factor',real=True)
a_choi=1-qd_sym*(1-lam_sym);d_choi=qd_sym+(1-qd_sym)*lam_sym
symbolic('channel_Choi_block_determinant',a_choi*d_choi-lam_sym*deph_sym**2-(lam_sym*(1-deph_sym**2)+qd_sym*(1-qd_sym)*(1-lam_sym)**2))
def dissipator(L,X):return L@X@L.conj().T-(L.conj().T@L@X+X@L.conj().T@L)/2
def generator(X,EE,G,qd,deph):
 H=np.diag([0,EE]);down=np.array([[0,np.sqrt(G*(1-qd))],[0,0]]);up=np.array([[0,0],[np.sqrt(G*qd),0]]);sz=np.diag([1,-1])*np.sqrt(deph/2)
 return -1j*(H@X-X@H)+sum((dissipator(L,X) for L in [down,up,sz]),start=np.zeros((2,2),complex))
def channel(X,time,EE,G,qd,deph):
 decay=np.exp(-G*time);tr=np.trace(X);qout=decay*X[1,1]+qd*(1-decay)*tr;cc=np.exp((1j*EE-G/2-deph)*time)
 return np.array([[tr-qout,cc*X[0,1]],[np.conj(cc)*X[1,0],qout]])
basis=[]
for i in range(2):
 for j in range(2):
  X=np.zeros((2,2),complex);X[i,j]=1;basis.append(X)
errors_gen=[];errors_chan=[];errors_trace=[];minchoi=1;maxrho_neg=0;coherence_errors=[];zero_coherence=[]
for EE,G,qd,deph in [(1.,.8,.25,0.),(.4,1.2,.4,.15),(2.,.3,.1,.4)]:
 for _ in range(6):
  qq=float(rng.uniform(.1,.9));cc=.5*np.sqrt(qq*(1-qq))*np.exp(1j*rng.uniform(-3,3));rr=state(qq,cc)
  out=generator(rr,EE,G,qd,deph)
  expected=np.array([[G*(qq-qd),(1j*EE-G/2-deph)*cc],[(-1j*EE-G/2-deph)*np.conj(cc),-G*(qq-qd)]])
  errors_gen.append(float(np.max(abs(out-expected))))
  mat=np.column_stack([generator(X,EE,G,qd,deph).reshape(-1) for X in basis])
  time=.73;rrnew=channel(rr,time,EE,G,qd,deph)
  via=(expm(mat*time)@rr.reshape(-1)).reshape(2,2)
  errors_chan.append(float(np.max(abs(via-rrnew))))
  maxrho_neg=max(maxrho_neg,max(0.,-float(np.linalg.eigvalsh(rrnew).min())))
  coherence_errors.append(abs(abs(rrnew[0,1])**2-abs(cc)**2*np.exp(-(G+2*deph)*time)))
 for time in [.01,.3,2.]:
  choi=np.zeros((4,4),complex)
  for idx,X in enumerate(basis):
   Y=channel(X,time,EE,G,qd,deph);choi+=np.kron(X,Y);errors_trace.append(abs(np.trace(Y)-np.trace(X)))
  minchoi=min(minchoi,float(np.linalg.eigvalsh(choi).min()))
  zero_coherence.append(abs(channel(state(.3,0),time,EE,G,qd,deph)[0,1]))
numeric('GKSL_generator_matches_population_and_coherence_equations',max(errors_gen),2e-13)
numeric('exact_channel_matches_matrix_exponential',max(errors_chan),2e-13)
numeric('channel_preserves_trace_on_matrix_basis',max(errors_trace),2e-13)
condition('sampled_quantum_channels_completely_positive',minchoi>=-2e-13)
numeric('sampled_evolved_states_positive',maxrho_neg,2e-13)
numeric('transverse_coherence_decay_matches_exact_law',max(coherence_errors),2e-13)
numeric('diagonal_state_submanifold_is_invariant',max(zero_coherence),2e-13)
# Static source does excite fixed-reference phi; the moving reference cancels it.
theta0=fixture_theta;qr=float(expit(-theta0));scale=np.sqrt(qr*(1-qr));gj=.2;jval=.4;qj=float(expit(-(theta0+gj*jval)))
condition('fixed_reference_static_source_has_nonzero_response',abs((qj-qr)/scale)>1e-4)
relaxed=channel(state(qr,0),40.,theta0+gj*jval,1.,qj,.1)
numeric('instantaneous_reference_static_equilibrium_response_zero',abs((relaxed[1,1]-qj)/np.sqrt(qj*(1-qj))),1e-12)
hj=1e-5;num=((expit(-(theta0+gj*hj))-qr)/scale-(expit(-(theta0-gj*hj))-qr)/scale)/(2*hj)
numeric('static_source_linear_susceptibility',abs(num+scale*gj),1e-10)
files=[P/'benchmark_spec.json',Path('co-scientist-outputs/gravity-derivation-v1/gravity_derivation.md')]
if (P/'thermal_closure.md').exists():files.append(P/'thermal_closure.md')
record={'created_at':datetime.now(timezone.utc).isoformat(),'scope':'Exact algebra and synthetic two-level states; conditional toy excitation theorem, no physical gravity validation',
 'check_count':len(checks),'checks':checks,'numerical_errors':errors,'minimum_sampled_Choi_eigenvalue':minchoi,
 'seed':20261118,'versions':{'sympy':S.__version__,'numpy':np.__version__,'scipy':scipy.__version__},
 'sources':[{'path':str(f),'sha256':hashlib.sha256(f.read_bytes()).hexdigest()} for f in files],
 'verification_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'physical_status':{'thermal_benchmark_selected_by_user':True,'source_coupling_is_derived':False,'dynamics_D1_are_declared_toy_assumptions':True,'full_metric_response_closed':False,'induced_FR_coupling_derived':False,'gravity_action_derived_from_Lindblad_dynamics':False,'weak_field_Yukawa_branch_inherited_without_new_derivation':False,'observational_inputs_accessed':False}}
(P/'verification_results.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'check_count':len(checks),'all_pass':all(checks.values()),'max_errors':errors},indent=2))
