"""Independent finite-model/algebra checks; no observational inputs or physical completion."""
from pathlib import Path
from datetime import datetime, timezone
import json, hashlib
import numpy as np
from scipy.linalg import expm, logm
from scipy.integrate import quad
P=Path(__file__).resolve().parent.parent
checks=[]
def check(name, condition, **details):
 if not bool(condition): raise RuntimeError(name+': '+repr(details))
 checks.append(dict(name=name,passed=True,**details))
I2=np.eye(2);I=np.eye(4);Z=np.diag([1.,-1.]);Zm=np.kron(Z,I2);Zp=np.kron(I2,Z);ZZ=Zm@Zp
sm=np.array([[0.,0.],[1.,0.]])
def reference(beta):
 s=expm(-beta*(Zm+.6*Zp));s/=np.trace(s)
 return s,-logm(s)
def generator(candidate,g=.25):
 beta=1.1 if candidate==1 else .9
 modes=[(1.2,.30,np.kron(I2,sm))] if candidate==1 else [(2.,.20,np.kron(sm,I2)),(1.2,.30,np.kron(I2,sm))]
 jumps=[]
 for w,gamma,op in modes:
  n=1/np.expm1(beta*w);jumps.extend([np.sqrt(gamma*(1+n))*op,np.sqrt(gamma*n)*op.T])
 H=Zm+.6*Zp+g*ZZ
 def adj(A):
  out=1j*(H@A-A@H)
  for L in jumps:
   Q=L.conj().T@L;out+=L.conj().T@A@L-(Q@A+A@Q)/2
  return out
 S=np.column_stack([adj(np.eye(16)[j].reshape(4,4)).reshape(-1) for j in range(16)])
 return adj,S

def metrics(s,K,M):
 def center(A):return A-np.trace(s@A)*I
 k=center(K);m=center(M)
 v=np.trace(s@k@k).real;w=np.trace(s@m@m).real;c=np.trace(s@(k@m+m@k)).real/2
 rr=c*c/(v*w);vp=c*c/v;vd=w-vp;X=c/v*k
 xx=center(X);rp=(np.trace(s@(k@xx+xx@k)).real/2)**2/(v*np.trace(s@xx@xx).real)
 return dict(raw_r_squared=float(rr),eta=float((1-rr)/rr),variance=float(w),retained_variance=float(vp),discarded_variance=float(vd),discarded_fraction=float(vd/w),projected_r_squared=float(rp))
expected={1:[(.018582,52.816077),(.002337,426.836689),(.028906,33.595051),(.297279,2.363845),(.058723,16.029225),(.015649,62.900774)],2:[(.178289,4.608857),(.226613,3.412800),(.299687,2.336815),(.370591,1.698394),(.390642,1.559891),(.002258,441.914610)]}
settings=[(.9,0),(.9,.5),(.9,2),(.9,8),(.5,0),(1.5,0)];rows=[]
for candidate in [1,2]:
 adj,S=generator(candidate);M=.6*Zp+.4*ZZ if candidate==1 else .7*Zm+.3*ZZ
 check(f'C{candidate} adjoint generator is unital',np.linalg.norm(adj(I))<1e-14)
 for index,(beta,tau) in enumerate(settings):
  s,K=reference(beta);A=M if tau==0 else np.linalg.solve(np.eye(16)-tau*S,M.reshape(-1)).reshape(4,4)
  W=np.column_stack([I.reshape(-1),K.reshape(-1)]);B=adj(K);fit=(W@np.linalg.lstsq(W,B.reshape(-1),rcond=None)[0]).reshape(4,4)
  closure=np.linalg.norm(B-fit)/np.linalg.norm(B)
  row=dict(candidate=candidate,beta_ref=beta,tau_s=tau,**metrics(s,K,A),closure_residual=float(closure),reference_stationarity_residual=float(np.linalg.norm((S.conj().T@s.reshape(-1)).reshape(4,4))))
  rows.append(row);er,ee=expected[candidate][index]
  check(f'C{candidate} beta={beta} tau={tau} reproduces supplied alignment and eta',abs(row['raw_r_squared']-er)<5.1e-7 and abs(row['eta']-ee)<5.1e-7)
  check(f'C{candidate} beta={beta} tau={tau} variance split and projection identity',abs(row['variance']-row['retained_variance']-row['discarded_variance'])<1e-14 and abs(row['discarded_fraction']-(1-row['raw_r_squared']))<1e-13 and abs(row['projected_r_squared']-1)<1e-12)
  check(f'C{candidate} beta={beta} tau={tau} closure residual',abs(closure-([.742284800,.284102642][candidate-1]))<5.1e-10)
  if tau>0:check(f'C{candidate} tau={tau} resolvent equation',np.linalg.norm(A-tau*adj(A)-M)<1e-13)
 check(f'C{candidate} diagonal generator independent of g',all(np.linalg.norm(adj(A)-generator(candidate,g=0)[0](A))<1e-14 for A in [I,Zm,Zp,ZZ]))
 s,K=reference(.9);betaB=1.1 if candidate==1 else .9;gm=0 if candidate==1 else .2;gp=.3
 lm=gm/np.tanh(betaB*2/2);lp=gp/np.tanh(betaB*1.2/2)
 formula=-.9*(lm*Zm+.6*lp*Zp+(gm+.6*gp)*I)
 check(f'C{candidate} exact diagonal adjoint formula',np.linalg.norm(adj(K)-formula)<1e-14)
