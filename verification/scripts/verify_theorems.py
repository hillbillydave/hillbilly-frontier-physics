"""Rerun retained theorem-statement checks for v4.8.1; not a physical derivation or validation."""
from pathlib import Path
from datetime import datetime,timezone
import re,json,hashlib
import numpy as np
from scipy.linalg import expm
from scipy.integrate import quad
from scipy.special import softmax
P=Path(__file__).resolve().parent.parent
checks=[]
def check(name,condition,**details):
 if not bool(condition):raise RuntimeError(name+': '+repr(details))
 checks.append({'name':name,'pass':True,**details})
# T1: a genuinely varying unitary generator, detectable preparation and a blind one.
I2=np.eye(2);X=np.array([[0,1],[1,0]],complex);Y=np.array([[0,-1j],[1j,0]]);Z=np.diag([1.,-1.]);H0=.4*X
A=lambda rho:-1j*(Z@rho-rho@Z)
def evolve(rho,j,t):
 U=expm(-1j*(H0+j*Z)*t);return U@rho@U.conj().T
tau=(I2+.4*X)/2;witness=A(tau);O=witness;j0=.3
check('T1 generator derivative is nonzero on a full-rank preparation',np.linalg.norm(witness)>0 and np.min(np.linalg.eigvalsh(tau))>0)
check('T1 derivative output is Hermitian and traceless',np.max(abs(witness-witness.conj().T))<1e-14 and abs(np.trace(witness))<1e-14)
T=.7;h=1e-5
finite=float(np.trace(O@(evolve(tau,j0+h,T)-evolve(tau,j0-h,T))).real/(2*h))
def response(t):
 return quad(lambda s:float(np.trace(O@evolve(A(evolve(tau,j0,s)),j0,t-s)).real),0,t,epsabs=1e-12)[0]
analytic=response(T)
check('T1 Duhamel response agrees with source finite difference',abs(finite-analytic)<1e-9,finite_difference=finite,duhamel=analytic)
leading=float(np.trace(witness@witness).real)
ratios=[response(t)/t for t in [1e-2,1e-3,1e-4]]
check('T1 short-time coefficient is Tr(X squared)',abs(ratios[-1]-leading)<1e-7 and np.all(np.array(ratios)>0),ratios=ratios,coefficient=leading)
check('Nonzero generator derivative does not imply response of the maximally mixed preparation',np.linalg.norm(A(tau))>0 and np.linalg.norm(A(I2/2))==0 and np.max(abs(evolve(I2/2,.9,T)-evolve(I2/2,-.4,T)))<1e-14)
check('Unitary T1 fixture preserves state positivity and trace',np.min(np.linalg.eigvalsh(evolve(tau,j0,T)))>0 and abs(np.trace(evolve(tau,j0,T))-1)<1e-14)
# T2: exact sharp constant forcing bounds and the omitted-rate obstruction.
for gamma in [.1,.5,1.,3.]:
 r=.07;x0=.2;errors=[]
 for t in [0.,.1,1.,10.]:
  x=np.exp(-gamma*t)*x0+(1-np.exp(-gamma*t))*r/gamma
  bound=np.exp(-gamma*t)*abs(x0)+(1-np.exp(-gamma*t))*abs(r)/gamma
  errors.append(abs(abs(x)-bound))
 check('T2 scalar sharp bound with relaxation rate '+str(gamma),max(errors)<1e-14,max_abs_error=max(errors))
gamma=.1;t=1000.;x=.07/gamma*(1-np.exp(-gamma*t));wrong=.07
check('Omitting inverse relaxation rate can violate the forcing bound',x>wrong,exact_response=float(x),incorrect_forcing_budget=wrong)
N=50.;AN=np.array([[1.,-N],[0.,1.]]);t=1.;actual=expm(-t*AN);expected=np.exp(-t)*np.array([[1.,N*t],[0.,1.]])
check('Nonnormal counterexample has the stated propagator',np.max(abs(actual-expected))<1e-12)
check('Fixed positive spectrum does not imply unit-prefactor contraction',np.allclose(np.linalg.eigvals(AN),[1,1]) and np.linalg.norm(actual,2)>np.exp(-1)*10,propagator_norm=float(np.linalg.norm(actual,2)))
AD=np.diag([.4,1.3]);xi=np.array([.2,-.3]);R=np.array([-.1,.2]);gamma=.4
vector_checks=[]
for t in [0.,.3,1.,5.]:
 U=expm(-AD*t);state=U@xi+np.linalg.solve(AD,(np.eye(2)-U)@R)
 bound=np.exp(-gamma*t)*np.linalg.norm(xi)+(1-np.exp(-gamma*t))/gamma*np.linalg.norm(R)
 vector_checks.append(np.linalg.norm(state)<=bound+1e-14)
check('T2 vector propagator bound controls constant forcing',all(vector_checks))
# T4 covariance geometry and signed/squared maximum distinctions.
k=np.array([0.,1.,2.]);K=np.diag(k);p=softmax(-k);sigma=np.diag(p);I=np.eye(3)
def center(B):return B-np.trace(sigma@B).real*I
def cov(B,C):
 B,C=center(B),center(C);return float(np.trace(sigma@(B@C+C@B)).real/2)
