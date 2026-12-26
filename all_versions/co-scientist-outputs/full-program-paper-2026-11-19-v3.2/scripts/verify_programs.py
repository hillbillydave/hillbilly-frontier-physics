"""Program-structure and component sanity checks, NOT solutions of T3.6 or T5-T8."""
from pathlib import Path
from datetime import datetime,timezone
import re,json,hashlib
import numpy as np
from scipy.special import softmax
P=Path(__file__).resolve().parent.parent;text=(P/'full_paper.md').read_text();checks=[]
def check(name,condition,**details):
 if not bool(condition):raise RuntimeError(name+': '+repr(details))
 checks.append({'name':name,'pass':True,**details})
program=text.split('### 19.2.',1)[1].split('### 19.6.',1)[0]
labels=['T5A','T5B','T6A','T6B','T6C','T7A','T7B','T7C','T8A','T8B','T8C','T8D']
check('All twelve named subprogram headings appear once',all(len(re.findall(r'^#### '+label+r' —',program,re.M))==1 for label in labels))
for label in labels:
 segment=program.split('#### '+label+' —',1)[1].split('#### ',1)[0]
 check(label+' has question or present-content framing, success criterion and open status','**Success criterion.**' in segment and '**Current status: open' in segment and ('**Question.**' in segment or '**Present content.**' in segment))
frontier=text.split('### 19.7.',1)[1].split('## 20.',1)[0]
check('Frontier table is the last section before Chapter 20',bool(frontier.strip()) and '### ' not in frontier and '| T4E Matter-to-Source Mapping | Open;' in frontier)
domain=text.split('### 5.8.',1)[1].split('## 6.',1)[0]
check('T3.6 distinguishes finite weak amplitudes from larger open domains','small but finite interval is already certified' in domain and 'maximal domain' in domain)
check('Coherent-state obstruction is not mislabeled as merely open','unrestricted homogeneous relative state bound is false' in domain)
check('Noncommuting observable theory is separated from the state certificate','T3 observable bounds already apply' in domain)
check('T6A retains all four dependencies and the modular constraint',all(x in program for x in [r'\delta\rho',r'\delta\sigma',r'\delta K',r'\delta g_{\mu\nu}',r'\Omega_\sigma']) and 'not four unconstrained independent variations' in program)
check('T8 retains no-unblinding and unsigned-exposure limitations','Declarations remain unsigned' in program and 'No new measurement retrieval or unblinding is authorized' in program)
# Full-rank coherent initial data can violate every purely relative certificate at phi=0.
k=np.array([0.,1.,2.]);p=softmax(-k);sigma=np.diag(p);rho=sigma.copy();rho[0,1]=rho[1,0]=.001
check('Coherent witness is a positive normalized state',np.min(np.linalg.eigvalsh(rho))>0 and abs(np.trace(rho)-1)<1e-14)
phi=(np.diag(rho)@k-p@k)/np.sqrt(p@(k-p@k)**2)
def logm_hermitian(A):
 vals,U=np.linalg.eigh(A);return (U*np.log(vals))@U.conj().T
entropy=float(np.trace(rho@(logm_hermitian(rho)-logm_hermitian(sigma))).real)
check('Coherent witness has phi=0 and strictly positive discarded entropy',abs(phi)<1e-15 and entropy>1e-8,phi=float(phi),discarded_entropy=entropy)
# Component check for the already known normalized-exponential derivative; not joint dynamics.
K=np.diag(k);dK=np.array([[.2,.3,.1],[.3,-.1,-.2],[.1,-.2,.4]])
L=np.empty((3,3))
for i in range(3):
 for j in range(3):L[i,j]=p[i] if i==j else (p[i]-p[j])/(np.log(p[i])-np.log(p[j]))
dsigma=-L*(dK-np.trace(sigma@dK)*np.eye(3))
def normalized_exp(A):
 vals,U=np.linalg.eigh(A);return (U*softmax(-vals))@U.T
h=1e-5;finite=(normalized_exp(K+h*dK)-normalized_exp(K-h*dK))/(2*h)
error=float(np.max(np.abs(dsigma-finite)))
check('Constrained modular variation matches a noncommuting finite difference',error<1e-9,max_abs_error=error)
check('Constrained modular variation preserves the trace',abs(np.trace(dsigma))<1e-14)
identity=-L*(2*np.eye(3)-np.trace(sigma@(2*np.eye(3)))*np.eye(3))
check('Modular identity-shift gauge gives zero reference variation',np.max(abs(identity))<1e-14)
# Illustrate affine-velocity cancellation in the stated restricted action class.
x,t=.3,.4;A_x=2*x+t;A_t=x;V_x=x**3+t*t
els=[A_x*velocity+A_t-(A_x*velocity-V_x) for velocity in [-10.,-1.,0.,1.,10.]]
check('Affine-velocity Euler-Lagrange fixture has no retained velocity dependence',max(abs(e-(A_t+V_x)) for e in els)<1e-13,euler_lagrange_values=els)
check('No full ZIP or packaging entry point was generated',not list(P.glob('*.zip')) and not (P/'scripts/build_package.py').exists())
report={'revision':'3.2','date':datetime.now(timezone.utc).isoformat(),'scope':'Editorial/structural checks and component sanity fixtures only. T3.6 and T5A-T8D remain open; no new physical source, joint theory or empirical validation.','checks_passed':len(checks),'all_pass':True,'checks':checks,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
(P/'program_checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
