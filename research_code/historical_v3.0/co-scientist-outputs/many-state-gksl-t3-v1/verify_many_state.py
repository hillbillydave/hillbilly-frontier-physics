"""Reproduce the first many-state GKSL classification. No observations used."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,sys
import numpy as np
import scipy
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import logsumexp
import sympy as S
P=Path(__file__).parent
spec=json.loads((P/'benchmark_spec.json').read_text());checks={};errors={}
def check(name,truth):
 checks[name]=bool(truth)
 if not checks[name]:raise AssertionError(name)
def num(name,error,tolerance):
 error=float(error);errors[name]={'max_absolute_error':error,'tolerance':tolerance};check(name,np.isfinite(error) and error<=tolerance)
def sym(name,expression):check(name,S.simplify(expression)==0)
N=3;k=np.array(spec['primary_fixture']['energies']);pi=np.exp(-k-logsumexp(-k));mu=pi@k;A=k-mu;v=pi@(A*A);rootv=np.sqrt(v);gamma=1.;sigma=np.diag(pi)
def gibbs(lam):return np.exp(-(1-lam)*k-logsumexp(-(1-lam)*k))
def projection(p):
 mean=float(p@k)
 lam=brentq(lambda ll:float(gibbs(ll)@k)-mean,-30,30,xtol=1e-15,rtol=1e-14)
 return gibbs(lam),lam
# Stable diagonal KL, including small departures from the reference.
def dkl(p,q):
 p=np.asarray(p,dtype=float);q=np.asarray(q,dtype=float);p=p/p.sum();q=q/q.sum();u=(p-q)/q
 h=np.empty_like(u);small=np.abs(u)<1e-3
 h[small]=sum(((-1.)**j)*u[small]**j/(j*(j-1)) for j in range(2,11))
 h[~small]=(1+u[~small])*np.log1p(u[~small])-u[~small]
 return float(q@h)
def dquant(rho,reference_p):
 ev=np.linalg.eigvalsh(rho)
 return float(ev@np.log(ev)-np.real(np.diag(rho))@np.log(reference_p))
def superop(H,rates):
 eye=np.eye(N);gen=-1j*(np.kron(eye,H)-np.kron(H.T,eye))
 for m in range(N):
  for n in range(N):
   L=np.zeros((N,N),complex);L[m,n]=np.sqrt(rates[m,n]);B=L.conj().T@L
   gen+=np.kron(L.conj(),L)-.5*np.kron(eye,B)-.5*np.kron(B.T,eye)
 return gen
rates=gamma*np.tile(pi[:,None],(1,N));Q=gamma*(np.outer(pi,np.ones(N))-np.eye(N))
num('population_generator_conserves_probability',np.max(np.abs(Q.sum(axis=0))),1e-14)
num('bare_thermal_detailed_balance',np.max(np.abs(rates*pi[None,:]-(rates*pi[None,:]).T)),1e-14)
num('reference_is_stationary',np.max(np.abs(Q@pi)),1e-14)
num('energy_is_exact_left_relaxation_mode',np.max(np.abs(Q.T@k+gamma*A)),1e-14)
z,a,b,r,u=S.symbols('z a b r u',real=True)
p0=(1-z)*a+z*b;p1=(1-z)*a*r+z*b*u;p2=(1-z)*a*r*r+z*b*u*u
sym('three_level_Gibbs_mixture_leaves_manifold',p0*p2-p1*p1-z*(1-z)*a*b*(r-u)**2)
x=S.symbols('x',positive=True);varform=(2*S.cosh(x)+4)/(1+2*S.cosh(x))**2
sym('variance_monotonicity_formula',S.diff(varform,x)+(4*S.cosh(x)+14)*S.sinh(x)/(1+2*S.cosh(x))**3)
ll=S.symbols('lambda',real=True);ss=S.symbols('sqrt_v',positive=True);kap=S.symbols('kappa3',real=True)
pf=S.Function('p')(ll);af=S.Function('centered_k')(ll);wf=S.Function('variance')(ll)
second=ss/wf*S.diff(ss*pf*af/wf,ll)
second=second.subs({S.diff(pf,ll):pf*af,S.diff(af,ll):-wf,S.diff(wf,ll):kap})
sym('Gibbs_mean_coordinate_curvature_formula',second-ss**2*pf*(af**2/wf**2-1/wf-af*kap/wf**3))
qtmp=S.symbols('integration_variable',real=True)
sym('Gibbs_chord_second_derivative_kernel_weight',S.integrate((1-z)*qtmp,(qtmp,0,z*a))+S.integrate(z*(a-qtmp),(qtmp,z*a,a))-a*a*z*(1-z)/2)
# Random full-rank states check full GKSL, not just population equations.
rng=np.random.default_rng(202611180551);random_states=[]
for _ in range(20):
 X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));rr=X@X.conj().T+.2*np.eye(N);random_states.append(rr/np.trace(rr))
matter=np.array([0.,.3,-.2]);H1=np.diag(k+.7*matter);H2=np.diag(k-.7*matter);G1=superop(H1,rates);G2=superop(H2,rates)
reset_errors=[];population_errors=[];source_errors=[];response_errors=[];projection_errors=[];min_eigen=1.
for rho in random_states:
 dd=(G1@rho.reshape(-1,order='F')).reshape((N,N),order='F');rr=-1j*(H1@rho-rho@H1)+gamma*(sigma*np.trace(rho)-rho)
 reset_errors.append(float(np.max(np.abs(dd-rr))));p=np.real(np.diag(rho));population_errors.append(float(np.max(np.abs(np.real(np.diag(dd))-Q@p))))
 dd2=(G2@rho.reshape(-1,order='F')).reshape((N,N),order='F');source_errors.append(abs(float(np.real(np.trace(np.diag(A)@(dd-dd2))))/rootv))
 phi=float((p-pi)@k/rootv);response_errors.append(abs(float(np.real(np.trace(np.diag(A)@dd)))/rootv+gamma*phi))
 star,lam=projection(p);projection_errors.append(abs(dquant(rho,pi)-dquant(rho,star)-dkl(star,pi)))
 for time in [.1,.7,2.]:
  direct=(expm(G1*time)@rho.reshape(-1,order='F')).reshape((N,N),order='F');U=expm(-1j*H1*time);closed=sigma+np.exp(-gamma*time)*U@(rho-sigma)@U.conj().T
  reset_errors.append(float(np.max(np.abs(direct-closed))));min_eigen=min(min_eigen,float(np.linalg.eigvalsh(closed).min()))
num('full_GKSL_equals_exact_reset_solution',max(reset_errors),3e-14)
num('populations_follow_classical_Q',max(population_errors),2e-14)
num('diagonal_matter_drive_has_zero_closure_effect',max(source_errors),2e-14)
num('scalar_response_residual_is_identically_zero',max(response_errors),2e-14)
num('coherent_state_Gibbs_projection_identity',max(projection_errors),3e-14)
check('all_tested_reset_states_stay_full_rank',min_eigen>0)
# Explicit complete-positivity and trace checks.
T=expm(G1*.7);choi=np.zeros((N*N,N*N),complex);trace_errors=[]
for i in range(N):
 for j in range(N):
  Eij=np.zeros((N,N),complex);Eij[i,j]=1;image=(T@Eij.reshape(-1,order='F')).reshape((N,N),order='F')
  choi[i*N:(i+1)*N,j*N:(j+1)*N]=image;trace_errors.append(abs(np.trace(image)-(1 if i==j else 0)))
num('reset_channel_preserves_trace',max(trace_errors),1e-14)
check('reset_channel_Choi_positive',np.linalg.eigvalsh((choi+choi.conj().T)/2).min()>-1e-13)
# The primary model is thermal only for the bare reference, not instantaneous H_J.
piJ=np.exp(-np.diag(H1)-logsumexp(-np.diag(H1)))
check('fixed_rates_not_generally_instantaneously_thermal',float(np.max(np.abs(Q@piJ)))>1e-3)
# Tangency residual at one non-equilibrium Gibbs point.
initial=gibbs(.4);mi=initial@k;wi=initial@((k-mi)**2);dstar=rootv*initial*(k-mi)/wi;fi=-gamma*((mi-mu)/rootv);tangent=Q@initial-dstar*fi
check('Gibbs_tangency_fails_in_primary_three_level_fixture',np.linalg.norm(tangent)>1e-5)
# Time series: maximum ratios are sampled, except the separately certified bound.
time_grid=np.linspace(0,8,401);summaries=[];largest_identity_error=0.;chord_violations=[];uniform_violations=[]
# Conservative analytic constants valid for lambda in [0,1].
mu_lower=float(pi.min());B=8/v+1;c_lower=v
for lam_i in [.001,.1,.4,.8]:
 initial=gibbs(lam_i);phi_i=float((initial-pi)@k/rootv);bound=B*B*phi_i*phi_i/(4*mu_lower*c_lower)
 rows=[];trans=[];ratios=[]
 for tt in time_grid:
  zz=np.exp(-tt);p=pi+zz*(initial-pi);star,lam=projection(p);Delta=dkl(p,star);red=dkl(star,pi);total=dkl(p,pi)
  largest_identity_error=max(largest_identity_error,abs(total-red-Delta));trans.append(Delta);ratios.append(Delta/red if red>0 else None)
  # A small numerical slack covers floating-point inversion of the energy map.
  chord_violations.append(max(0.,np.linalg.norm(p-star)-.5*B*phi_i*phi_i*zz*(1-zz)))
  if red>0:uniform_violations.append(max(0.,Delta/red-bound))
  if any(abs(tt-sample)<1e-10 for sample in [0,.25,.5,1,2,4,8]):rows.append({'time':float(tt),'phi':float(phi_i*zz),'lambda_projection':float(lam),'D_total':total,'D_reduced':red,'Delta':Delta,'relative_entropy_error':Delta/red if red>0 else None})
 imax=int(np.argmax(trans));jmax=int(np.argmax(ratios));summaries.append({'lambda_initial':lam_i,'phi_initial':phi_i,'initial_probabilities':initial.tolist(),'peak_sampled_Delta':float(trans[imax]),'peak_Delta_time':float(time_grid[imax]),'max_sampled_relative_error':float(ratios[jmax]),'time_of_max_sampled_relative_error':float(time_grid[jmax]),'analytic_uniform_relative_bound':float(bound),'certified_below_illustrative_tolerance':bool(bound<.01),'snapshots':rows})
num('diagonal_projection_identity_on_reset_trajectories',largest_identity_error,2e-14)
num('analytic_chord_distance_bound_on_sample_grid',max(chord_violations),3e-14)
num('analytic_uniform_relative_bound_on_sample_grid',max(uniform_violations),1e-10)
check('Delta_grows_from_zero_under_CPTP_bare_thermal_generator',summaries[2]['peak_sampled_Delta']>1e-7)
check('small_initial_Gibbs_regime_certified_for_all_finite_times',summaries[0]['certified_below_illustrative_tolerance'])
check('large_initial_Gibbs_case_exceeds_one_percent_on_grid',summaries[-1]['max_sampled_relative_error']>.01)
# Coherence at zero mean contrast forbids all-state relative scalar dominance.
rhoc=sigma.astype(complex);rhoc[0,1]=rhoc[1,0]=.03
check('zero_scalar_coherent_counterexample_is_physical',np.linalg.eigvalsh(rhoc).min()>0)
check('zero_scalar_coherent_state_has_nonzero_transverse_entropy',dquant(rhoc,pi)>1e-4 and abs(np.real(np.diag(rhoc))@k-mu)<1e-14)
# Secondary nearest-neighbor detailed-balance kinetics.
conduct=np.array([[0,.1,0],[.1,0,.03],[0,.03,0]]);rates2=conduct/pi[None,:];Q2=rates2.copy();np.fill_diagonal(Q2,-rates2.sum(axis=0))
num('secondary_fixture_has_detailed_balance',np.max(np.abs(rates2*pi[None,:]-(rates2*pi[None,:]).T)),1e-14)
bvec=Q2.T@k;basis=np.column_stack([np.ones(N),k]);coeff=np.linalg.lstsq(basis,bvec,rcond=None)[0];bperp=bvec-basis@coeff
check('generic_thermal_kinetics_do_not_close_mean_energy',np.linalg.norm(bperp)>1e-3)
sharpC=np.sqrt(2)*np.max(np.abs(bperp))/rootv;viol=[];secondary_res=[];res_identity=[]
for rho in random_states:
 p=np.real(np.diag(rho));star,_=projection(p);Delta=dquant(rho,star);res=float(bvec@(p-star)/rootv);res_identity.append(abs(res-bperp@(p-star)/rootv));secondary_res.append(abs(res));viol.append(max(0.,abs(res)-sharpC*np.sqrt(Delta)))
num('population_residual_annihilates_affine_energy_terms',max(res_identity),2e-14)
num('entropy_controls_generic_population_response_residual',max(viol),2e-14)
check('generic_thermal_fixture_has_nonzero_scalar_residual',max(secondary_res)>1e-3)
# Correction candidate: source-dependent reset rates give a nonzero static source response.
Cov=float(pi@((k-mu)*(matter-pi@matter)));Jstep=1e-5
meanJ=lambda JJ:float(k@np.exp(-(k+JJ*matter)-logsumexp(-(k+JJ*matter))))
num('source_dependent_reset_mean_derivative',abs((meanJ(Jstep)-meanJ(-Jstep))/(2*Jstep)+Cov),2e-10)
check('source_dependent_rate_candidate_can_excite_closure',abs(Cov)>1e-4)
files=[P/'benchmark_spec.json',Path('co-scientist-outputs/thermal-closure-c1-v1/benchmark_spec.json')]
if (P/'many_state_gksl.md').exists():files.append(P/'many_state_gksl.md')
record={'created_at':datetime.now(timezone.utc).isoformat(),'scope':'General GKSL population/source identities and two explicit three-level fixtures, not a universal or physical T3 certification',
 'check_count':len(checks),'checks':checks,'numerical_checks':errors,'versions':{'python':sys.version.split()[0],'numpy':np.__version__,'scipy':scipy.__version__,'sympy':S.__version__},
 'primary_constants':{'pi':pi.tolist(),'mean_K':float(mu),'variance_K':float(v),'tangency_residual_norm_at_lambda_0_4':float(np.linalg.norm(tangent)),'certification_mu':mu_lower,'certification_curvature_B':float(B),'certification_Dred_second_derivative_lower':float(c_lower)},
 'trajectory_summaries':summaries,'secondary_fixture':{'Q':Q2.tolist(),'Q_transpose_K':bvec.tolist(),'affine_energy_coefficients':coeff.tolist(),'energy_orthogonal_remainder':bperp.tolist(),'response_bound_C':float(sharpC),'max_sampled_absolute_response_residual':float(max(secondary_res))},
 'source_correction_candidate':{'status':'Algebraic alternative, not a physically adopted law','covariance_K_m':Cov},
 'provenance':[{'path':str(ff),'sha256':hashlib.sha256(ff.read_bytes()).hexdigest()} for ff in files],
 'verification_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'limits':['One-percent tolerance and fixtures are illustrative, not user-approved physical accuracy.', 'Only the separately derived analytic bound certifies a continuous-time relative-entropy regime; sampled maxima alone do not.', 'The primary model uses diagonal jump operators in addition to population jumps.', 'Fixed rates do not generally represent an equilibrium bath for the driven H_J.', 'Source-dependent rates are a proposed modification, not silently included in the original family.', 'No action, Zeff, Veff, FR, gravitational prediction or observational validation is claimed.'],
 'status':{'proposed_fixed_rate_source_excites_phi':False,'primary_Gibbs_manifold_invariant':False,'primary_Delta_monotone_for_all_states':False,'primary_state_converges_to_sigma':True,'primary_scalar_response_exact':True,'primary_small_initial_Gibbs_regime_uniformly_controlled':True,'all_state_relative_control':False,'universal_T3_proved':False,'physical_matter_bath_law_derived':False,'observational_measurements_accessed':False}}
(P/'verification_results.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':all(checks.values()),'tangency_residual':record['primary_constants']['tangency_residual_norm_at_lambda_0_4'],'cases':[{kk:ss[kk] for kk in ['lambda_initial','peak_sampled_Delta','max_sampled_relative_error','analytic_uniform_relative_bound','certified_below_illustrative_tolerance']} for ss in summaries]},indent=2))