v=cov(K,K);opt=center(K)/np.sqrt(v)
check('T4E.2 optimizer is centered with unit covariance norm',abs(np.trace(sigma@opt))<1e-14 and abs(cov(opt,opt)-1)<1e-14)
check('T4E.2 signed optimum equals sqrt(v)',abs(cov(K,opt)-np.sqrt(v))<1e-14)
check('Identity shifts leave the optimizer nonunique before centering',abs(cov(K,opt+7*I)-np.sqrt(v))<1e-14 and abs(cov(opt+7*I,opt+7*I)-1)<1e-14)
check('Squared alignment has both signs, signed maximum does not',abs(cov(K,-opt)+np.sqrt(v))<1e-14 and abs(cov(K,-opt)**2-v)<1e-14)
rng=np.random.default_rng(202611194);max_violation=0.;max_identity_error=0.
for _ in range(100):
 B=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));M=(B+B.conj().T)/2;M=M/np.sqrt(cov(M,M))
 max_violation=max(max_violation,cov(K,M)**2-v)
 a=cov(K,M)/v;perp=M-a*K;W=cov(perp,perp);r2=cov(K,M)**2/(v*cov(M,M))
 max_identity_error=max(max_identity_error,abs(r2-a*a*v/(a*a*v+W)))
check('100 Hermitian-source fixtures obey covariance Cauchy-Schwarz',max_violation<1e-13,max_violation=max_violation)
check('100 Hermitian-source fixtures obey T4C orthogonal decomposition',max_identity_error<1e-13,max_abs_error=max_identity_error)
transverse=np.array([[0,1,0],[1,0,0],[0,0,0]],float);transverse/=np.sqrt(cov(transverse,transverse));mixed=np.sqrt(.96)*opt+.2*transverse
check('Nonzero orthogonal contamination strictly lowers the normalized maximum',abs(cov(mixed,mixed)-1)<1e-14 and abs(cov(K,mixed)**2/v-.96)<1e-14)
M=np.diag([0.,.3,-.2]);a=cov(K,M)/v;W=cov(M-a*K,M-a*K);eta=W/(a*a*v);r2=cov(K,M)**2/(v*cov(M,M))
check('Inherited source retains the recorded eta and alignment',abs(eta-48.77814809803308)<1e-11 and abs(eta-(1-r2)/r2)<1e-11,eta=eta,r_squared=r2)
for delta,exact in [(.01,100/101),(.05,20/21),(.1,10/11)]:
 check('T4D exact asymptotic threshold '+str(delta),abs(1/(1+delta)-exact)<1e-14,threshold=exact)
# Moving-reference identity: component kinematics, not a joint physical law.
rho=sigma.copy();rho[0,1]=rho[1,0]=.01;drho=np.diag([.02,-.01,-.01]);dK=np.array([[.2,.3,.1],[.3,-.1,-.2],[.1,-.2,.4]])
L=np.empty((3,3))
for i in range(3):
 for j in range(3):L[i,j]=p[i] if i==j else (p[i]-p[j])/(np.log(p[i])-np.log(p[j]))
ds=-L*(dK-np.trace(sigma@dK)*I);AA=center(K)
dv=np.trace(ds@AA@AA+sigma@(AA@dK+dK@AA)).real
phi=float(np.trace((rho-sigma)@K).real/np.sqrt(v))
dphi=float(np.trace((drho-ds)@AA+(rho-sigma)@dK).real/np.sqrt(v)-phi*dv/(2*v))
def sig(A):
 vals,U=np.linalg.eigh(A);return (U*softmax(-vals))@U.conj().T
def coord(r,A):
 s=sig(A);mu=np.trace(s@A).real;vv=np.trace(s@(A-mu*I)@(A-mu*I)).real
 return float((np.trace(r@A).real-mu)/np.sqrt(vv))
h=1e-5;fd=(coord(rho+h*drho,K+h*dK)-coord(rho-h*drho,K-h*dK))/(2*h)
check('Moving-reference component formula agrees with finite differences',abs(dphi-fd)<1e-9,formula=dphi,finite_difference=fd)
check('Modular component variation preserves normalization',abs(np.trace(ds))<1e-14)
check('Closure coordinate is invariant under a modular identity shift',abs(coord(rho,K+7*I)-coord(rho,K))<1e-13)
# Structural checks are deliberately distinguished from mathematical fixtures.
text=(P/'full_paper.md').read_text()
check('Seven requested parts and twenty-five consecutive chapters',len(re.findall(r'^# Part [IVX]+\.',text,re.M))==7 and re.findall(r'^## (\d+)\.',text,re.M)==list(map(str,range(1,26))))
check('Canonical T3A through T3E and domain program are present',all(x in text for x in ['T3A —','T3B —','T3C —','T3D —','T3E —','T3.6 —']))
check('Maximum-alignment result is identified as T4E.2 with uniqueness conventions','### 12.2. T4E.2 — Maximum Alignment Theorem' in text and '**Uniqueness convention.**' in text)
check('No full ZIP generated',not list(P.glob('*.zip')) and not (P/'scripts/build_package.py').exists())
report={'revision':'4.8.1','date':datetime.now(timezone.utc).isoformat(),'scope':'Synthetic theorem/kinematic fixtures and structural checks; no microscopic source derivation, no solution of T5-T8, no observations or full-archive reruns.','checks_passed':len(checks),'all_pass':True,'seed':202611194,'checks':checks,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'manuscript_sha256':hashlib.sha256(text.encode()).hexdigest()}
(P/'theorem_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
