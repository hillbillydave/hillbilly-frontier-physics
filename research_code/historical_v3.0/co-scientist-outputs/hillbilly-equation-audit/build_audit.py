from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient
import json, hashlib, requests

out=Path('co-scientist-outputs/hillbilly-equation-audit')
nb=nbf.v4.new_notebook()
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s))
def code(s): cells.append(nbf.v4.new_code_cell(s))
md(r'''# Symbolic and numerical audit: The Hillbilly Frontier

**Source locked:** David E. Blackwell, April 2026, 53-page original version, DOI [10.5281/zenodo.19531294](https://doi.org/10.5281/zenodo.19531294). The requested DOI `10.5281/zenodo.19531293` is a concept DOI; it currently resolves to a different, Part III PDF. This notebook audits only the title-matching original, not Parts II or III.

**Method.** Equations below are manually transcribed, with PDF page/section locators (the source has no equation numbers). Critical formulas were checked against page images, including pp. 6, 15, 17, 47–48 and the tables on p. 50. Assertions test exact symbolic residuals, explicit counterexamples, independent finite differences, quadrature and limits. An assertion that a residual is **nonzero** confirms a discrepancy; it does not endorse the paper's equation. Illustrative numbers are dimensionless, not fitted galaxy parameters.

**Scope.** All 53 pages were read. Mathematical content is concentrated in §§2–11, §12.7 and Appendix A; §§13–16 repeat definitions and introduce threshold hypotheses rather than derivations. No numbered theorem is present. The claimed proofs in §6 and Appendix A are tested below. Lean/lake, Coq and Isabelle were not on PATH. We take the requested alternative of proving nearby conditional statements, checked symbolically; **no proof-assistant certification is claimed**. Observational fits and physical claims are not established by algebraic checks.

**Notation.** `a(phi)` denotes the QSTF rate, to distinguish it from the hybrid mass exponent `h`; `b` denotes the proportionality constant beta, not Jeans anisotropy. Natural units c=1 unless restored explicitly. All differentiations are between pulses, on smooth branches with positive rate and expansion. Pulse resets require separate matching conditions.
''')
code('''import sys, platform, hashlib, json
from pathlib import Path
import sympy as s
import numpy as np
from scipy.integrate import quad
from IPython.display import display
print('Python', platform.python_version(), 'SymPy', s.__version__, 'NumPy', np.__version__)
checks=[]
def zero(name, expr):
    res=s.simplify(s.expand_power_base(s.expand(expr)))
    assert res == 0, (name, res)
    checks.append((name, 'verified identity'))
    return res
def counter(name, residual):
    res=s.simplify(residual)
    assert res != 0, name
    checks.append((name, 'counterexample / discrepancy confirmed'))
    print(name, ':', res)
    return res
phi,t,r=s.symbols('phi t r', positive=True)
a=s.Function('a')(phi)
D=s.Function('D')(phi)
b=s.symbols('b', positive=True)
''')
md(r'''## 1. KL curvature, signature and coordinate changes — §§2.2–2.4, pp. 6–7; A.1, A.7, pp. 47–49

Transcription:
\[
D_{KL}(P\Vert Q)=\int P\log(P/Q)dx,\qquad
 g^{(O)}_{\mu\nu}=\partial_\mu\partial_\nu D_{KL},\qquad
 g^{(O)}_{00}=-\partial_\tau^2D_{KL}.
\]
The general Hessian prescription and the temporal prescription differ by an inserted sign. At coincidence in a regular family, the KL Hessian is positive semidefinite; no real nonsingular change of coordinates makes a positive-definite Hessian Lorentzian. This does not prohibit defining a separate Lorentzian construction, but the minus sign is additional structure.

For an actual KL example, use equal-variance Gaussians: \(D_{KL}(N(\mu,\sigma^2)\Vert N(0,\sigma^2))=\mu^2/(2\sigma^2)\). The notebook also evaluates the defining integral numerically. Under a nonlinear map \(\mu=\mu(u)\),
\[
\frac{d^2D}{du^2}=D_{\mu\mu}(\mu')^2+D_\mu\mu''.
\]
The raw Hessian is a tensor under arbitrary reparameterizations only at a stationary point, or if replaced by a covariant Hessian with a specified connection. Appendix A.1 omits the second term if read as a second derivative; as a metric pullback its first term is valid, but it then differs from the raw-Hessian prescription away from stationarity.
''')
code('''mu,sigma,u=s.symbols('mu sigma u', positive=True)
DG=mu**2/(2*sigma**2)
zero('Gaussian KL curvature', s.diff(DG,mu,2)-1/sigma**2)
H=s.hessian((s.Symbol('x')**2+s.Symbol('y')**2)/2,(s.Symbol('x'),s.Symbol('y')))
assert H.eigenvals()=={s.Integer(1):2}
checks.append(('Gaussian two-mean Hessian positive definite', 'verified example'))
for m,sd in [(0.,1.),(0.7,1.3),(2.,0.8)]:
    # log density ratio is mu*x/sigma^2 - mu^2/(2*sigma^2); no underflow division
    val=quad(lambda x: np.exp(-0.5*((x-m)/sd)**2)/(np.sqrt(2*np.pi)*sd)*(m*x/sd**2-m*m/(2*sd**2)), -np.inf,np.inf)[0]
    assert np.isclose(val,m*m/(2*sd**2),atol=1e-11)
    print('KL integral', m,sd,val)
raw=s.diff(DG.subs(mu,u**2),u,2)
pullback=s.diff(DG,mu,2).subs(mu,u**2)*s.diff(u**2,u)**2
zero('Hessian chain rule',raw-pullback-s.diff(DG,mu).subs(mu,u**2)*s.diff(u**2,u,2))
counter('D01/D04 nonlinear Hessian versus pullback',raw-pullback)
print('At u=1, sigma=1: raw =',raw.subs({u:1,sigma:1}),'pullback =',pullback.subs({u:1,sigma:1}))
''')
md(r'''## 2. QSTF chain rule — §§3.2–3.4 and 6.1–6.2, pp. 8–9, 14

Transcription:
\[
\tau=\int\frac{d\phi}{a(\phi)},\quad \dot\phi=a(\phi),\quad
\partial_\tau=a\partial_\phi,\quad
\partial_\tau^2D=a^2D''+aa'D',\quad
 g_{00}=-(a^2D''+aa'D').
\]
These identities are correct for a smooth invertible branch, with \(a\ne0\). Monotonicity of \(\phi\) alone does **not** imply \(D'=0\). The inverse-time integral requires initial conditions, and its limit as \(a\to0\) is singular for a fixed nonzero estrangement increment. A reset pulse is not covered by this smooth calculation.
''')
code('''Dt=lambda f: a*s.diff(f,phi)
chain=a**2*s.diff(D,phi,2)+a*s.diff(a,phi)*s.diff(D,phi)
zero('QSTF second derivative',Dt(Dt(D))-chain)
# Explicit increasing phi(t)=exp(t), a(phi)=phi, actual Gaussian KL D=phi^2/2.
explicit=s.exp(t)
DGphi=phi**2/2
zero('QSTF explicit path',s.diff(DGphi.subs(phi,explicit),t,2)-(phi**2*s.diff(DGphi,phi,2)+phi*s.diff(DGphi,phi)).subs(phi,explicit))
counter('D03 omitted drift term on monotone path', (phi*s.diff(DGphi,phi)).subs(phi,2))
f=lambda x: 0.5*np.exp(2*x)
for dt in [1e-2,1e-3,1e-4]:
    tt=0.3
    fd=(f(tt+dt)-2*f(tt)+f(tt-dt))/dt**2
    exact=float(s.diff(s.exp(2*t)/2,t,2).subs(t,tt))
    print('time second difference',dt,fd,'absolute error',abs(fd-exact))
    assert abs(fd-exact)<1e-3
A,delta=s.symbols('A delta', positive=True)
assert s.limit(delta/A,A,0,dir='+')==s.oo
checks.append(('zero-rate time interval diverges', 'verified limit'))
''')
md(r'''## 3. Foundry derivation — §6.3, p. 15: failing algebraic step

The text identifies \(\Pi_O=D''\) and \(E=a\), obtains the first term \(-E^2\Pi_O\), then concludes \(-\Pi_O/E\) after dropping the drift term. At \(D'=0\), the difference is
\[
(-E^2\Pi_O)-(-\Pi_O/E)=\Pi_O(1-E^3)/E.
\]
For positive dimensionless \(E\) and nonzero \(\Pi_O\), equality holds only at \(E=1\), not for general expansion. If units have not been normalized, even that comparison needs a reference scale. With \(E=\beta a\), the actual stationary result is \(-E^2\Pi_O/\beta^2\), not an inverse power.

Counterexample at an actual KL minimum: \(D=(\phi-1)^2/2\), constant \(a=2\), evaluated at \(\phi=1\). The drift term is exactly zero; the actual lapse is \(-4\), versus claimed \(-1/2\). The factor mismatch is eight. This isolates the error from the term-dropping issue.
''')
code('''E,Pi=s.symbols('E Pi', positive=True)
g_stationary=-E**2*Pi
g_claim=-Pi/E
counter('D02 Foundry residual',g_stationary-g_claim)
D0=(phi-1)**2/2
actual=(-4*s.diff(D0,phi,2)).subs(phi,1)
claimed=(-s.diff(D0,phi,2)/2).subs(phi,1)
assert actual==-4 and claimed==-s.Rational(1,2)
counter('D02 Gaussian KL minimum counterexample',actual-claimed)
print('stationary actual / claimed for Pi=1')
for ev in [0.1,0.5,1,2,10]:
    print(ev,float(g_stationary.subs({E:ev,Pi:1})),float(g_claim.subs({E:ev,Pi:1})))
assert s.limit(g_stationary,E,0,dir='+')==0
assert s.limit(g_claim,E,0,dir='+')==-s.oo
checks.append(('Foundry zero-expansion limits disagree', 'verified discrepancy limit'))
zero('general beta stationary result',-(E/b)**2*Pi+E**2*Pi/b**2)
''')
md(r'''## 4. Appendix A proof — A.1–A.3, pp. 47–48: conditional, not automatic

The appendix uses a different interaction coordinate, \(\Pi_O=D_{\xi\xi}\), and assumes
\[
\dot\xi\propto E^{-1/2}.
\]
Writing the missing proportionality constant as \(k\), its metric pullback gives \(k^2\Pi_O/E\); a separately imposed temporal minus sign gives \(-k^2\Pi_O/E\). To obtain the displayed identity one must set \(k^2=1\) in a specified normalization. Neither monotonicity nor \(E=\beta a\) implies that map. In fact it requires
\[
\frac{d\xi}{d\phi}=\frac{k}{\sqrt\beta\,a^{3/2}}.
\]
If \(\xi=\phi\), this forces \(\beta a^3=k^2\), i.e. a constant rate. If \(\xi\ne\phi\), the two capacities \(D_{\xi\xi}\) and \(D_{\phi\phi}\) cannot be identified without their transformation law.

Taking a second time derivative of a scalar divergence instead of pulling back a metric also produces \(D_\xi\ddot\xi\). The appendix can be made a valid **conditional construction** by specifying which interpretation it uses and declaring the map and Lorentzian structure as assumptions.
''')
code('''k=s.symbols('k', nonzero=True, real=True)
xiphi=k/(s.sqrt(b)*a**s.Rational(3,2))
zero('Appendix map sufficiency', (xiphi*a)**2-k**2/(b*a))
zero('Appendix proportionality factor',-Pi*(k/s.sqrt(E))**2+k**2*Pi/E)
counter('D05 proportionality constant retained',(-k**2*Pi/E+Pi/E).subs({k:2,E:2,Pi:1}))
# xi=phi and rate=2 is monotone yet violates the map when b=k=1.
counter('D05 monotonicity is insufficient',s.Integer(2)-1/s.sqrt(2))
# A.7: even linear reparameterization of the quiet scalar changes E if beta is held fixed.
q=s.symbols('q',positive=True)
counter('D06 phi rescaling with fixed beta',-Pi/(q*E)+Pi/E)
print('A.7 invariance can require transformation of beta and capacity; none is specified.')
''')
md(r'''## 5. Nearby result: necessary and sufficient compatibility with full drift

**Conditional proposition (extension, not in the paper).** Work on a smooth interval with dimensionless \(E=a>0\), \(D\in C^2\), \(E\in C^1\). The full QSTF lapse equals \(-D''/E\) if and only if
\[
(E^3-1)D''+E^2E'D'=0.
\]
**Proof.** Subtract \(-D''/E\) from \(-E^2D''-EE'D'\) and multiply by \(-E\); this gives exactly the displayed residual. Multiplication by a nonzero number is reversible. At a point where \(D'=0\), nonzero curvature requires \(E=1\). If \(E\) is a constant other than one, compatibility forces \(D''=0\).

On a branch \(E>1\), a nontrivial local solution is
\[
D'=C(E^3-1)^{-1/3},
\]
obtained by setting \(y=D'\), dividing the ODE by \((E^3-1)y\), and integrating \(d\log y=-\tfrac13d\log(E^3-1)\). The case \(y=0\) is separately valid. The corresponding real branch below one uses \(|E^3-1|\). These local scalar solutions need not be KL divergences of a specified statistical family. This rescues a restricted compatibility class, not the claimed general identity.
''')
code('''Ef=s.Function('E')(phi)
res=(-Ef**2*s.diff(D,phi,2)-Ef*s.diff(Ef,phi)*s.diff(D,phi)+s.diff(D,phi,2)/Ef)
ode=(Ef**3-1)*s.diff(D,phi,2)+Ef**2*s.diff(Ef,phi)*s.diff(D,phi)
zero('compatibility iff residual identity',-Ef*res-ode)
C=s.symbols('C',real=True)
# Explicit nearby variable expansion, E=phi+2 > 1 on phi>0.
Ev=phi+2
y=C*(Ev**3-1)**(-s.Rational(1,3))
zero('nonconstant compatible branch', (Ev**3-1)*s.diff(y,phi)+Ev**2*s.diff(Ev,phi)*y)
for p in [0.1,1.,3.]:
    yy=float(y.subs({phi:p,C:1}))
    yp=float(s.diff(y,phi).subs({phi:p,C:1}))
    lhs=-(p+2)**2*yp-(p+2)*yy
    rhs=-yp/(p+2)
    assert np.isclose(lhs,rhs,atol=1e-12)
    print('compatible extension',p,lhs,rhs)
''')
md(r'''## 6. Potential sign and circular geodesics — §§4.4, 7.2, pp. 11, 16

Transcription: \(A=\Pi_O/E=-g_{00}\), \(\Phi_{\rm paper}=(1-A)/2\), \(v^2=r\Phi'_{\rm paper}\).
The substitution is algebraically valid, but the potential sign is opposite to that obtained from a static Lorentzian metric with this \(g_{00}\).

For the nearby static spherical line element
\[
ds^2=-A(r)dt^2+B(r)dr^2+r^2d\Omega^2,
\]
the Christoffel terms are \(\Gamma^r_{tt}=A'/(2B)\), \(\Gamma^r_{\varphi\varphi}=-r/B\). The radial circular-geodesic equation gives \(\Omega^2=A'/(2r)\). Thus \(v_{\rm coord}^2=rA'/2\), while the local static observer measures \(v_{\rm local}^2=rA'/(2A)\). In the weak field \(A=1+2\Phi_N/c^2\), so \(\Phi_N=c^2(A-1)/2=-c^2\Phi_{\rm paper}\). The paper's rotation law chooses the opposite sign from this metric-derived force.

Schwarzschild limiting test: \(A=1-2m/r\) yields \(\Phi_{\rm paper}=+m/r\) and \(v_{\rm paper}^2=-m/r\); the metric gives \(+m/r\). This is a sign discrepancy, not a numeric fit issue. Redefining the potential with a minus sign would also require changing the force and Jeans conventions, not just the name of the potential.
''')
code('''Af=s.Function('A')(r); Bf=s.Function('B')(r)
th,az,tt=s.symbols('theta azimuth time', real=True)
coords=(tt,r,th,az)
g=s.diag(-Af,Bf,r**2,r**2*s.sin(th)**2); gi=g.inv()
def Gamma(i,j,k):
    return s.simplify(sum(gi[i,l]*(s.diff(g[l,k],coords[j])+s.diff(g[l,j],coords[k])-s.diff(g[j,k],coords[l]))/2 for l in range(4)))
Gtt=Gamma(1,0,0); Gpp=Gamma(1,3,3).subs(th,s.pi/2)
zero('radial time Christoffel',Gtt-s.diff(Af,r)/(2*Bf))
zero('radial azimuth Christoffel',Gpp+r/Bf)
omega2=s.simplify(-Gtt/Gpp)
zero('circular geodesic frequency',omega2-s.diff(Af,r)/(2*r))
zero('paper velocity opposite metric',r*s.diff((1-Af)/2,r)+r**2*omega2)
m=s.symbols('m',positive=True)
AS=1-2*m/r
vp=s.simplify(r*s.diff((1-AS)/2,r))
assert vp==-m/r
counter('D07 Schwarzschild circular-velocity sign',vp-m/r)
print('r=10m, m=1: paper v^2 =',float(vp.subs({m:1,r:10})), 'metric v_coord^2 = 0.1')
''')
md(r'''## 7. Hybrid law derivative — §§7.2–7.5, pp. 16–17

Transcription (hybrid exponent renamed \(h\)):
\[
\Pi=P_0(M_b/M_0)^h[1+(r/r_c)^\gamma]^{-\delta},\quad
E=E_0[1+(r/r_s)^\eta]^\zeta a(r)^\lambda.
\]
No explicit radial \(a(r)\) is supplied; it must be treated as a free input, not silently set to one. Differentiate with \(R=\Pi/E\):
\[
L\equiv\frac{d\log R}{d\log r}
=h\frac{rM_b'}{M_b}
-\gamma\delta\frac{x}{1+x}
-\eta\zeta\frac{y}{1+y}
-\lambda\frac{ra'}{a},\quad
x=(r/r_c)^\gamma,\;y=(r/r_s)^\eta.
\]
The paper's own velocity prescription therefore implies \(v^2=-RL/2\). Positivity requires \(L\le0\) for positive \(R\). This derivative is checked exactly and against independent finite differences for an explicitly labeled test profile, not a reconstruction of the reported fit.
''')
code('''P0,E0,M0,rc,rs=s.symbols('P0 E0 M0 rc rs', positive=True)
h,ga,de,eta,ze,lam=s.symbols('h gamma delta eta zeta lambda',real=True)
M=s.Function('M', positive=True)(r); ar=s.Function('rate', positive=True)(r)
x=(r/rc)**ga; y=(r/rs)**eta
Pc=P0*(M/M0)**h*(1+x)**(-de)
Ec=E0*(1+y)**ze*ar**lam
R=Pc/Ec
L=h*r*s.diff(M,r)/M-ga*de*x/(1+x)-eta*ze*y/(1+y)-lam*r*s.diff(ar,r)/ar
zero('hybrid logarithmic derivative',r*s.diff(R,r)/R-L)
zero('hybrid paper velocity',r*s.diff((1-R)/2,r)+R*L/2)
# Finite-mass Plummer input, rate=1, illustrative h=1/2, all shape exponents=1.
params={P0:1,E0:2,M0:1,rc:2,rs:3,h:s.Rational(1,2),ga:1,de:1,eta:1,ze:1,lam:0}
Rtest=s.simplify(R.subs(params).subs(M,r**3/(r**2+1)**s.Rational(3,2)))
vtest=s.simplify(-r*s.diff(Rtest,r)/2)
fr=s.lambdify(r,Rtest,'numpy'); fv=s.lambdify(r,vtest,'numpy')
for rr in [0.1,1.,5.,20.]:
    dr=rr*1e-5
    fd=-rr/2*(fr(rr+dr)-fr(rr-dr))/(2*dr)
    assert np.isclose(fd,fv(rr),rtol=1e-7,atol=1e-10)
    print('hybrid r, analytic v^2, finite difference:',rr,fv(rr),fd)
''')
md(r'''## 8. Limits and flat-curve claim — §7.4–7.5, p. 17; A.5, p. 48

The stated outer powers assume \(r\gg r_c,r_s\), a saturated baryonic mass and constant rate. More generally, for \(M_b\sim r^m\), \(a\sim r^q\),
\[
R\sim Cr^{-p},\qquad p=\gamma\delta+\eta\zeta+\lambda q-hm,\qquad
v^2_{\rm paper}\sim\frac{pC}{2}r^{-p}.
\]
Thus \(p=2\) gives \(v\sim r^{-1}\), not a nonzero flat curve. At \(p=0\), the leading pure power gives zero velocity. A constant potential is not a flat rotation curve. A positive constant \(v_0^2\) instead integrates to \(R=C-2v_0^2\log(r/r_0)\), under the paper's convention; this cannot remain positive for arbitrarily large radius.

**Nearby no-go statement and proof.** If \(R>0\) for all sufficiently large radii, \(R\in C^1\), and \(-rR'/2\to v_0^2>0\), then eventually \(-rR'/2\ge v_0^2/2\). Integrating yields \(R(r)\le R(r_0)-v_0^2\log(r/r_0)\), which eventually becomes negative, a contradiction. Thus global positive ratio plus the paper's rotation prescription cannot give an asymptotically nonzero flat speed. A finite-radius approximate plateau is not excluded.

At a regular Plummer center, \(M_b\sim r^3\), with positive \(h\) and constant rate, \(R\sim Cr^{3h}\); the paper's velocity is negative to leading order. A changing rate or specified correction terms could alter this, but the displayed model alone does not guarantee physical central rotation curves.

Also, \(r\ll r_c\) alone does not imply \(E\simeq E_0\); one also needs \(r\ll r_s\) and \(a^\lambda\simeq1\). Finally \(E\to\infty\) at fixed capacity gives \(g_{00}\to0^-\), not Minkowski's \(-1\). With a fixed nonsingular spatial block the metric determinant tends to zero, not to the flat spacetime determinant. The full curvature cannot be inferred from \(g_{00}\) alone.
''')
code('''p,Cp=s.symbols('p C_p',positive=True)
Rp=Cp*r**(-p)
vp2=s.simplify(-r*s.diff(Rp,r)/2)
zero('power-law speed',vp2-p*Cp*r**(-p)/2)
zero('p=2 declines as r^-2 in speed squared',vp2.subs(p,2)-Cp/r**2)
assert s.limit(vp2,r,s.oo)==0
print('p=2: v(1), v(10), v(100) =', [1.,0.1,0.01])
checks.append(('p=2 nonflat limit', 'verified discrepancy limit'))
v0,r0,C0=s.symbols('v0 r0 C0',positive=True)
Rflat=C0-2*v0**2*s.log(r/r0)
zero('finite-window flat-speed extension',-r*s.diff(Rflat,r)/2-v0**2)
assert s.limit(Rflat,r,s.oo)==-s.oo
hpos=s.symbols('h_positive',positive=True)
vc2=s.simplify(-r*s.diff(Cp*r**(3*hpos),r)/2)
zero('regular-center leading velocity',vc2+3*hpos*Cp*r**(3*hpos)/2)
assert vc2.is_negative
# Exact illustrative full hybrid has the same center obstruction.
assert float(vtest.subs(r,s.Rational(1,100)))<0
print('central example v^2 at r=.01:',float(vtest.subs(r,s.Rational(1,100))))
assert s.limit(-Pi/E,E,s.oo)==0
assert s.limit((1-Pi/E)/2,E,s.oo)==s.Rational(1,2)
zero('unity ratio metric normalization',(-Pi/E).subs(Pi,E)+1)
print('At Pi/E=1: g00=-1 and paper potential=0; no singularity in this algebra.')
''')
md(r'''## 9. Draco/Plummer and Jeans checks — §§9.1–9.2, p. 21

Transcription:
\[
\rho_\star=\rho_0(1+r^2/a_P^2)^{-5/2},\quad
M_b=M_\star r^3/(r^2+a_P^2)^{3/2},
\]
\[
(\rho\sigma_r^2)'+2\beta_J\rho\sigma_r^2/r=-\rho\Phi',\quad
\sigma_{los}^2=\frac2\Sigma\int_R^\infty\frac{\rho\sigma_r^2 r}{\sqrt{r^2-R^2}}dr
\quad(\beta_J=0).
\]
The density and mass agree if \(\rho_0=3M_\star/(4\pi a_P^3)\). The quoted line-of-sight formula is correct under the stated isotropy assumption. With anisotropy the integrand needs \(1-\beta_J(r)R^2/r^2\); this is an extension, not an error in the isotropic formula.

**Nearby solvable check, not the paper's fit:** take the self-consistent Newtonian Plummer potential \(\Phi=-GM/\sqrt{r^2+a_P^2}\), impose \(\rho\sigma_r^2\to0\) at infinity, and solve
\[
\sigma_r^2=GM/[6\sqrt{r^2+a_P^2}],\quad
\Sigma(R)=Ma_P^2/[\pi(R^2+a_P^2)^2],\quad
\sigma_{los}^2=3\pi GM/[64\sqrt{R^2+a_P^2}].
\]
The residual is verified symbolically; independent quadrature checks the radial Jeans solution and projected observable, including the center and far field. No claim is made that these Newtonian test values reproduce Draco data.
''')
code('''GM,Ms,ap,RR,z=s.symbols('G M_star a_Plummer R z',positive=True)
rho=3*Ms/(4*s.pi*ap**3)*(1+r**2/ap**2)**(-s.Rational(5,2))
Mass=Ms*r**3/(r**2+ap**2)**s.Rational(3,2)
zero('Plummer mass-density consistency',s.diff(Mass,r)-4*s.pi*r**2*rho)
assert s.limit(Mass,r,0)==0 and s.limit(Mass,r,s.oo)==Ms
pot=-GM*Ms/s.sqrt(r**2+ap**2)
sigr=GM*Ms/(6*s.sqrt(r**2+ap**2))
zero('isotropic Jeans Plummer solution',s.diff(rho*sigr,r)+rho*s.diff(pot,r))
assert s.limit(rho*sigr,r,s.oo)==0
Sigma=Ms*ap**2/(s.pi*(RR**2+ap**2)**2)
siglos=3*s.pi*GM*Ms/(64*s.sqrt(RR**2+ap**2))
numrho=s.lambdify(r,rho.subs({GM:1,Ms:1,ap:1}),'numpy')
numsig=s.lambdify(r,sigr.subs({GM:1,Ms:1,ap:1}),'numpy')
for Rv in [0.,0.1,1.,10.]:
    # line-of-sight coordinate removes the Abel endpoint singularity
    den=2*quad(lambda zz:numrho(np.hypot(Rv,zz)),0,np.inf,epsabs=1e-12)[0]
    numer=2*quad(lambda zz:numrho(np.hypot(Rv,zz))*numsig(np.hypot(Rv,zz)),0,np.inf,epsabs=1e-12)[0]
    expected=float(siglos.subs({GM:1,Ms:1,ap:1,RR:Rv}))
    assert np.isclose(den,float(Sigma.subs({Ms:1,ap:1,RR:Rv})),rtol=1e-8)
    assert np.isclose(numer/den,expected,rtol=1e-8)
    print('R, projected sigma^2, exact:',Rv,numer/den,expected)
for rv in [0.1,1.,10.]:
    qval=quad(lambda x:numrho(x)*x/(1+x*x)**1.5,rv,np.inf,epsabs=1e-12)[0]/numrho(rv)
    assert np.isclose(qval,numsig(rv),rtol=1e-8)
checks.append(('Plummer radial and projected independent quadrature', 'verified numerical examples'))
''')
md(r'''## 10. Identifiability, chi-square and sensitivity — §§8–11, pp. 19–26; Appendix B, p. 50

The chi-square definition is conventional for independent Gaussian residuals, and \(214.73+147.81=362.54\) is correct. This arithmetic does not verify fits, independence, error models or goodness-of-fit. The original record contains only this PDF. Appendix B names 14 parameters but supplies no numerical fitted vector, only five prior intervals; the three correction terms are not defined as functions in the forward model. No observational numeric data table, fit curve or stress-test sample is present in this PDF (the two figures are conceptual diagrams). The prose points to earlier DOI-linked work; this audit does not assert that those other deposits lack data or code, and does not reproduce them.

For the **displayed uncorrected model**, only \((P_0/E_0)M_0^{-h}\) enters the amplitude. Hence simultaneous scaling \((P_0,E_0)\mapsto(kP_0,kE_0)\) leaves all ratio-based predictions unchanged. Also \((M_0,P_0)\mapsto(qM_0,q^hP_0)\) leaves the model unchanged. If rate is a fixed constant, \(\lambda\) also enters only the amplitude (and disappears entirely when rate=1). Undefined corrections could break some of these degeneracies; no such mechanism is shown. Thus a claim of no degeneracies is not supported by the written forward model.

First derivatives \(S_i=\partial_i\chi^2\) vanish at an interior differentiable optimum, even for a sharply curved minimum. They are unit-dependent and alone cannot measure local stability. A Hessian or dimensionless finite perturbations away from the optimum are required. A left-tail optimum by itself gives no lower bound on the volume of successful parameters; actual samples, priors and a volume measure are needed.
''')
code('''zero('reported chi-square addition',s.Rational('214.73')+s.Rational('147.81')-s.Rational('362.54'))
scale,qs=s.symbols('scale qscale',positive=True)
zero('amplitude exact scaling degeneracy',R.subs({P0:scale*P0,E0:scale*E0}, simultaneous=True)-R)
zero('mass normalization exact degeneracy',R.subs({M0:qs*M0,P0:qs**h*P0}, simultaneous=True)-R)
xpar,w=s.symbols('parameter width',positive=True)
loss=(xpar-1)**2/w**2
zero('gradient at optimum',s.diff(loss,xpar).subs(xpar,1))
zero('Hessian captures width',s.diff(loss,xpar,2)-2/w**2)
print('gradient is zero for every width; Hessian =',s.diff(loss,xpar,2))
# Uniform parameter in [-1,1], chi^2 = 1+(x/epsilon)^2.
# Minimum always far left, yet fraction chi^2<2 is epsilon for 0<epsilon<1.
eps=s.symbols('epsilon',positive=True)
zero('left-tail narrow-basin example', ((eps-(-eps))/2)-eps)
print('left-tail optimum with arbitrarily small successful fraction epsilon')
''')
md(r'''## 11. Threshold claims and units — §§13.4, 13.7, 14.8, 15.4, pp. 31–37

For positive \(E\), the condition \(\Pi/E>1\) is algebraically equivalent to \(\Pi>E\), and the substitutions \(\Pi=P_0 f\), \(E=E_0g\) give \(P_0f>E_0g\). These are valid rewritings of an assumed threshold, not derivations of superconductivity, scattering transitions or resistance. At \(\Pi/E=1\), the displayed lapse is simply \(-1\) and potential zero. No singularity or bifurcation follows from these two expressions alone; a constitutive/dynamical model is needed.

Units are not fixed sufficiently in the paper to test all dimensional assignments. A dimensionless KL divergence differentiated twice with respect to a dimensional interaction coordinate gives capacity units \([\xi]^{-2}\); the ratio in a dimensionless \(g_{00}\) requires matching units in \(E\). Likewise \(r\,d\Phi/dr\) is a dimensionless speed squared when \(\Phi=(1-A)/2\); conversion to km/s requires restoring \(c^2\) (or another explicitly justified velocity scale). The notebook uses declared natural units, not an inferred fit normalization.
''')
code('''fgeom,gtherm=s.symbols('f_geom g_therm',positive=True)
zero('threshold substitution',P0*fgeom/(E0*gtherm)-1-(P0*fgeom-E0*gtherm)/(E0*gtherm))
checks.append(('threshold equivalence requires positive expansion', 'verified conditional algebra'))
print('All assertions completed:',len(checks))
from collections import Counter
print(dict(Counter(status for _,status in checks)))
display(checks)
''')
md('''## Audit boundary

A passed assertion verifies only its stated mathematical relation under its stated assumptions. Counterexamples refute a general implication but do not assess unpublished implementations or later revisions. Numerical tests are spot checks, not proofs. The compatibility ODE and flat-curve no-go argument are nearby conditional extensions with explicit analytic proofs and SymPy checks, not proof-assistant proofs. See `discrepancies.md` for source-anchored findings and proposed corrections.
''')
nb.cells=cells
nb.metadata={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python','version':'3'}}
p=out/'equation_audit.ipynb'
nbf.write(nb,p)
NotebookClient(nb,timeout=180,kernel_name='python3',resources={'metadata':{'path':str(out)}}).execute()
nbf.write(nb,p)
print('Executed',p)
# Extract concise evidence to accompany markdown report generation.
outputs=[]
for cell in nb.cells:
    if cell.cell_type=='code':
        for o in cell.outputs:
            if o.output_type=='stream': outputs.append(o.text)
(out/'execution_log.txt').write_text('\n'.join(outputs))
j=requests.get('https://zenodo.org/api/records/19531294').json()
provenance={'requested_concept_doi':'10.5281/zenodo.19531293','audited_version_doi':'10.5281/zenodo.19531294','record_url':'https://zenodo.org/records/19531294','title':j['metadata']['title'],'publication_date':j['metadata']['publication_date'],'file':j['files'][0],'local_sha256':hashlib.sha256((out/'source-paper.pdf').read_bytes()).hexdigest(),'scope':'Original title-matching version only, not Part II or Part III.','formal_verification':'No installed Lean/lake/Coq/Isabelle found; nearby conditional extensions proved in prose and SymPy checked, not proof-assistant certified.'}
(out/'provenance.json').write_text(json.dumps(provenance,indent=2))