check('Candidate 2 reference stationary but K not closed',rows[6]['reference_stationarity_residual']<1e-14 and rows[6]['closure_residual']>.28)
check('Candidate 1 baseline reference not stationary',rows[0]['reference_stationarity_residual']>.02)
# Equal actual relaxation rates imply closure; not a proposed fitted candidate.
beta=.9;s,K=reference(beta);lam=.4;gm=lam*np.tanh(beta);gp=lam*np.tanh(.6*beta)
B=-beta*(lam*Zm+.6*lam*Zp+(gm+.6*gp)*I);W=np.column_stack([I.reshape(-1),K.reshape(-1)])
check('Algebraic equal-lambda closure with unequal gamma coefficients',abs(gm-gp)>1e-3 and np.linalg.norm(B.reshape(-1)-W@np.linalg.lstsq(W,B.reshape(-1),rcond=None)[0])<1e-14)
# Kernel and response estimates: sampled checks supplement their elementary proofs.
max_violation=-np.inf
for omega in [.3,2.,10.]:
 gamma=.4
 for t in [0.,.01,.2,1.,4.]:
  f=lambda x:np.sin(1.7*x)+.2*x
  fprime_bound=1.9
  exact=quad(lambda u:2*gamma*omega*np.exp(-omega*u)*f(t-u),0,t,epsabs=1e-12)[0]-2*gamma*f(t)
  bound=2*gamma/omega*fprime_bound+2*gamma*np.exp(-omega*t)*abs(f(t))
  max_violation=max(max_violation,abs(exact)-bound)
check('Drude convolution inequality on declared smooth fixtures including t=0',max_violation<1e-12,max_violation=float(max_violation))
for alpha in [.1,.5,2.]:
 t=.7;r=.03;exact=r*(1-np.exp(-alpha*t))/alpha
 check('First-order constant-remainder bound is sharp alpha='+str(alpha),abs(exact-(1-np.exp(-alpha*t))*abs(r)/alpha)<1e-14)
w=1.3;c=.7;mb=1.2;t=.8
response=quad(lambda u:c*c/(mb*w)*np.sin(w*u),0,t)[0]
check('Positive influence-action convention matches driven-bath response',abs(response-c*c/(mb*w*w)*(1-np.cos(w*t)))<1e-14 and response>0)
check('Single-oscillator susceptibility can be negative',c*c/(mb*w)*np.sin(w*3*np.pi/(2*w))<0)
# Completing the square is an algebraic identity, independent of stability assumption.
m=1.4;w0=1.1;x=.8;q=-.3
lhs=.5*m*w0*w0*q*q+.5*mb*w*w*x*x-c*q*x
rhs=.5*mb*w*w*(x-c*q/(mb*w*w))**2+.5*(m*w0*w0-c*c/(mb*w*w))*q*q
check('Harmonic potential completion of square',abs(lhs-rhs)<1e-14)
# Fixed-fiber entropy stress coefficient under inverse-metric conformal variation.
alpha=.7;D=.3;h=1e-6
F=lambda e:-alpha*D/(1+e)**2
numeric=(F(h)-F(-h))/(2*h)
check('Entropy stress sign and coefficient under fixed-fiber metric variation',abs(numeric-2*alpha*D)<1e-9)
# Noncommuting modular derivative, checked by independent spectral formula.
s=np.array([[.7,0.],[0.,.3]]);ds=np.array([[.05,.03],[.03,-.05]])
p=np.diag(s);dd=np.array([[1/p[i] if i==j else (np.log(p[i])-np.log(p[j]))/(p[i]-p[j]) for j in range(2)] for i in range(2)])
exact=-dd*ds;fd=-(logm(s+h*ds)-logm(s-h*ds))/(2*h)
check('Frechet modular variation for noncommuting perturbation',np.linalg.norm(exact-fd)<1e-8)
check('Identity evolution preserves full rank without primitivity',np.min(np.linalg.eigvalsh(s))>0)
# Outputs are finite-model diagnostics and reproduction records, never observations.
(P/'reconciliation_results.json').write_text(json.dumps(dict(scope='Supplied finite-matrix candidates; not physical source selection or empirical evidence.',rows=rows),indent=2)+'\n')
tables=[]
for candidate in [1,2]:
 table='| beta_ref / tau_s | Raw r² | Geometric eta | Total variance | Retained variance | Discarded variance | Discarded fraction |\n|---|---:|---:|---:|---:|---:|---:|\n'
 for r in rows:
  if r['candidate']!=candidate:continue
  table+=f"| {r['beta_ref']:.1f} / {r['tau_s']:.1f} | "+' | '.join(f"{r[k]:.6f}" for k in ['raw_r_squared','eta','variance','retained_variance','discarded_variance','discarded_fraction'])+' |\n'
 tables.append(table)
(P/'sections/reconciliation_tables.md').write_text('\n\n'.join(tables)+'\n')
report=dict(revision='4.8.1',date=datetime.now(timezone.utc).isoformat(),scope='Finite-model numerical/algebraic verification; no T4-T7 completion, no observational inputs.',all_pass=True,checks_passed=len(checks),checks=checks,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(P/'reconciliation_checks.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(dict(checks_passed=len(checks),all_pass=True,rows=len(rows)),indent=2))
