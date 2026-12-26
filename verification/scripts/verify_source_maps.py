"""Synthetic covariance/projection tests. No pulsar inputs, registration or outcome access."""
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
from scipy.special import softmax
import json,hashlib
P=Path(__file__).resolve().parent.parent;checks=[]
def check(name,condition,**details):
 if not bool(condition):raise RuntimeError(name+': '+repr(details))
 checks.append({'name':name,'pass':True,**details})
H=np.diag([.5,1.5,2.5]);K=H.copy();p=softmax(-np.diag(K));sigma=np.diag(p);I=np.eye(3)
def center(X):return X-np.trace(sigma@X).real*I
def cov(X,Y):
 X,Y=center(X),center(Y);return float(np.trace(sigma@(X@Y+Y@X)).real/2)
def var(X):return cov(X,X)
def score(X):
 w=var(X)
 return None if w<1e-24 else cov(K,X)**2/(var(K)*w)
trial=[I,K,K@K,K@K@K];G=np.array([[cov(x,y) for y in trial] for x in trial]);rank=int(np.linalg.matrix_rank(G,tol=1e-12))
check('Identity is a covariance null direction',var(I)<1e-26)
check('Four polynomial generators have centered rank two, not four',rank==2,rank=rank)
B=[]
for x in trial:
 b=center(x)
 for q in B:b=b-cov(b,q)*q
 if var(b)>1e-12:B.append(b/np.sqrt(var(b)))
def proj(X):return sum((cov(X,b)*b for b in B),np.zeros((3,3)))
check('Orthogonalized basis has positive unit norms and zero cross covariance',len(B)==2 and np.max(abs(np.array([[cov(x,y) for y in B] for x in B])-np.eye(2)))<1e-13)
A=np.zeros((3,3));A[0,2]=A[2,0]=np.sqrt(2);pressure=-A/2;trace=-H+3*pressure
maps={'A: aligned control':H,'B: energy channel':H,'C: trace channel':trace,'D: fixed multi-channel':H+.25*trace+.5*pressure};rows=[]
for name,raw in maps.items():
 m=proj(raw);res=raw-m;rr=score(raw);rp=score(m);fraction=var(res)/var(raw)
 check(name+' projection residual orthogonal to K and retained source',abs(cov(K,res))<1e-12 and abs(cov(m,res))<1e-12)
 check(name+' score inflation identity',abs(rr-rp*var(m)/var(raw))<1e-12)
 rows.append({'map':name,'raw_r_squared':rr,'projected_r_squared':rp,'discarded_source_variance_fraction':fraction})
check('Raw trace and multi-channel sources do not commute with H',np.linalg.norm(H@trace-trace@H)>0 and np.linalg.norm(H@maps['D: fixed multi-channel']-maps['D: fixed multi-channel']@H)>0)
check('Projection manufactures perfect nondegenerate scores in this fixture',all(abs(r['projected_r_squared']-1)<1e-12 for r in rows) and rows[2]['raw_r_squared']<.5 and rows[3]['raw_r_squared']<.5)
check('Trace and pressure channels are linearly dependent with energy',np.max(abs(trace+H-3*pressure))<1e-14)
check('Pure pressure projection has undefined normalized alignment',score(proj(pressure)) is None)
for lam in [-3.,.1,2.]:check('Nonzero scale invariance '+str(lam),abs(score(lam*trace)-score(trace))<1e-13)
check('Zero scaling is degenerate, not an evaluated 0/0 score',score(0*trace) is None)
# General covariance projection identities on complex Hermitian operators.
rng=np.random.default_rng(2026111941);err=[]
for _ in range(100):
 X=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3));X=(X+X.conj().T)/2;M=proj(X);R=X-M
 err.append(abs(var(X)-var(M)-var(R)))
check('Projection variance decomposition on 100 Hermitian fixtures',max(err)<1e-11,max_abs_error=max(err))
# Equal geometry can accompany different generator closure.
k=np.diag(K);v=var(K);mu=p@k
reset_B=mu*np.ones(3)-k
W=np.zeros((3,3));W[0,1]=W[1,0]=.1;W[1,2]=W[2,1]=.03
Q=np.zeros((3,3))
for m in range(3):
 for n in range(3):
  if m!=n:Q[m,n]=W[m,n]/p[n]
for n in range(3):Q[n,n]=-Q[:,n].sum()
other_B=Q.T@k;design=np.column_stack([np.ones(3),k])
res_reset=np.linalg.norm(reset_B-design@np.linalg.lstsq(design,reset_B,rcond=None)[0]);res_other=np.linalg.norm(other_B-design@np.linalg.lstsq(design,other_B,rcond=None)[0])
check('Same K M sigma has identical geometry but different exact-closure status',score(H)>1-1e-14 and res_reset<1e-13 and res_other>1e-3,reset_span_residual=float(res_reset),nonreset_span_residual=float(res_other))
check('Nonreset counterfixture preserves the same reference population',np.max(abs(Q@p))<1e-14)
# The reference moment-continuity inequality is conditional, not a physical robustness result.
violations=[]
for _ in range(100):
 c1,c2=rng.uniform(-2,2,2);v1,v2=rng.uniform(.5,3,2);w1,w2=rng.uniform(.4,4,2)
 actual=abs(c1*c1/(v1*w1)-c2*c2/(v2*w2));bound=4/(.5*.4)*abs(c1-c2)+4/(.5*.5*.4)*abs(v1-v2)+4/(.5*.4*.4)*abs(w1-w2)
 violations.append(actual-bound)
check('Conditional moment-continuity inequality on 100 bounded triples',max(violations)<1e-12)
# Compressed quadratic operators must be formed before truncation.
q2=np.diag(np.arange(3)+.5)+A/2;p2=np.diag(np.arange(3)+.5)-A/2
check('Compressed quadratic energy trace and pressure identities',np.max(abs(.5*(p2+q2)-H))<1e-14 and np.max(abs((p2-2*q2)-trace))<1e-14 and np.max(abs(.5*(p2-q2)-pressure))<1e-14)
text='| Map | Raw squared alignment | Projected squared alignment | Discarded source-variance fraction |\n|---|---:|---:|---:|\n'
for r in rows:text+='| '+r['map']+' | '+format(r['raw_r_squared'],'.9f')+' | '+format(r['projected_r_squared'],'.9f')+' | '+format(r['discarded_source_variance_fraction'],'.9f')+' |\n'
(P/'sections/toy_source_map_table.md').write_text(text)
(P/'source_map_results.json').write_text(json.dumps({'scope':'Synthetic three-level oscillator geometry only; not a derived physical source map, weak-static entropy prediction or pulsar result.','fixture':{'levels':3,'frequency':1,'beta':1,'coefficients':[1,.25,.5],'covariance_rank':rank},'maps':rows},indent=2)+'\n')
report={'revision':'4.8.1','date':datetime.now(timezone.utc).isoformat(),'scope':'Synthetic geometry/projection fixtures only; not T4E completion or an observational test.','seed':2026111941,'checks_passed':len(checks),'all_pass':True,'checks':checks,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(P/'source_map_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
