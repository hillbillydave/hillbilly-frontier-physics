"""Source-dependent GKSL reset: exact observable closure and state-error regimes."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import logsumexp
import sympy as S
P=Path(__file__).parent;spec=json.loads((P/'benchmark_spec.json').read_text());checks={};details={}
def check(name,ok):
 checks[name]=bool(ok)
 if not checks[name]:raise AssertionError(name)
def num(name,error,tol):
 error=float(error);details[name]={'max_absolute_error':error,'tolerance':tol};check(name,np.isfinite(error) and error<=tol)
def sym(name,expr):check(name,S.simplify(expr)==0)
k=np.array(spec['energies']);N=len(k);pi=np.exp(-k-logsumexp(-k));K=np.diag(k);mu=float(pi@k);A=k-mu;v=float(pi@(A*A));s=np.sqrt(v);gamma=1.
Ms={key:np.array(value) for key,value in spec['couplings'].items()}
def target(J,m):
 energies=k+J*m
 return np.exp(-energies-logsumexp(-energies))
def star(lam):return np.exp(-(1-lam)*k-logsumexp(-(1-lam)*k))
def project(p):
 mean=float(p@k);lam=brentq(lambda ll:float(star(ll)@k)-mean,-30,30,xtol=1e-15,rtol=1e-14)
 return star(lam)
def dkl(p,q):
 p=np.real(p);q=np.real(q);p=p/p.sum();q=q/q.sum();u=(p-q)/q;h=np.empty_like(u);small=np.abs(u)<1e-3
 h[small]=sum((-1.)**j*u[small]**j/(j*(j-1)) for j in range(2,11))
 h[~small]=(1+u[~small])*np.log1p(u[~small])-u[~small]
 return float(q@h)
def entropy_stats(p):
 ps=project(p);phi=float((p-pi)@k/s);red=dkl(ps,pi);Delta=dkl(p,ps)
 return {'phi':phi,'D_reduced':red,'Delta':Delta,'ratio':Delta/red if abs(phi)>1e-10 and red>0 else None,'projection':ps}
def superop(H,pt):
 eye=np.eye(N);G=-1j*(np.kron(eye,H)-np.kron(H.T,eye));Bobs=1j*(H@K-K@H)
 for i in range(N):
  for j in range(N):
   L=np.zeros((N,N),complex);L[i,j]=np.sqrt(gamma*pt[i]);D=L.conj().T@L
   G+=np.kron(L.conj(),L)-.5*np.kron(eye,D)-.5*np.kron(D.T,eye)
   Bobs+=L.conj().T@K@L-.5*(D@K+K@D)
 return G,Bobs
rng=np.random.default_rng(spec['seed']);states=[]
for _ in range(12):
 X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));rho=X@X.conj().T+.2*np.eye(N);states.append(rho/np.trace(rho))
affine_errors=[];full_errors=[];scalar_errors=[];db_errors=[];positive=[];diagonal_jump_errors=[]
for m in Ms.values():
 for J in [-.2,0,.2]:
  pt=target(J,m);H=np.diag(k+J*m);G,Bobs=superop(H,pt);exactB=gamma*(float(pt@k)*np.eye(N)-K)
  affine_errors.append(float(np.max(np.abs(Bobs-exactB))));rates=np.tile(pt[:,None],(1,N));flows=rates*pt[None,:];db_errors.append(float(np.max(np.abs(flows-flows.T))))
  for n in range(N):
   L=np.zeros((N,N));L[n,n]=np.sqrt(pt[n]);D=L.T@L
   diagonal_jump_errors.append(float(np.max(np.abs(L.T@K@L-.5*(D@K+K@D)))))
  for rho in states:
   dr=(G@rho.reshape(-1,order='F')).reshape((N,N),order='F');closed=-1j*(H@rho-rho@H)+gamma*(np.diag(pt)*np.trace(rho)-rho)
   full_errors.append(float(np.max(np.abs(dr-closed))));phi=float((np.real(np.diag(rho))-pi)@k/s);f=gamma*((float(pt@k)-mu)/s-phi)
   scalar_errors.append(abs(float(np.real(np.trace(K@dr)))/s-f))
   direct=(expm(G*.7)@rho.reshape(-1,order='F')).reshape((N,N),order='F');U=expm(-1j*H*.7);closedrho=np.diag(pt)+np.exp(-.7)*U@(rho-np.diag(pt))@U.conj().T
   full_errors.append(float(np.max(np.abs(direct-closedrho))));positive.append(float(np.linalg.eigvalsh(closedrho).min()))
num('adjoint_K_is_exactly_affine_for_all_tested_sources',max(affine_errors),2e-14)
num('full_jump_GKSL_equals_driven_reset_generator',max(full_errors),3e-14)
num('observable_response_residual_is_zero_for_coherent_states',max(scalar_errors),2e-14)
num('rates_satisfy_instantaneous_thermal_detailed_balance',max(db_errors),1e-14)
num('diagonal_dephasing_jumps_do_not_change_energy_adjoint',max(diagonal_jump_errors),1e-14)
check('all_tested_quantum_states_remain_full_rank',min(positive)>0)
# CP follows analytically from replacement/unitary composition; check one Choi matrix.
pt=target(.2,Ms['inherited_unaligned']);G,_=superop(np.diag(k+.2*Ms['inherited_unaligned']),pt);T=expm(G*.4);choi=np.zeros((N*N,N*N),complex);trerrs=[]
for i in range(N):
 for j in range(N):
  E=np.zeros((N,N),complex);E[i,j]=1;image=(T@E.reshape(-1,order='F')).reshape((N,N),order='F');choi[i*N:(i+1)*N,j*N:(j+1)*N]=image;trerrs.append(abs(np.trace(image)-(i==j)))
num('thermal_reset_channel_is_trace_preserving',max(trerrs),1e-14)
check('thermal_reset_channel_Choi_positive',np.linalg.eigvalsh((choi+choi.conj().T)/2).min()>-1e-13)
# Weak-static geometry: source direction decomposes into energy and transverse parts.
weak={}
for name,m in Ms.items():
 centered=m-float(pi@m);cov=float(pi@(A*centered));varM=float(pi@(centered*centered));ratio=v*varM/cov**2-1
 weak[name]={'Cov_K_M':cov,'Var_M':varM,'correlation_squared':cov*cov/(v*varM),'weak_static_entropy_ratio_limit':max(0.,ratio),'static_phi_derivative':-cov/s}
 h=1e-5;fd=(float(target(h,m)@k)-float(target(-h,m)@k))/(2*h*s)
 num(name+'_static_source_derivative',abs(fd+cov/s),3e-10)
 check(name+'_has_nonzero_source_susceptibility',abs(cov)>1e-5)
static=[]
for J in spec['unaligned_static_source_values']:
 pt=target(J,Ms['inherited_unaligned']);st=entropy_stats(pt);static.append({'J':J,**{key:value for key,value in st.items() if key!='projection'}})
check('inherited_coupling_fails_one_percent_state_reduction',min(row['ratio'] for row in static)>1.)
num('weak_static_entropy_limit_matches_small_source',max(abs(row['ratio']-weak['inherited_unaligned']['weak_static_entropy_ratio_limit'])/weak['inherited_unaligned']['weak_static_entropy_ratio_limit'] for row in static if abs(row['J'])==.001),.01)
# Independent source-response measurement by sinusoidal driving and harmonic fit.
probe=spec['linear_susceptibility_probe'];amp=probe['amplitude'];omega=probe['omega'];period=2*np.pi/omega;duration=probe['total_periods']*period;freq_results={}
for name,m in Ms.items():
 sol=solve_ivp(lambda tt,p:target(amp*np.cos(omega*tt),m)-p,(0,duration),pi,rtol=2e-11,atol=2e-13,dense_output=True,max_step=.15)
 ts=np.linspace(duration-probe['fit_periods']*period,duration,1601);pp=sol.sol(ts).T;phis=(pp-pi)@k/s;design=np.column_stack([np.ones_like(ts),np.cos(omega*ts),np.sin(omega*ts)]);coef=np.linalg.lstsq(design,phis,rcond=None)[0];measured=complex(coef[1],coef[2])/amp;theory=-weak[name]['Cov_K_M']/s/(1-1j*omega);err=abs(measured-theory)/abs(theory)
 freq_results[name]={'omega':omega,'amplitude':amp,'theory':{'real':theory.real,'imag':theory.imag},'measured':{'real':measured.real,'imag':measured.imag},'relative_error':float(err),'DC_phi':float(coef[0])}
 num(name+'_dynamic_susceptibility',err,probe['relative_tolerance'])
# New all-history certificate: mixture variance <= a*mean-mean^2 on [0,a].
u,q,aa=S.symbols('u q a',real=True);sym('mixture_variance_interval_bound_identity',(aa*q-q*q)-(aa*q-S.Symbol('second_moment'))-(S.Symbol('second_moment')-q*q))
# Nonnegative a*E[u]-E[u^2] follows pointwise from u(a-u)>=0 on [0,a].
sym('interval_second_moment_pointwise_identity',aa*u-u*u-u*(aa-u))
cert_mu=float(pi.min());B=8/v+1;c=v;phi_max=float((star(.001)-pi)@k/s);certificate=B*B*phi_max*phi_max/(4*cert_mu*c)
check('all_history_analytic_certificate_is_below_one_percent',certificate<.01)
check('alignment_is_exact_for_energy_coupling',weak['energy_aligned']['weak_static_entropy_ratio_limit']<1e-12)
# Simulations illustrate the analytic domain; they are not its proof.
profiles={
 'step':lambda tt:-.001,
 'biased_periodic':lambda tt:-.0005*(1+np.sin(.7*tt)),
 'pulses':lambda tt:-.001 if (0<=tt<2 or 4<=tt<6) else 0.
}
def integrate_profile(source,tf=12.,breaks=None):
 breaks=breaks or [0.,tf];segments=[];y=np.concatenate([pi,[0.]])
 for lo,hi in zip(breaks[:-1],breaks[1:]):
  # For discontinuous pulses a one-sided interior value defines each segment.
  if source is profiles['pulses']:
   fixed=source((lo+hi)/2);getJ=lambda tt,fixed=fixed:fixed
  else:getJ=source
  def rhs(tt,yy):
   pt=target(getJ(tt),Ms['energy_aligned']);return np.concatenate([pt-yy[:N],[(float(pt@k)-mu)/s-yy[-1]]])
  sol=solve_ivp(rhs,(lo,hi),y,rtol=2e-11,atol=2e-13,dense_output=True,max_step=.05);segments.append((lo,hi,sol));y=sol.y[:,-1]
 def evaluate(ts):
  out=[]
  for tt in ts:
   segment=next(seg for seg in segments if seg[0]-1e-12<=tt<=seg[1]+1e-12);out.append(segment[2].sol(tt))
  return np.array(out)
 return evaluate
cert_profiles={};trajectory_errors=[];identity_errors=[];bound_violations=[];range_violations=[]
for name,source in profiles.items():
 evaluate=integrate_profile(source,breaks=[0.,2.,4.,6.,12.] if name=='pulses' else None);ts=np.linspace(0,12,601);ys=evaluate(ts);ratios=[];Deltas=[]
 for tt,yy in zip(ts,ys):
  p=yy[:N];st=entropy_stats(p);trajectory_errors.append(abs(st['phi']-yy[-1]));identity_errors.append(abs(dkl(p,pi)-st['D_reduced']-st['Delta']));Deltas.append(st['Delta'])
  range_violations.append(max(0.,-st['phi'],st['phi']-phi_max))
  if st['ratio'] is not None:ratios.append(st['ratio']);bound_violations.append(max(0.,st['ratio']-certificate))
 cert_profiles[name]={'max_sampled_relative_entropy_error':float(max(ratios)),'max_sampled_Delta':float(max(Deltas)),'final_phi':float(entropy_stats(ys[-1,:N])['phi']),'source_range':[float(min(source(tt) for tt in ts)),float(max(source(tt) for tt in ts))]}
num('independent_reduced_and_population_trajectories_agree',max(trajectory_errors),3e-12)
num('Gibbs_entropy_identity_on_driven_trajectories',max(identity_errors),2e-14)
num('one_sided_drives_obey_analytic_entropy_certificate',max(bound_violations),1e-9)
num('one_sided_drives_stay_in_declared_energy_interval',max(range_violations),3e-13)
# A sign-changing drive is outside the certificate; find a scalar zero with Delta>0.
omega=.7;source=lambda tt:.01*np.cos(omega*tt);tf=8*2*np.pi/omega;evaluate=integrate_profile(source,tf=tf);scan=np.linspace(tf-2*np.pi/omega,tf,301);phi_scan=(evaluate(scan)[:,:N]-pi)@k/s;roots=[]
for left,right,pl,pr in zip(scan[:-1],scan[1:],phi_scan[:-1],phi_scan[1:]):
 if pl*pr<0:roots.append(brentq(lambda tt:float((evaluate([tt])[0,:N]-pi)@k/s),left,right,xtol=1e-12))
check('sign_changing_source_has_scalar_zero',len(roots)>0)
troot=roots[0];proot=evaluate([troot])[0,:N];Delta_root=dkl(proot,pi);phi_root=float((proot-pi)@k/s)
check('scalar_zero_can_retain_positive_transverse_entropy',Delta_root>1e-12)
num('root_has_zero_modular_energy_contrast',abs(phi_root),3e-13)
# Gaussian/linear source-angle error coefficient from relative-entropy expansion.
V,Cm,Vm,g,J=S.symbols('V C Vm g J',positive=True)
red=g*g*Cm*Cm/(2*V)*J*J;trans=g*g*(Vm-Cm*Cm/V)/2*J*J
sym('weak_static_alignment_ratio',trans/red-(V*Vm/Cm**2-1))
# Constant-source Gibbs geometry: the inherited M is non-affine, aligned M is affine.
mat=np.column_stack([np.ones(N),k])
for name,m in Ms.items():
 residue=m-mat@np.linalg.lstsq(mat,m,rcond=None)[0]
 check(name+'_source_alignment_classification',(np.linalg.norm(residue)<1e-12) if name=='energy_aligned' else (np.linalg.norm(residue)>1e-2))
files=[P/'benchmark_spec.json',Path('co-scientist-outputs/many-state-gksl-t3-v1/benchmark_spec.json'),Path('co-scientist-outputs/many-state-gksl-t3-v1/many_state_gksl.md')]
if (P/'source_dependent_t3.md').exists():files.append(P/'source_dependent_t3.md')
record={'created_at':datetime.now(timezone.utc).isoformat(),'check_count':len(checks),'checks':checks,'numerical_checks':details,'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'scipy':scipy.__version__,'sympy':S.__version__},
 'weak_source_geometry':weak,'unaligned_static_cases':static,'dynamic_susceptibility':freq_results,
 'uniform_certificate':{'initial_domain':'Gibbs lambda_i in [0,.001]','source_domain':'arbitrary prescribed measurable J(t) in [-.001,0], M=H','mu':cert_mu,'B':float(B),'c':float(c),'phi_max':phi_max,'relative_entropy_bound':float(certificate),'illustrative_tolerance':.01,'scope':'All times on the declared model/domain; ratio only where Dred>0, inequality Delta<=bound*Dred includes equilibrium'},
 'certified_profile_diagnostics':cert_profiles,'outside_domain_scalar_zero':{'source':'.01*cos(.7*t)','time':float(troot),'phi':phi_root,'Delta':Delta_root,'relative_error':'undefined/infinite at exact scalar zero'},
 'sources':[{'path':str(ff),'sha256':hashlib.sha256(ff.read_bytes()).hexdigest()} for ff in files],'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'limits':['All fixtures are synthetic; the rate/source law is postulated, not microscopically derived.','Small-source susceptibility is a linear-response result, unlike the exact nonlinear mean-energy ODE.','Numerical profile maxima do not certify unsampled histories; the separate convex-mixture bound does.','The all-history certificate assumes energy-aligned diagonal coupling and initial states on the stated Gibbs segment.','Arbitrary initial coherences, large sources and sign-changing source histories are not covered by that certificate.','No action, Zeff, Veff, FR coupling, gravity prediction or observational validation.'],
 'status':{'nonzero_source_susceptibility':True,'adjoint_affine_exact_not_approximate':True,'all_state_observable_closure_exact':True,'inherited_coupling_has_one_percent_state_reduction':False,'aligned_small_one_sided_regime_has_uniform_certificate':True,'arbitrary_source_relative_control':False,'physical_matter_bath_law_derived':False,'universal_information_to_physics_result':False,'observational_data_accessed':False}}
(P/'verification_results.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':all(checks.values()),'weak_source_geometry':weak,'certificate':record['uniform_certificate'],'profile_diagnostics':cert_profiles,'scalar_zero':record['outside_domain_scalar_zero'],'susceptibility_errors':{name:rr['relative_error'] for name,rr in freq_results.items()}},indent=2))
