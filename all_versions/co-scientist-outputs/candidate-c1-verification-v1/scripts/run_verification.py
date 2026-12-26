"""Deterministic verification of supplied Candidate C-1 specifications.
Freezes computational inputs with a UTC timestamp before score evaluation.
Does not freeze a scientific/empirical protocol or modify the monograph.
"""
from pathlib import Path
import json,hashlib,csv,sys,platform
from datetime import datetime,timezone
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
P=Path(__file__).resolve().parent.parent;P.mkdir(parents=True,exist_ok=True)
settings={
 'candidate':'C-1 (Map D + T4F-L1)',
 'status':'computational inputs fixed; corrected scientific specification pending author approval',
 'time_convention':'UTC',
 'based_on_manuscript':'v4.8.1',
 'cohort_access':False,'empirical_registration':False,'physical_thresholds_selected':False,
 'numeric_policy':{'gram_relative_cutoff':1e-12,'variance_absolute_zero_cutoff':1e-14,'identity_check_tolerance':2e-11,'quoted_static_table_comparison_tolerance':5e-9,'root_bracket_grid':20001,'ode_validation_grid':10001,'rtol':2e-12,'atol':2e-14},
 'homogeneous_3L':{'basis':[0,1,2],'field_mass':1.0,'frequency':1.0,'volume':1.0,'beta':1.0,'K_diagonal':[.5,1.5,2.5],'uncompressed_number_space_dimensions':[6,9],
 'cases':{'energy':[1,0,0],'trace':[0,1,0],'mixed':[1,.25,.5],'zero_cancellation_corrected':[1,1,-3],'transverse_control':[1,1,0],'as_written_positive_three_control':[1,1,3]}},
 'synthetic_3x3':{'status':'prescribed Hermitian channels only; not a derived two-mode scalar-field compression','K_diagonal':[1,2,3],'beta':1.0,
 'profiles':{'uniform':[1,1,1],'mode_1_weighted':[.6,1.6,.8],'sector_2_weighted':[.7,.7,1.6]},
 'profile_normalization':'supplied amplitudes sum to 3; normalized cell probabilities are amplitude/3; matrix definitions use supplied amplitudes unchanged',
 'ME_terms':{'diagonal':[.5,1.5,2.5],'offdiagonal_01':.1,'offdiagonal_12':.15},
 'MT_terms':{'diagonal':[-.5,-1.5,-2.5],'offdiagonal_02':.8,'offdiagonal_12':-.2},
 'MS_terms':{'diagonal_00':.2,'diagonal_11':-.6,'diagonal_22':.4,'offdiagonal_02':-.3,'offdiagonal_12':.7},
 'cases':{'energy':[1,0,0],'trace':[0,1,0],'shear_named_synthetic':[0,0,1],'mixed':[1,.25,.5]}},
 'projection':{'basis':'centered K, centered K^2','covariance':'real symmetrized','rank_rule':'eigenvalues > max_eigenvalue * relative_cutoff','basis_fixed_without_alignment_optimization':True},
 'ode':{'scope':'separate supplied scalar ODE, not derived from channel matrices','effective_mass':.05,'gamma':1.,'k':.5,'drive_amplitude':.2,'drive_frequency':.7,'time_interval':[0.,10.],'initial_positions':0.,'velocity_offsets':[0.,.5]},
 'retention_threshold':None,'smearing_tolerance':None,
 'numerical_table_values_used_to_fit_any_input':False,
 'unresolved_citations':['[cite: 550]','[cite: 552]','[cite: 554]','[cite: 558]','[cite: 592]']}
