"""T2 reduction identities and counterexamples; synthetic dynamics only."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
import numpy as np
import sympy as S
from scipy.linalg import expm
from scipy.integrate import solve_ivp,quad
P=Path(__file__).parent;checks={};details={}
def symbolic(name,e):
 ok=S.simplify(e)==0;checks[name]=bool(ok)
 if not ok:raise AssertionError(name+': '+str(e))
def condition(name,ok):
 checks[name]=bool(ok)
 if not checks[name]:raise AssertionError(name)
def numerical(name,error,tol):
 err=float(error);details[name]={'max_absolute_error':err,'tolerance':tol};condition(name,np.isfinite(err) and err<=tol)
t=S.symbols('t',real=True);gam,eps,M,r0=S.symbols('gamma epsilon M r0',positive=True);alpha=gam-eps
B=S.exp(-alpha*t)*r0+eps*M/alpha*(1-S.exp(-alpha*t))
symbolic('transverse_bound_solves_comparison_equation',S.diff(B,t)+alpha*B-eps*M)
symbolic('comparison_bound_initial_value',B.subs(t,0)-r0)
symbolic('comparison_bound_asymptote_for_positive_gap',S.limit((S.exp(-S.symbols('a',positive=True)*t)*r0+eps*M/S.symbols('a',positive=True)*(1-S.exp(-S.symbols('a',positive=True)*t))),t,S.oo)-eps*M/S.symbols('a',positive=True))
k,E=S.symbols('k E',real=True);A=S.Matrix([[-k,-E],[E,-k]])
condition('coherence_rotation_has_negative_symmetric_part',S.simplify((A+A.T)/2+k*S.eye(2))==S.zeros(2))
amp=S.symbols('amp',positive=True);periodic=eps*amp*(gam*S.sin(t)-S.cos(t))/(gam**2+1)
symbolic('bounded_periodic_forcing_exact_solution',S.diff(periodic,t)+gam*periodic-eps*amp*S.sin(t))
symbolic('same_current_input_opposite_hidden_state',periodic.subs(t,S.pi)-periodic.subs(t,0)-2*eps*amp/(gam**2+1))
condition('periodic_hidden_response_is_nonzero',float(periodic.subs({t:0,eps:.1,amp:.2,gam:1}))!=0)
# An uncontrolled scalar can leave a local chart and drive an unbounded transverse response.
unbounded=eps*amp*(S.exp(t)-S.exp(-t))/2
symbolic('unbounded_phi_drives_transverse_growth',S.diff(unbounded,t)+unbounded-eps*amp*S.exp(t))
# A disappearing transverse mode can leave an initial slip in the scalar.
slip=amp*(1-S.exp(-t));symbolic('scalar_initial_slip',S.diff(slip,t)-amp*S.exp(-t))
# Benchmark population/coherence asymptotic rates.
G,d=S.symbols('Gamma gamma_d',positive=True);pr,qr=S.Rational(3,4),S.Rational(1,4);scale=S.sqrt(pr*qr);ph=S.symbols('phi',real=True)
q=qr+scale*ph;Ddiag=(1-q)*S.log((1-q)/pr)+q*S.log(q/qr)
symbolic('diagonal_entropy_has_nonzero_cubic',S.diff(Ddiag,ph,3).subs(ph,0)/6+S.sqrt(3)/9)
rinit,pinit=S.symbols('r_initial phi_initial',positive=True)
ratio=rinit**2/pinit**2*S.exp((G-2*d)*t)
symbolic('benchmark_relative_transverse_ratio', (rinit**2*S.exp(-(G+2*d)*t))/(pinit**2*S.exp(-2*G*t))-ratio)
condition('allowed_D1_zero_dephasing_has_growing_relative_error',float(ratio.subs({rinit:.02,pinit:.1,G:1,d:0,t:4}))>float(ratio.subs({rinit:.02,pinit:.1,G:1,d:0,t:0})))
condition('strong_dephasing_gives_relative_suppression',float(ratio.subs({rinit:.02,pinit:.1,G:1,d:1,t:4}))<float(ratio.subs({rinit:.02,pinit:.1,G:1,d:1,t:0})))
# Exact coherent entropy and compact-domain transverse error bound.
x=S.symbols('x',positive=True);f=(1+x)/2*S.log((1+x)/2)+(1-x)/2*S.log((1-x)/2)
# Here 0<x<1, so all logarithm arguments are positive and expansion is valid.
symbolic('coherent_entropy_radial_derivative',S.expand_log(S.diff(f,x)-S.log((1+x)/(1-x))/2,force=True))
def D_exact(qq,c):
 rad=np.sqrt((1-2*qq)**2+4*abs(c)**2);ev=np.array([(1+rad)/2,(1-rad)/2]);return float(np.sum(ev*np.log(ev))-(1-qq)*np.log(.75)-qq*np.log(.25))
ell0=2*np.log(3);rng=np.random.default_rng(202611180451);Rstar=.9;Lstar=2*np.arctanh(Rstar)/Rstar
bound_excess=[]
for _ in range(80):
 qq=float(rng.uniform(.2,.65));c=.08*np.exp(1j*rng.uniform(-np.pi,np.pi));rad=np.sqrt((1-2*qq)**2+4*abs(c)**2)
 if rad>Rstar:continue
 excess=D_exact(qq,c)-D_exact(qq,0)
 bound_excess.append(max(0.,-excess,excess-Lstar*abs(c)**2))
numerical('qubit_exact_entropy_transverse_bound',max(bound_excess),2e-14)
# Exact D1 counterexample: state decays in absolute error while the scalar-only
# quadratic entropy becomes relatively inaccurate without sufficient dephasing.
benchmark=[];phi_initial=.08;c_initial=.01
for tt in [0.,2.,4.,6.,8.]:
 pp=phi_initial*np.exp(-tt);cc=c_initial*np.exp(-tt/2);qq=.25+np.sqrt(3)/4*pp
 full=D_exact(qq,cc);pop=D_exact(qq,0);scalar=pp*pp/2
 benchmark.append({'time':tt,'phi':pp,'coherence_abs':float(cc),'D_exact':full,'D_reduced_exact':pop,'D_quadratic_scalar':scalar,'ratio_full_to_quadratic_scalar':full/scalar})
condition('D1_relative_entropy_counterexample',benchmark[-1]['ratio_full_to_quadratic_scalar']>100)
condition('D1_counterexample_absolute_entropy_still_decays',benchmark[-1]['D_exact']<benchmark[0]['D_exact'])
# Nonlinear perturbation satisfying the norm-smallness assumption.
Gval=1.2;ep=.04;mat=np.array([[-Gval,1.1],[-1.1,-Gval]])
phi_drive=lambda time:.12+.03*np.sin(.6*time)
F=lambda time,xx:mat@xx+ep*(phi_drive(time)+np.linalg.norm(xx))*np.array([1.,0.])
sol=solve_ivp(F,(0,12),[.04,-.02],rtol=2e-11,atol=2e-13,dense_output=True)
times=np.linspace(0,12,181);xx=sol.sol(times);rr=np.linalg.norm(xx,axis=0);aa=Gval-ep
upper=np.exp(-aa*times)*np.hypot(.04,.02)+ep*.15/aa*(1-np.exp(-aa*times))
numerical('sample_nonlinear_transverse_comparison_bound',max(0.,float(np.max(rr-upper))),3e-10)
# Small state amplitude alone does not control derivative stress terms.
sx,seps=S.symbols('x_space epsilon_space',real=True,positive=True)
spatial_mode=seps*S.sin(sx/seps)
symbolic('small_amplitude_does_not_bound_spatial_gradient',S.diff(spatial_mode,sx).subs(sx,0)-1)
# Exact elimination of one stable hidden mode produces memory.
a,b,c,gg,w=S.symbols('a b c gamma omega',real=True)
fullmat=S.Matrix([[a-S.I*w,-b],[-c,gg-S.I*w]])
transfer=fullmat.inv()[0,0];reduced=1/(a-S.I*w-b*c/(gg-S.I*w))
symbolic('exact_eliminated_frequency_kernel',transfer-reduced)
u=S.symbols('u',positive=True);gpositive=S.symbols('gpositive',positive=True);delta=S.symbols('delta',nonnegative=True);noise,bnoise=S.symbols('noise_strength bnoise',positive=True)
symbolic('stationary_colored_noise_covariance',S.integrate(2*noise*bnoise**2*S.exp(-gpositive*u)*S.exp(-gpositive*(u+delta)),(u,0,S.oo))-bnoise**2*noise/gpositive*S.exp(-gpositive*delta))
# Independently integrate the memory term using the exact full-system trajectory.
av,bv,cv,gv=.4,.3,.2,2.;L=np.array([[-av,bv],[cv,-gv]]);initial=np.array([.08,-.03]);memory_errors=[];initial_slip=[]
condition('memory_example_full_system_stable',bool(np.max(np.real(np.linalg.eigvals(L)))<0))
for time in [.1,.5,1.,2.,4.]:
 trajectory=lambda zz:expm(L*zz)@initial
 yy=float(trajectory(time)[1]);integral=quad(lambda zz:np.exp(-gv*(time-zz))*float(trajectory(zz)[0]),0,time,epsabs=1e-13)[0]
 recon=np.exp(-gv*time)*initial[1]+cv*integral
 memory_errors.append(abs(yy-recon));initial_slip.append(abs(yy-cv*integral))
numerical('stable_hidden_mode_elimination_has_exact_memory',max(memory_errors),2e-13)
condition('discarding_hidden_initial_condition_changes_response',max(initial_slip)>1e-4)
# Low-frequency expansion is controlled by frequency/gamma, not stability alone.
exact_kernel=lambda om:bv*cv/(gv-1j*om)
first_kernel=lambda om:bv*cv/gv*(1+1j*om/gv)
relerr=lambda om:abs(first_kernel(om)-exact_kernel(om))/abs(exact_kernel(om))
condition('derivative_expansion_error_is_small_only_at_low_frequency',relerr(.02)<2e-4 and relerr(2.)>.9)
# Canonical time-independent scalar action does not generate linear friction.
phi_t=S.Function('phi')(t);Z,mass=S.symbols('Z mass',positive=True)
Lag=Z*S.diff(phi_t,t)**2/2-mass**2*phi_t**2/2
EL=S.diff(S.diff(Lag,S.diff(phi_t,t)),t)-S.diff(Lag,phi_t)
symbolic('canonical_scalar_Euler_equation',EL-Z*S.diff(phi_t,t,2)-mass**2*phi_t)
symbolic('canonical_scalar_has_no_linear_damping_term',S.diff(EL,S.diff(phi_t,t)))
# Positivity of a quadratic metric at a point does not erase cubic entropy terms.
xx,eps2,coeff=S.symbols('xi eps2 coeff',real=True)
Dcross=ph**2/2+(xx+coeff*ph**2)**2/2
symbolic('generic_transverse_entropy_error_can_be_first_order_in_coupling',S.diff((Dcross-Dcross.subs(xx,0)).subs(xx,eps2*ph),eps2).subs(eps2,0)-coeff*ph**3)
paths=[Path('co-scientist-outputs/thermal-closure-c1-v1/benchmark_spec.json'),Path('co-scientist-outputs/thermal-closure-c1-v1/thermal_closure.md')]
if (P/'reduction_theorem.md').exists():paths.append(P/'reduction_theorem.md')
record={'created_at':datetime.now(timezone.utc).isoformat(),'scope':'Conditional deterministic reduction bounds, exact benchmark specialization and counterexamples; no universal physical reduction or action derivation',
 'check_count':len(checks),'checks':checks,'numerical_details':details,'benchmark_relative_error_counterexample':benchmark,
 'memory_model':{'a':av,'b':bv,'c':cv,'gamma':gv,'full_eigenvalues':[{'real':float(ev.real),'imag':float(ev.imag)} for ev in np.linalg.eigvals(L)],'low_frequency_relative_error':relerr(.02),'order_one_frequency_relative_error':relerr(2.)},
 'sources':[{'path':str(pp),'sha256':hashlib.sha256(pp.read_bytes()).hexdigest()} for pp in paths],
 'verification_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'limits':['Proof requires uniform dissipativity, a norm-small residual and trajectory confinement for the time interval considered.',
 'The generic cubic-cross-term example illustrates entropy Taylor assumptions, not the stronger metric-normal-coordinate condition.',
 'No invariant manifold follows from a tube estimate alone; no state/matter/bath action or curvature coupling is derived.',
 'Synthetic numerical checks illustrate the analytic bounds, not proof of the assumptions for a physical system.'],
 'status':{'T2a_absolute_bound_proved_conditionally':True,'benchmark_exact_invariant_population_plane':True,'benchmark_scalar_relative_dominance_unconditional':False,'general_invariant_manifold_proved':False,'T3_unique_local_action_proved':False,'induced_FR_coupling_derived':False,'observational_data_accessed':False}}
(P/'verification_results.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':all(checks.values()),'D1_final_relative_entropy_ratio':benchmark[-1]['ratio_full_to_quadratic_scalar'],'numerical_details':details},indent=2))
