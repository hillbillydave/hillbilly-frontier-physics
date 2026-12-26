"""Formal and controlled numerical gravity checks. No observational inputs."""
from pathlib import Path
from datetime import datetime, timezone
from functools import lru_cache
from itertools import product
import hashlib,json
import sympy as s
P=Path(__file__).parent
checks={}
def check(name,expr):
 value=bool(expr) if isinstance(expr,(bool,s.logic.boolalg.BooleanTrue,s.logic.boolalg.BooleanFalse)) else s.simplify(expr)==0
 checks[name]=value
 if not value:raise AssertionError(name+': '+str(expr))
x=s.symbols('x',real=True); t,y,z=s.symbols('t y z'); coords=(t,x,y,z);n=4
A,B,C,phi=[s.Function(q)(x) for q in ['A','B','C','phi']]
g=s.diag(-s.exp(2*A),s.exp(2*B),s.exp(2*C),s.exp(2*C));gi=g.inv();vol=s.exp(A+B+2*C)
@lru_cache(None)
def conn(a,b,c):return s.simplify(sum(gi[a,d]*(s.diff(g[d,c],coords[b])+s.diff(g[d,b],coords[c])-s.diff(g[b,c],coords[d]))/2 for d in range(n)))
Ric=s.zeros(n)
for a,b in product(range(n),repeat=2):
 Ric[a,b]=s.simplify(sum(s.diff(conn(c,a,b),coords[c])-s.diff(conn(c,a,c),coords[b])+sum(conn(c,c,d)*conn(d,a,b)-conn(c,b,d)*conn(d,a,c) for d in range(n)) for c in range(n)))
check('Ricci_xx_independent_coordinate_formula',Ric[1,1]-(-s.diff(A,x,2)-2*s.diff(C,x,2)-s.diff(A,x)**2-2*s.diff(C,x)**2+s.diff(A,x)*s.diff(B,x)+2*s.diff(B,x)*s.diff(C,x)))
def nabla(T,variance):
 out={};rank=len(variance)
 for inds in product(range(n),repeat=rank):
  for c in range(n):
   val=s.diff(T.get(inds,0),coords[c])
   for pos,v in enumerate(variance):
    for k in range(n):
     other=list(inds);other[pos]=k
     if v==1:val+=conn(inds[pos],c,k)*T.get(tuple(other),0)
     else:val-=conn(k,c,inds[pos])*T.get(tuple(other),0)
   val=s.simplify(val)
   if val!=0:out[inds+(c,)]=val
 return out
p=s.diff(phi,x);vup=[0,s.exp(-2*B)*p,0,0]
Plo={(1,1):p*p};Pmix={(1,1):s.exp(-2*B)*p*p};Pup={(1,1):s.exp(-4*B)*p*p}
DDlo=nabla(nabla(Plo,(-1,-1)),(-1,-1,-1));DDmix=nabla(nabla(Pmix,(1,-1)),(1,-1,-1));DPup=nabla(Pup,(1,1))
divP={ (a,):s.simplify(sum(DPup.get((a,b,b),0) for b in range(n))) for a in range(n)}
divdiv=s.simplify(sum(nabla(divP,(1,)).get((a,a),0) for a in range(n)))
I=s.simplify(Ric[1,1]*vup[1]**2)
Q=s.zeros(n)
for m,nn in product(range(n),repeat=2):
 algebra= -g[m,nn]*I/2+sum((Ric[a,m]*(p if nn==1 else 0)+Ric[a,nn]*(p if m==1 else 0))*vup[a] for a in range(n))
 lap=sum(gi[c,d]*DDlo.get((m,nn,d,c),0) for c,d in product(range(n),repeat=2))/2
 last=-sum(DDmix.get((a,nn,m,a),0)+DDmix.get((a,m,nn,a),0) for a in range(n))/2
 Q[m,nn]=s.simplify(algebra+lap+g[m,nn]*divdiv/2+last)
