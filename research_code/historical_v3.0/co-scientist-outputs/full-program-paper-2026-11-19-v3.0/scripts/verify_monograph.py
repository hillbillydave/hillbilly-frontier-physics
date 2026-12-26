"""Synthetic consistency checks, separate from historical physics/software test runs.

These finite fixtures check the monograph's algebra and threshold arithmetic;
they are not general proofs or observations. Only generated matrices are used.
"""
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.special import softmax
import json,hashlib
from datetime import datetime,timezone
P=Path(__file__).resolve().parent.parent
rng=np.random.default_rng(20261119);checks=[]
def check(name,condition,**details):
 if not bool(condition):raise RuntimeError(name+': '+repr(details))
 checks.append({'name':name,'pass':True,**details})
k=np.array([0.,1.,2.]);K=np.diag(k);I=np.eye(3);p=softmax(-k);mu=p@k;v=p@((k-mu)**2)
def projection(mean):
 lam=brentq(lambda x:softmax(-(1-x)*k)@k-mean,-100,100,xtol=1e-13)
 return softmax(-(1-lam)*k)
def entropy(rho,target):
 e=np.linalg.eigvalsh(rho);return float(np.sum(e*np.log(e))-np.real(np.diag(rho))@np.log(target))
def opnorm(A):return float(np.max(np.abs(np.linalg.eigvalsh(A))))
identity_errors=[];bound_ratios=[];closure_errors=[]
m=np.array([0.,.3,-.2]);gamma=1.3;J=.2;pi=softmax(-(k+J*m))
for _ in range(24):
 A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));rho=A@A.conj().T+I;rho/=np.trace(rho)
 mean=np.real(np.trace(rho@K));star=projection(mean);delta=entropy(rho,star)
 identity_errors.append(abs(entropy(rho,p)-entropy(np.diag(star),p)-delta))
 A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));B=(A+A.conj().T)/2
 a0,a1=rng.normal(size=2);Q=B-a0*I-a1*K
 residual=abs(np.trace((rho-np.diag(star))@B))/np.sqrt(v)
 envelope=np.sqrt(2/v)*opnorm(Q)*np.sqrt(max(delta,0))
 bound_ratios.append(float(residual/envelope))
 HJ=np.diag(k+J*m);dr=-1j*(HJ@rho-rho@HJ)+gamma*(np.diag(pi)*np.trace(rho)-rho)
 closure_errors.append(float(abs(np.trace(K@dr)-gamma*(pi@k-mean))))
check('Coherent-state exact projection identity: 24 generated states',max(identity_errors)<2e-13,max_abs_error=max(identity_errors))
check('Response envelope with arbitrary affine candidates: 24 fixtures',max(bound_ratios)<=1+1e-12,max_ratio=max(bound_ratios),note='Checks valid candidate envelopes, not a numerical proof of the infimum.')
check('Reset adjoint closure on 24 coherent states',max(closure_errors)<1e-13,max_abs_error=max(closure_errors))
# A concrete necessity witness outside span{I,K}.
B=np.array([[0.,1.,.2],[1.,0.,.4],[.2,.4,1.]])
span=np.stack([I.reshape(-1),K.reshape(-1)],axis=1);coef=np.linalg.lstsq(span,B.reshape(-1),rcond=None)[0]
X=B-coef[0]*I-coef[1]*K;eps=.1*p.min()/opnorm(X);rho=np.diag(p)+eps*X
check('Nonaffine witness is a positive normalized state',np.linalg.eigvalsh(rho).min()>0 and abs(np.trace(rho)-1)<1e-13)
check('Nonaffine witness has matched modular expectation',abs(np.trace(K@(rho-np.diag(p))))<1e-13)
witness=float(np.trace((rho-np.diag(p))@B)/np.sqrt(v))
check('Nonaffine observable has a nonzero residual witness',abs(witness)>1e-6,residual=witness)
# Test signed covariance maximization against randomly generated Hermitian competitors.
Xopt=(K-mu*I)/np.sqrt(v)
def moments(M):
 avg=np.trace(np.diag(p)@M).real;Y=M-avg*I
 return float(np.trace(np.diag(p)@Y@Y).real),float(np.trace(np.diag(p)@(K-mu*I)@Y).real)
var,cov=moments(Xopt)
check('Centered modular-energy optimizer has unit variance',abs(var-1)<1e-13)
check('Optimizer saturates covariance bound',abs(cov-np.sqrt(v))<1e-13)
competitors=[]
for _ in range(30):
 A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));A=(A+A.conj().T)/2;var,cov=moments(A);competitors.append(cov/np.sqrt(var))
check('Covariance bound on 30 generated Hermitian competitors',max(competitors)<=np.sqrt(v)+1e-13)
M=np.diag(m);VM,C=moments(M);r2=C*C/(v*VM);limit=(1-r2)/r2
check('Inherited source is Class C with positive susceptibility',0<r2<.5 and C!=0,r_squared=r2,limiting_entropy_ratio=limit)
errors=[];ratios=[]
for j in [.02,.01,.005,.0025]:
 state=softmax(-(k+j*m));star=projection(state@k);red=entropy(np.diag(star),p);delta=entropy(np.diag(state),star);ratio=delta/red
 ratios.append(ratio);errors.append(abs(ratio-limit))
check('Weak-source stationary ratio approaches alignment prediction',all(0.45<errors[i+1]/errors[i]<0.55 for i in range(len(errors)-1)),source_values=[.02,.01,.005,.0025],ratios=ratios,predicted_limit=limit)
fd=(softmax(-(k+1e-5*m))@k-softmax(-(k-1e-5*m))@k)/(2e-5)
check('Susceptibility mean derivative matches covariance',abs(fd+C)<1e-9,derivative=fd,prediction=-C)
var,cov=moments(2.4*I-.7*K)
check('Nonconstant affine energy source has squared alignment one',abs(cov*cov/(v*var)-1)<1e-13)
var,cov=moments(3*I)
check('Identity source is excluded from normalized alignment',abs(var)<1e-26 and abs(cov)<1e-26)
check('One-percent asymptotic threshold is 1/1.01',abs(1/(1+.01)-.9900990099009901)<1e-15)
check('Squared alignment .99 alone misses one percent',((1-.99)/.99)>.01)
check('Class A lower threshold allows about 5.26 percent',abs((1-.95)/.95-1/19)<1e-15)
check('Weak alignment below .5 exceeds unit entropy ratio',(1-.49)/.49>1)
mu_min=.09003057317;c=.42440454469;B=8/c+1;a=.00065173009
certificate=B*B*a*a/(4*mu_min*c)
check('Retained one-sided certificate coefficient arithmetic',certificate<.0010951,coefficient=certificate)
t=np.linspace(0,3,31);r0=.03;g=1.2
actual=r0*(1-np.exp(-g*t))/g;upper=r0*np.expm1(g*t)/g
check('Stable forced-error fixture obeys Gronwall envelope',np.all(actual<=upper+1e-15))
report={'revision':'3.0','date':datetime.now(timezone.utc).isoformat(),'scope':'New synthetic monograph consistency checks only; no observational data, historical reruns or microscopic validation.','seed':20261119,'checks_passed':len(checks),'all_pass':True,'checks':checks,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(P/'monograph_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