config_bytes=(json.dumps(settings,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
config_file=P/'frozen_computational_inputs.json';lock_file=P/'computational_lock.json'
if config_file.exists():
 assert config_file.read_bytes()==config_bytes,'Changing fixed inputs requires a new version/directory.'
 lock=json.loads(lock_file.read_text());assert lock['inputs_sha256']==hashlib.sha256(config_bytes).hexdigest()
else:
 config_file.write_bytes(config_bytes)
 lock={'inputs_sha256':hashlib.sha256(config_bytes).hexdigest(),'timestamp_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),'purpose':'Fix deterministic computational settings before evaluation; not investigator sign-off, scientific registration or author approval of corrections.'}
 lock_file.write_text(json.dumps(lock,indent=2)+'\n')
checks=[]
def check(name,condition,**extra):
 checks.append(dict(name=name,passed=bool(condition),**extra))
 if not condition:raise AssertionError(name)
def close(a,b,atol=2e-11):return np.allclose(a,b,rtol=atol,atol=atol)
def ref(K):
 ev,U=np.linalg.eigh(K);p=np.exp(-(ev-ev.min()));p/=p.sum();return (U*p)@U.conj().T
I=np.eye(3);EPS=1e-14
def mean(s,X):return float(np.trace(s@X).real)
def cent(s,X):return X-mean(s,X)*np.eye(len(X))
def cov(s,X,Y):
 x=cent(s,X);y=cent(s,Y);return float(np.trace(s@(x@y+y@x)).real/2)
def gram(s,ops):return np.array([[cov(s,x,y) for y in ops] for x in ops])
def rank(G):
 e=np.linalg.eigvalsh(G);return int(np.sum(e>(max(e[-1],0)*1e-12))) if e[-1]>EPS else 0

def projection(K,s,X):
 basis=[cent(s,K),cent(s,K@K)];G=gram(s,basis);vals,U=np.linalg.eigh(G);keep=vals>vals.max()*1e-12
 inverse=(U[:,keep]/vals[keep])@U[:,keep].T
 beta=inverse@np.array([cov(s,x,X) for x in basis]);return sum(b*x for b,x in zip(beta,basis)),G

def diagnostic(K,s,M):
 VK=cov(s,K,K);VM=cov(s,M,M);PM,G=projection(K,s,M);VP=cov(s,PM,PM);C=cov(s,K,M)
 a=C/VK;perp=cent(s,M)-a*cent(s,K);orth=cov(s,perp,perp)
 raw=C*C/(VK*VM) if VM>EPS else None
 projected=cov(s,K,PM)**2/(VK*VP) if VP>EPS else None
 retained=VP/VM if VM>EPS else None
 eta=orth/(a*a*VK) if VM>EPS and a*a*VK>EPS else None
 check('projection residual orthogonal to both fixed basis vectors',all(abs(cov(s,M-PM,x))<2e-11 for x in [K,K@K]))
 check('covariance variance split',close(VM,VP+cov(s,M-PM,M-PM)))
 check('alignment split',close(VM,a*a*VK+orth))
 if raw is not None:check('raw score in [0,1]',-1e-12<=raw<=1+1e-12)
 if projected is not None:check('projection identity raw=retention*projected',close(raw,retained*projected))
 if eta is not None:check('geometric eta identity',close(raw,1/(1+eta)))
 return dict(raw_r2=raw,projected_r2=projected,retained_fraction=retained,discarded_fraction=(1-retained if retained is not None else None),a=a,raw_variance=VM,projected_variance=VP,orthogonal_variance=orth,eta_geometry=eta,projection_gram_rank=rank(G),commutator_frobenius=float(np.linalg.norm(K@M-M@K)),degeneracy=('raw_zero_variance' if VM<=EPS else 'projected_zero_variance' if VP<=EPS else 'none'))

# Exact quadratic compression from two larger oscillator spaces.
compressed=[]
for N in settings['homogeneous_3L']['uncompressed_number_space_dimensions']:
 annihilation=np.diag(np.sqrt(np.arange(1,N)),1);q=(annihilation+annihilation.T)/np.sqrt(2);p=(annihilation-annihilation.T)/(1j*np.sqrt(2));q2=(q@q)[:3,:3];p2=(p@p)[:3,:3]
 H=(p2+q2)/2;pressure=(p2-q2)/2;trace=p2-2*q2;compressed.append((H,pressure,trace))
 check('exact oscillator energy compression',close(H,np.diag([.5,1.5,2.5])))
 check('canonical trace identity -H+3P',close(trace,-H+3*pressure))
 truncated_wrong=(p[:3,:3]@p[:3,:3]+q[:3,:3]@q[:3,:3])/2
 check('squaring truncated fields is not exact compression',not close(truncated_wrong,H))
check('quadratic compression independent of larger auxiliary cutoff',all(close(x,y) for x,y in zip(*compressed)))
H,pressure,trace=compressed[0];K=H.real;s=ref(K);ops=[H,trace,pressure];G3=gram(s,ops)
check('homogeneous channel Gram rank exactly 2',rank(G3)==2)
check('reference positive normalized',np.linalg.eigvalsh(s).min()>0 and close(np.trace(s),1))
three=[]
for name,c in settings['homogeneous_3L']['cases'].items():
 M=sum(x*y for x,y in zip(c,ops));three.append(dict(fixture='FIXTURE-C1-3L',case=name,coefficients=json.dumps(c),**diagnostic(K,s,M)))
check('zero cancellation corrected coefficients produce zero',close(H+trace-3*pressure,np.zeros((3,3))))
check('written positive-three coefficients produce 6P not zero',close(H+trace+3*pressure,6*pressure))
check('off-diagonal raw-zero alignment is not zero variance',three[4]['raw_r2']==0 and three[4]['raw_variance']>0 and three[4]['projected_r2'] is None)
# Convex maximum-entropy stationarity verification (no physical selection claim).
mu3=mean(s,H)
log_sigma=np.diag(np.log(np.diag(s)));logZ=np.log(np.exp(-np.diag(K)).sum())
check('Gibbs log identity',close(log_sigma,-K-logZ*np.eye(3)))

# Supplied 3x3 matrices: evaluated unchanged, not called a physical two-mode derivation.
def synthetic(u):
 x,y,z=u
 return [np.array([[.5*x,.1*y,0],[.1*y,1.5*y,.15*z],[0,.15*z,2.5*z]]),np.array([[-.5*x,0,.8*z],[0,-1.5*y,-.2*y],[.8*z,-.2*y,-2.5*z]]),np.array([[.2*x,0,-.3*y],[0,-.6*z,.7*z],[-.3*y,.7*z,.4*x]])]
K=np.diag([1.,2.,3.]);s=ref(K);synthetic_rows=[];grams=[]
for profile,u in settings['synthetic_3x3']['profiles'].items():
 channels=synthetic(u);G=gram(s,channels);e=np.linalg.eigvalsh(G);grams.append(dict(profile=profile,profile_amplitudes=u,normalized_cell_probabilities=(np.array(u)/3).tolist(),Gram=G.tolist(),eigenvalues=e.tolist(),determinant=float(np.linalg.det(G)),rank=rank(G)))
 check('all supplied profiles have amplitude sum 3',close(sum(u),3))
 check('synthetic channels Hermitian',all(close(M,M.T.conj()) for M in channels))
 check('synthetic channel Gram rank 3',rank(G)==3)
 check('centered diagonal projection Gram rank 2',rank(projection(K,s,channels[0])[1])==2)
 for name,c in settings['synthetic_3x3']['cases'].items():
  M=sum(x*y for x,y in zip(c,channels));synthetic_rows.append(dict(fixture='supplied_3x3_synthetic',profile=profile,case=name,coefficients=json.dumps(c),**diagnostic(K,s,M)))
 check('normalized-amplitude channel rescaling leaves r2 unchanged',close(diagnostic(K,s,synthetic(np.array(u)/3)[0])['raw_r2'],diagnostic(K,s,channels[0])['raw_r2']))
 # Independence of projected diagonal source directions need not have rank 3.
 projected_channels=[projection(K,s,M)[0] for M in channels]
 check('projected three-channel Gram rank at most 2',rank(gram(s,projected_channels))<=2)
ranges=[]
for name in settings['synthetic_3x3']['cases']:
 part=[x for x in synthetic_rows if x['case']==name];ranges.append(dict(case=name,raw_Rw=max(x['raw_r2'] for x in part)-min(x['raw_r2'] for x in part),projected_Rw=max(x['projected_r2'] for x in part)-min(x['projected_r2'] for x in part),class_size=3,scope='exact maximum over the declared finite profile set, up to floating-point evaluation'))

# Audit supplied numerical claims separately from positive verification checks.
quoted_static={
 'energy':[[.96228934,1.,.96228934],[.73559274,.75871178,.96952857],[.81834456,.83651156,.97828243]],
 'trace':[[.46072403,1.,.46072403],[.54814846,.75871178,.72247259],[.38669432,.83651156,.46227015]],
 'shear_named_synthetic':[[.04637975,.13003823,.35666240],[.03063225,.15118256,.20261764],[.06265831,.18504277,.33861531]],
 'mixed':[[.62735800,.86531002,.72500952],[.73866091,.86275602,.85616432],[.41499349,.56545265,.73391378]]}
claims=[]
for name,sets in quoted_static.items():
 for profile,quotes in zip(settings['synthetic_3x3']['profiles'],sets):
  row=next(x for x in synthetic_rows if x['case']==name and x['profile']==profile)
  for metric,quoted in zip(['raw_r2','projected_r2','retained_fraction'],quotes):
   computed=row[metric];claims.append(dict(scope='synthetic_static',case=name,profile=profile,metric=metric,supplied=quoted,computed=computed,absolute_difference=abs(quoted-computed),matches_quoted_precision=abs(quoted-computed)<=5e-9))
for name,quoted in [('energy',1.),('trace',.111009812),('mixed',.288045761)]:
 row=next(x for x in three if x['case']==name);claims.append(dict(scope='homogeneous_3L',case=name,profile='homogeneous',metric='raw_r2',supplied=quoted,computed=row['raw_r2'],absolute_difference=abs(quoted-row['raw_r2']),matches_quoted_precision=abs(quoted-row['raw_r2'])<=5e-9))
for i,quoted in enumerate([.12571229,.40764628,1.18947570]):
 computed=grams[0]['eigenvalues'][i];claims.append(dict(scope='synthetic_Gram',case='uniform',profile='uniform',metric='eigenvalue_'+str(i),supplied=quoted,computed=computed,absolute_difference=abs(quoted-computed),matches_quoted_precision=abs(quoted-computed)<=5e-9))

quoted_ranges={'energy':[.22669659,.24128822],'trace':[.16145414,.24128822],'shear_named_synthetic':[.03202606,.05500454],'mixed':[.32366743,.29985737]}
for row in ranges:
 for metric,quoted in zip(['raw_Rw','projected_Rw'],quoted_ranges[row['case']]):
  computed=row[metric];claims.append(dict(scope='synthetic_Rw',case=row['case'],profile='finite_profile_class',metric=metric,supplied=quoted,computed=computed,absolute_difference=abs(quoted-computed),matches_quoted_precision=abs(quoted-computed)<=5e-9))
quoted=.06095605;computed=grams[0]['determinant'];claims.append(dict(scope='synthetic_Gram',case='uniform',profile='uniform',metric='determinant',supplied=quoted,computed=computed,absolute_difference=abs(quoted-computed),matches_quoted_precision=abs(quoted-computed)<=5e-9))

# Analytic sinusoid plus homogeneous transients; separate model from static operators.
o=settings['ode'];tau=o['effective_mass']/o['gamma'];a=o['k']/o['gamma'];B=o['drive_amplitude']/o['gamma'];omega=o['drive_frequency'];T=o['time_interval'][1];d=np.sqrt(1-4*a*tau);ls=-2*a/(1+d);lf=-(1+d)/(2*tau);C0=B/(a+1j*omega);A0=-C0.imag

def reduced(t,n=0):
 t=np.asarray(t);return np.imag((1j*omega)**n*C0*np.exp(1j*omega*t))+A0*(-a)**n*np.exp(-a*t)
def full(t,velocity,n=0):
 t=np.asarray(t);C=B/(a-tau*omega**2+1j*omega);As,Af=np.linalg.solve([[1,1],[ls,lf]],[-C.imag,velocity-omega*C.real]);return np.imag((1j*omega)**n*C*np.exp(1j*omega*t))+As*ls**n*np.exp(ls*t)+Af*lf**n*np.exp(lf*t)
def maximum_abs(f,derivative,n_grid=20001):
 ts=np.linspace(0,T,n_grid);ds=np.asarray(derivative(ts));roots=[0.,T]
 for i in range(len(ts)-1):
  if ds[i]==0:roots.append(float(ts[i]))
  elif ds[i]*ds[i+1]<0:roots.append(float(brentq(derivative,ts[i],ts[i+1],xtol=1e-14)))
 vals=np.abs(f(np.array(roots)));index=int(np.argmax(vals));return float(vals[index]),roots[index]
M1,tM1=maximum_abs(lambda t:reduced(t,1),lambda t:reduced(t,2));M2,tM2=maximum_abs(lambda t:reduced(t,2),lambda t:reduced(t,3))
# A model-specific analytic envelope proof gives the exact acceleration supremum B*omega.
D=a*a+omega*omega;cut=np.log(1+omega/np.sqrt(D))/a
check('acceleration supremum envelope monotonic first interval',0<cut<np.pi/(2*omega) and a*omega<D)
# On [0,cut], f=omega^2 cos-a omega sin+a^2 exp(-at) decreases from D and f>=-a omega>-D.
# For t>=cut, |f| <= omega sqrt(D)+a^2 exp(-at)<=D.
M2_certified=B*omega
check('numerical acceleration max agrees with analytic envelope bound',close(M2,M2_certified))
check('derivative norm is not acceleration norm',not close(M1,M2))
grid=np.linspace(0,T,10001);ode_rows=[];series=[]
for offset in o['velocity_offsets']:
 vin=float(reduced(0,1))+offset
 error=lambda t:full(t,vin)-reduced(t)
 error1=lambda t:full(t,vin,1)-reduced(t,1)
 error2=lambda t:full(t,vin,2)-reduced(t,2)
 emax,te=maximum_abs(error,error1);vmax,tv=maximum_abs(error1,error2)
 emax2,_=maximum_abs(error,error1,40001);vmax2,_=maximum_abs(error1,error2,40001)
 check('numerical extremum root bracket refinement stable',close(emax,emax2) and close(vmax,vmax2))
 position=tau*(abs(offset)/d+M2_certified/a);floor=2*tau/d*(a*abs(offset)+M2_certified)
 bound=lambda t:abs(offset)/d*np.exp(-np.asarray(t)/(2*tau))+floor
 check('exact initial position',close(full(0,vin),0) and close(reduced(0),0))
 check('exact derivative mismatch at t=0',close(error1(0),offset))
 check('analytic trajectories satisfy their supplied differential equations',np.max(abs(tau*full(grid,vin,2)+full(grid,vin,1)+a*full(grid,vin)-B*np.sin(omega*grid)))<1e-11 and np.max(abs(reduced(grid,1)+a*reduced(grid)-B*np.sin(omega*grid)))<1e-11)
 check('position maximum obeys theorem with acceleration norm',emax<=position+1e-12)
 check('pointwise derivative bound on check grid',np.max(abs(error1(grid))-bound(grid))<1e-11)
 sol=solve_ivp(lambda t,y:[y[1],(B*np.sin(omega*t)-y[1]-a*y[0])/tau,B*np.sin(omega*t)-a*y[2]],[0,T],[0,vin,0],method='DOP853',t_eval=grid,rtol=2e-12,atol=2e-14)
 check('independent DOP853 integration agrees with exact solutions',np.max(abs(sol.y[0]-full(grid,vin)))<5e-10 and np.max(abs(sol.y[1]-full(grid,vin,1)))<5e-10 and np.max(abs(sol.y[2]-reduced(grid)))<5e-10)
 ode_rows.append(dict(case='A_matched' if offset==0 else 'B_mismatched',velocity_offset=offset,M1_sup_first_derivative=M1,M2_sup_second_derivative=M2_certified,position_bound=position,maximum_position_error=emax,time_of_maximum_position_error=te,derivative_bound_at_zero=float(bound(0)),derivative_bound_at_T=float(bound(T)),nondecaying_bound_term=floor,maximum_derivative_error=vmax,time_of_maximum_derivative_error=tv,exact_derivative_error_at_zero=float(error1(0))))
 for t in grid:series.append(dict(t=float(t),velocity_offset=offset,position_error=float(error(t)),position_bound=position,derivative_error=float(error1(t)),derivative_bound=float(bound(t))))
# Quoted maxima need not agree; never tune the inputs to recover them.
for row,quotes in zip(ode_rows,[[.016787,.010466,.017696,.006874],[.043140,.023181,.571094,.475793]]):
 for metric,quoted in zip(['position_bound','maximum_position_error','derivative_bound_at_zero','maximum_derivative_error'],quotes):
  computed=row[metric];claims.append(dict(scope='overdamped_ODE',case=row['case'],profile='not_applicable',metric=metric,supplied=quoted,computed=computed,absolute_difference=abs(quoted-computed),matches_quoted_precision=abs(quoted-computed)<=5e-7))

for row,quoted in zip(ode_rows,[.017696,.044048]):
 computed=row['nondecaying_bound_term'];claims.append(dict(scope='overdamped_ODE',case=row['case'],profile='not_applicable',metric='nondecaying_bound_term',supplied=quoted,computed=computed,absolute_difference=abs(quoted-computed),matches_quoted_precision=abs(quoted-computed)<=5e-7))

# Post-processing only after fixed inputs and all calculations have been recorded.
def output_csv(name,rows):
 with (P/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
for name,rows in [('homogeneous_3L_results.csv',three),('synthetic_3x3_results.csv',synthetic_rows),('smearing_ranges.csv',ranges),('supplied_claims_comparison.csv',claims),('overdamped_results.csv',ode_rows),('overdamped_timeseries.csv',series)]:output_csv(name,rows)
results={'computational_lock':lock,'reference_probabilities':np.diag(s).tolist(),'homogeneous_energy_mean':mu3,'synthetic_energy_mean':mean(s,K),'homogeneous_channel_Gram':G3.tolist(),'homogeneous_Gram_rank':rank(G3),'homogeneous_results':three,'synthetic_channel_Grams':grams,'synthetic_results':synthetic_rows,'smearing_ranges':ranges,'overdamped_parameters':dict(tau=tau,a=a,d=d,M1=M1,M2_numerical=M2,M2_analytic_bound=M2_certified,acceleration_envelope_cut=cut),'overdamped_results':ode_rows,'supplied_claims_compared':len(claims),'supplied_claims_disagree_at_quoted_precision':sum(not x['matches_quoted_precision'] for x in claims),'physical_source_selection_derived':False,'true_two_mode_embedding_derived':False,'noncommuting_entropy_ratio_derived':False,'all_history_quantum_state_reconstruction_proved':False,'empirical_test_or_registration_performed':False}
(P/'results.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')
(P/'verification_checks.json').write_text(json.dumps(dict(check_count=len(checks),all_passed=all(x['passed'] for x in checks),checks=checks,scope='Finite deterministic checks plus specified analytic arguments; not global formal certification.',environment=dict(python=sys.version,numpy=np.__version__,scipy=__import__('scipy').__version__,platform=platform.platform()),recorded_at_utc=datetime.now(timezone.utc).isoformat(timespec='seconds')),indent=2)+'\n')
print(json.dumps({'lock':lock,'3L':three,'synthetic_uniform_Gram':grams[0],'ranges':ranges,'ODE_parameters':results['overdamped_parameters'],'ODE':ode_rows,'checks':len(checks),'quoted_claim_disagreements':results['supplied_claims_disagree_at_quoted_precision']},indent=2))