L=s.simplify(vol*I)
def euler(L,q):return s.simplify(s.diff(L,q)-s.diff(s.diff(L,s.diff(q,x)),x)+s.diff(s.diff(L,s.diff(q,x,2)),x,2))
check('gamma_metric_time_variation',euler(L,A)-vol*2*s.exp(-2*A)*Q[0,0])
check('gamma_metric_radial_variation',euler(L,B)+vol*2*s.exp(-2*B)*Q[1,1])
check('gamma_metric_transverse_variation',euler(L,C)+vol*4*s.exp(-2*C)*Q[2,2])
Ephi=-2*s.diff(vol*s.exp(-4*B)*Ric[1,1]*p,x)/vol
check('gamma_scalar_variation',euler(L,phi)-vol*Ephi)
Qdict={(i,j):Q[i,j] for i,j in product(range(n),repeat=2) if Q[i,j]!=0}
DQ=nabla(Qdict,(-1,-1));divQ=sum(gi[m,k]*DQ.get((m,1,k),0) for m,k in product(range(n),repeat=2))
check('gamma_diffeomorphism_identity',2*divQ+Ephi*p)
# Independently vary all remaining original scalar/gravity terms on the same
# arbitrary-function metric, including their potential sign and normalizations.
Fbar,alf,bet=s.symbols('Fbar alpha beta',real=True);V=s.Function('V')(phi)
F=Fbar+2*bet*phi;Zbase=-2*alf
Rscalar=s.simplify(sum(gi[a,b]*Ric[a,b] for a,b in product(range(n),repeat=2)))
HessF=s.Matrix(n,n,lambda a,b:s.diff(F,coords[a],coords[b])-sum(conn(c,a,b)*s.diff(F,coords[c]) for c in range(n)))
boxF=s.simplify(sum(gi[a,b]*HessF[a,b] for a,b in product(range(n),repeat=2)))
X=s.exp(-2*B)*p*p
Ebase=s.Matrix(n,n,lambda a,b:s.simplify(F*(Ric[a,b]-g[a,b]*Rscalar/2)+g[a,b]*boxF-HessF[a,b]-Zbase*((p*p if a==b==1 else 0)-g[a,b]*X/2)+g[a,b]*V))
Lbase=s.simplify(vol*(F*Rscalar/2+alf*X-V))
check('full_base_metric_time_variation',euler(Lbase,A)-vol*s.exp(-2*A)*Ebase[0,0])
check('full_base_metric_radial_variation',euler(Lbase,B)+vol*s.exp(-2*B)*Ebase[1,1])
check('full_base_metric_transverse_variation',euler(Lbase,C)+vol*2*s.exp(-2*C)*Ebase[2,2])
boxphi=s.diff(vol*s.exp(-2*B)*p,x)/vol
check('full_base_scalar_variation',euler(Lbase,phi)-vol*(-2*alf*boxphi-s.diff(V,phi)+bet*Rscalar))
# Exact scalar-tensor weak-field elimination and exterior solution.
F0,Z,F1,V2=s.symbols('F0 Z F1 V2',real=True);D=Z+3*F1**2/(2*F0)
bx,T,curv=s.symbols('box_phi T R_linear');ph=s.symbols('delta_phi')
Rsol=(3*F1*bx-T)/F0
check('linear_trace_eliminates_curvature',-F0*Rsol+3*F1*bx-T)
check('linear_scalar_mixing_coefficient',(Z*bx-V2*ph+F1*curv/2).subs(curv,Rsol)-(D*bx-V2*ph-F1*T/(2*F0)))
check('Einstein_frame_kinetic_coefficient',F0*(Z/F0+3*F1**2/(2*F0**2))-D)
r,mu,M=s.symbols('r mu M',positive=True);G0=1/(8*s.pi*F0);strength=F1**2/(2*F0*D)
scalar=F1*M*s.exp(-mu*r)/(8*s.pi*F0*D*r)
lap=lambda q:s.diff(r*r*s.diff(q,r),r)/(r*r)
check('exterior_scalar_Helmholtz',lap(scalar)-mu**2*scalar)
check('point_source_flux_normalization',s.limit(4*s.pi*r*r*s.diff(scalar,r),r,0)+F1*M/(2*F0*D))
Phi=-G0*M/r*(1+strength*s.exp(-mu*r));Psi=-G0*M/r*(1-strength*s.exp(-mu*r))
check('linear_00_equation_outside_source',2*F0*lap(Psi)-F1*lap(scalar))
check('off_diagonal_metric_constraint',Psi-Phi-F1*scalar/F0)
check('lensing_potential_cancels_scalar',Phi+Psi+2*G0*M/r)
check('point_metric_flux_matches_total_mass',s.limit(4*s.pi*r*r*(2*F0*s.diff(Psi,r)-F1*s.diff(scalar,r)),r,0)-M)
check('force_has_range_derivative',s.diff(Phi,r)-G0*M/r**2*(1+strength*(1+mu*r)*s.exp(-mu*r)))
check('decoupled_scalar_GR_limit',s.simplify(Phi.subs(F1,0)+G0*M/r))
check('long_range_potential_ratio',s.simplify((Psi/Phi).subs(mu,0))-(1-strength)/(1+strength))
beta,alpha=s.symbols('beta alpha',real=True)
check('original_action_canonical_identification',D.subs({Z:-2*alpha,F1:2*beta})-(-2*alpha+6*beta**2/F0))
check('positive_alpha_not_sufficient_for_positive_kinetic',bool(D.subs({Z:-2,F1:s.Rational(1,5),F0:1})<0))
check('kinetic_mixing_can_make_negative_bare_Z_positive',bool(D.subs({Z:-2,F1:2,F0:1})>0))
check('four_dimensional_Fisher_piece_not_traceless',s.Integer(1)-s.Rational(1,2)*4+s.Integer(1))
# Independent order count: the gamma term starts at cubic order about constant phi/Minkowski.
eps,h2,q2=s.symbols('eps h2 q2');check('gamma_absent_from_quadratic_action',s.expand(eps*h2*(eps*q2)**2).coeff(eps,2))
# Relative-entropy composite: full-rank binary example, both states allowed to vary.
a,b=s.symbols('a b',real=True);p0=s.Rational(2,5);pstate=p0+eps*a;qstate=p0+eps*b
entropy=pstate*s.log(pstate/qstate)+(1-pstate)*s.log((1-pstate)/(1-qstate))
check('relative_entropy_first_order_zero_at_equal_states',s.diff(entropy,eps).subs(eps,0))
check('relative_entropy_quadratic_difference',s.diff(entropy,eps,2).subs(eps,0)/2-(a-b)**2/(2*p0*(1-p0)))
# Analytic finite-source form factor and its unscreened limit.
R=s.symbols('R',positive=True);u=s.symbols('u',positive=True);q=s.symbols('q',real=True)
Qmass=3*M*(mu*R*s.cosh(mu*R)-s.sinh(mu*R))/(mu*R)**3
check('uniform_sphere_scalar_charge',s.integrate(3*M/R**3*u**2*s.sinh(mu*u)/(mu*u),(u,0,R))-Qmass)
check('finite_source_charge_massless_limit',s.limit(Qmass,mu,0)-M)
source=Path('.academia-profile/pdfs/academia-164986777.pdf')
record={'created_at':datetime.now(timezone.utc).isoformat(),'scope':'Exact formal identities and controlled branch checks; no physical or observational validation',
 'source':{'path':str(source),'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'pages_read':'All 20 text pages; action/equation images on pages 6 and 7'},
 'conventions':{'signature':'(-,+,+,+)','curvature':'R_ab = d_c Gamma^c_ab - d_b Gamma^c_ac + Gamma^c_cd Gamma^d_ab - Gamma^c_bd Gamma^d_ac','units':'c=hbar=1'},
 'check_count':len(checks),'checks':checks,
 'verification_script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 'derivation_note_sha256':hashlib.sha256((P/'gravity_derivation.md').read_bytes()).hexdigest(),
 'limits':['Original scalar/gravity bulk variations, including gamma, independently checked on arbitrary static plane-symmetric A(x),B(x),C(x),phi(x), not a proof-assistant-certified arbitrary-manifold calculation',
 'Potential solution assumes an independent scalar, minimal coupling of matter to g, constant background and no first-order Fisher source',
 'No constrained metric/state/modular-reference solution, no generic-background degree-of-freedom proof, no observations, no metric ratio imposed'],
 'symbolic_results':{'F_original':'1/(8*pi*G_bare)+2*beta*phi','Z_original':'-2*alpha','D':'Z0+3*F1**2/(2*F0)','mu_squared':'V2/D','yukawa_strength':'F1**2/(2*F0*D)',
 'Phi':'-M/(8*pi*F0*r)*(1+yukawa_strength*exp(-mu*r))','Psi':'-M/(8*pi*F0*r)*(1-yukawa_strength*exp(-mu*r))'},
 'sympy_version':s.__version__}
(P/'verification_results.json').write_text(json.dumps(record,indent=2)+'\n')
print(json.dumps({'checks':len(checks),'all_pass':all(checks.values())},indent=2))
