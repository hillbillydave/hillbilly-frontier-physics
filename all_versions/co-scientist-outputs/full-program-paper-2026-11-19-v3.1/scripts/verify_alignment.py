"""Focused generated-matrix checks for the v3.1 T4C/T4D addition; no archive or data access."""
from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
import numpy as np
from scipy.special import softmax
from scipy.optimize import brentq
P=Path(__file__).resolve().parent.parent
rng=np.random.default_rng(202611191);checks=[]
def check(name,condition,**details):
 if not bool(condition):raise RuntimeError(name+': '+repr(details))
 checks.append({'name':name,'pass':True,**details})
k=np.array([0.,1.,2.]);K=np.diag(k);I=np.eye(3);p=softmax(-k);S=np.diag(p)
def centered(X):return X-np.trace(S@X).real*I
def cov(X,Y):
 X,Y=centered(X),centered(Y)
 return float(np.trace(S@(X@Y+Y@X)).real/2)
v=cov(K,K)
errors=[];gauge=[];orth=[]
for _ in range(100):
 A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));N=(A+A.conj().T)/2
 N=N-cov(K,N)/v*K;a=rng.choice([-1,1])*rng.uniform(.2,2)
 M=a*K+N;W=cov(N,N);VM=cov(M,M);r2=cov(K,M)**2/(v*VM);eta=W/(a*a*v)
 errors.append(abs(r2-a*a*v/(a*a*v+W)))
 orth.append(abs(cov(K,N)))
 gauge.append(abs(cov(K,M+17*I)**2/(v*cov(M+17*I,M+17*I))-r2))
check('100 Hermitian-source orthogonal decompositions',max(orth)<2e-13,max_covariance_residual=max(orth))
check('T4C exact alignment identity on 100 fixtures',max(errors)<2e-13,max_abs_error=max(errors))
check('Identity-shift invariance on 100 fixtures',max(gauge)<2e-12,max_abs_error=max(gauge))
check('Identity is a covariance null direction',abs(cov(I,I))<1e-26 and abs(cov(K,I))<1e-14)
# Unsymmetrized covariance is not a real inner product for arbitrary observables.
sig=np.diag([.7,.3]);sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]])
raw=np.trace(sig@sx@sy);sym=np.trace(sig@(sx@sy+sy@sx))/2
check('Symmetrization resolves the complex-covariance counterexample',abs(raw.imag-.4)<1e-14 and abs(sym)<1e-14,raw_imaginary_part=float(raw.imag))
M=np.diag([0.,.3,-.2]);a=cov(K,M)/v;N=M-a*K;W=cov(N,N);eta=W/(a*a*v);r2=cov(K,M)**2/(v*cov(M,M))
check('Inherited entropy limit equals its orthogonal/aligned variance ratio',abs(eta-(1-r2)/r2)<1e-11,eta=eta,r_squared=r2)
check('Aligned nonconstant source has zero contamination',abs(cov(.7*K,.7*K)-.7**2*v)<1e-14)
N=np.array([[0,1,0],[1,0,0],[0,0,0]],float)
check('Zero-aligned-component source has r squared zero and nonzero variance',abs(cov(K,N))<1e-14 and cov(N,N)>0)
etas=np.array([0.,1e-5,1e-3,.1,1.]);remainder=1/(1+etas)-(1-etas)
check('Small-contamination expansion has the stated exact remainder',np.max(abs(remainder-etas**2/(1+etas)))<1e-14 and np.all(remainder>=-1e-14))
for delta,exact in [(.01,100/101),(.05,20/21),(.1,10/11)]:
 threshold=1/(1+delta)
 check('Asymptotic threshold for delta='+str(delta),abs(threshold-exact)<1e-14,threshold=threshold)
# The entropy identity is about the limit: retain a concrete finite-J inequality witness.
def projection(mean):
 lam=brentq(lambda x:softmax(-(1-x)*k)@k-mean,-100,100,xtol=1e-13)
 return softmax(-(1-lam)*k)
def D(x,y):return float(np.sum(x*(np.log(x)-np.log(y))))
ratios=[]
for j in [.02,.01,.005,.0025]:
 state=softmax(-(k+j*np.diag(M)));star=projection(state@k);ratios.append(D(state,star)/D(star,p))
differences=np.abs(np.array(ratios)-eta)
check('Finite-source ratio is not identically eta',abs(ratios[0]-eta)>.1,finite_source_ratio=ratios[0],asymptotic_eta=eta)
check('Finite-source ratios converge toward eta',np.all(np.diff(differences)<0),ratios=ratios)
check('Threshold equivalence on a grid',all(((x<=d)==(1/(1+x)>=1/(1+d))) for x in [0.,.001,.01,.1,1.] for d in [.01,.05,.1]))
check('O(1) alone does not exclude a vanishing sequence',all(1/n<=1 for n in [1,10,100,1000]))
report={'revision':'3.1','date':datetime.now(timezone.utc).isoformat(),'scope':'Focused synthetic algebra/asymptotic checks; no physical source derivation, empirical data or archive build.','seed':202611191,'checks_passed':len(checks),'all_pass':True,'checks':checks,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(P/'alignment_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
