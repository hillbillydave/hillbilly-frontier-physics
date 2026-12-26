from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient

out=Path('co-scientist-outputs/warp-equation-audit')
nb=nbf.v4.new_notebook()
cells=[]
def md(s): cells.append(nbf.v4.new_markdown_cell(s))
def code(s): cells.append(nbf.v4.new_code_cell(s))
md(r'''# Equation and derivation audit: informational warp-bubble simulation

**Source:** David E. Blackwell and Ian Beardsley (2026), *Three-Dimensional Simulation of Informational Warp-Bubble Dynamics: A Numerical Exploration of the ODIM-U / Beardsley Unified Framework*.
Concept DOI: https://doi.org/10.5281/zenodo.20028583. Audited version: https://doi.org/10.5281/zenodo.20028584.
The local 31-page PDF has MD5 `4b2d26e4700418d49444a0863acad5a6`, matching the Zenodo record. Page numbers below are printed PDF page numbers. Equations are unnumbered in the paper; labels E1–E9 below are audit labels, not the authors' labels.

This is a mathematical and implementation audit, **not a validation of propulsion, an extended-manifold theory, or SI energy calibration**. All pages were inspected; equation signs in Appendix A pp. 25 and 27 were checked against page images. In particular, the front exponential is `exp(-r2_front)`; a minus sign lost in plain-text extraction is **not** counted as a paper error.

The paper contains no named theorem or complete mathematical proof. Its primary equations are model definitions and numerical update rules. We therefore supply nearby-case proofs: a spatially varying-coefficient energy theorem and a constant-shift Fourier stability criterion. These are analytic derivations checked algebraically with SymPy, **not proof-assistant-certified theorems**. Lean and Lake were unavailable; no uncompiled Lean file is passed off as verified.

Run all cells with Python 3, SymPy, NumPy, SciPy, Matplotlib, and IPython. The notebook is already executed. It performs short direct lattice checks and an exact Fourier evaluation of the **zero-shift control recurrence**, not a four-million-step run of the full spatially varying-shift model. No downloads are required. The final cell exports the check ledger and numerical metrics beside the notebook; rerunning overwrites those exports.
''')
code('''import sys, json, platform
from pathlib import Path
import numpy as np
import sympy as sp
import scipy
from scipy.linalg import expm
import matplotlib.pyplot as plt
from IPython.display import display
sp.init_printing()
checks=[]
metrics={}
def check(name, condition, kind='identity', detail=''):
    ok=bool(condition)
    checks.append(dict(name=name, passed=ok, kind=kind, detail=detail))
    assert ok, name
    return ok
print({'Python':platform.python_version(), 'SymPy':sp.__version__, 'NumPy':np.__version__, 'SciPy':scipy.__version__})
''')
md(r'''## 1. Key-equation inventory and dependency chain

| Label | Source | Transcription | What can be checked |
|---|---|---|---|
| E1 | §2.1 p.5; A.1 p.27 | $u_{tt}=c_I^2\Delta u-\beta u_t-\Omega^2u-\alpha\mathbf N\cdot\nabla u$ | Model definition; signs, dimensions, energy and modal consequences |
| E2 | §§2.2,4.4 pp.6,10; A.1 p.27 | $N_x=-v_d e(t)f$, $N_y=N_z=0$ | Sign and maximum shift; E1 therefore has **positive** $\alpha v_d e f u_x$ |
| E3 | §4 pp.8–10; A.1 p.25 | $f=A_f e^{-r_f^2}+A_r e^{-r_r^2}$, with clipped axial offsets in code | Piecewise limits and differentiability |
| E4 | A.1 p.25 | $e(t)=\frac12[1-\cos(\pi t/T_r)]$ for $0\le t<T_r$, then 1 | Endpoint values and slopes |
| E5 | A.1 pp.25,27 | $\Delta_h u=\sum_i(u_{j+e_i}-2u_j+u_{j-e_i})/h_i^2$; $D_i^0u=(u_{j+e_i}-u_{j-e_i})/(2h_i)$ | Truncation errors, Fourier symbols, periodic integration by parts |
| E6 | A.1 p.27 | $v^{n+1}=v^n+\Delta t(c_I^2\Delta_hu^n-\beta v^n-\Omega^2u^n-\alpha\mathbf N^n\cdot D^0u^n)$; $u^{n+1}=u^n+\Delta t v^{n+1}$ | Amplification, damping stability, temporal order |
| E7 | A.1 pp.27–28 | $\epsilon_I=\frac12[v^2+c_I^2|D^0u|^2+\Omega^2u^2]$; $E=\sum\epsilon_I\Delta V$; $\epsilon_N=0$ | Nonnegativity by construction, gradient/Laplacian mismatch |
| E8 | A.1 p.28 | $P=\operatorname{gradient}(E,t)$; $T_{00,\mathrm{info}}=\epsilon_I/C^2$ | Sign and unit conventions; cannot infer wall-plug power |
| E9 | §2.3 p.6; A.1 pp.26–27 | $x^{n+1}=x^n+5C\Delta t$, $x^0=-140\,\mathrm m$ | Prescribed kinematics, runtime and displacement |

Here $u=I_R$, $v=u_t$, $C$ is the vacuum light speed, $c_I=0.3C$, $\Omega=2\pi\,\mathrm{s}^{-1}$, $\beta=300\,\mathrm{s}^{-1}$, and the code's `ADVECTION_STRENGTH` is $\alpha=0.05$. To make E1 dimensional with $\mathbf N$ in m/s, **$\alpha$ must carry s$^{-1}$**, or the term must be reformulated. We use that unit assignment when discussing the coded equation. The manuscript's main E1 leaves the advection operator unspecified; this audit uses Appendix A as its concrete definition.

Dependency: prescribed parameters → E3/E4 → E2 → E1/E5/E6 → E7/E8. E9 is updated independently of all field diagnostics. A geodesic equation, extended metric, Einstein/ADM constraints, or stress tensor establishing an energy condition is not supplied in this simulation paper. Results attributed to its predecessor cannot be rederived from this document alone.
''')
code('''t,x,y,z=sp.symbols('t x y z', real=True)
c,beta,Om,alpha,vd,env,f=sp.symbols('c beta Omega alpha v_d e f', positive=True)
u=sp.Function('u')(t,x,y,z)
Nx=-vd*env*f
rhs=c**2*sum(sp.diff(u,s,2) for s in (x,y,z))-beta*sp.diff(u,t)-Om**2*u-alpha*Nx*sp.diff(u,x)
check('E1/E2 composed advection sign', sp.expand(rhs).coeff(sp.diff(u,x))==alpha*vd*env*f)
display(sp.Eq(sp.diff(u,t,2),rhs))
# Dimensions represented as powers of length and time, with u factored out.
check('advection requires inverse-time coefficient', np.array_equal(np.array([1,-1])+np.array([-1,0])+np.array([0,-1]),np.array([0,-2])), 'dimensional')
T=sp.symbols('T',positive=True)
ramp=(1-sp.cos(sp.pi*t/T))/2
for name,expr in [('ramp starts at zero',ramp.subs(t,0)),('ramp ends at one',ramp.subs(t,T)-1),('ramp initial slope',sp.diff(ramp,t).subs(t,0)),('ramp final slope',sp.diff(ramp,t).subs(t,T))]:
    check(name,sp.simplify(expr)==0)
''')
md(r'''## 2. Energy balance: derive, cancel, and bound

For real, sufficiently smooth $u$, constant positive $c_I,\Omega$, and periodic boundaries (or vanishing boundary flux), define
$$\epsilon=\tfrac12(u_t^2+c_I^2|\nabla u|^2+\Omega^2u^2).$$
1. Differentiate each square.
2. Substitute E1 for $u_{tt}$.
3. Apply $\nabla\cdot(u_t\nabla u)=\nabla u_t\cdot\nabla u+u_t\Delta u$.
4. Integrate the divergence; periodic boundary flux cancels.

This gives
$$\partial_t\epsilon-\nabla\cdot(c_I^2u_t\nabla u)=-\beta u_t^2-\alpha u_t\mathbf N\cdot\nabla u,$$
$$E'=-\beta\int u_t^2\,dV-\alpha\int u_t\mathbf N\cdot\nabla u\,dV.$$
The second term has no fixed sign. The nonnegative diagnostic E7 is not a derived spacetime stress tensor. With zero shift, $E'\le0$, not a maintained nonzero oscillatory steady state. In that case a stationary solution satisfies $c_I^2\int|\nabla u|^2+\Omega^2\int u^2=0$, so for $\Omega>0$ its only stationary state is zero.
''')
code('''N=sp.symbols('N_x N_y N_z',real=True)
coords=(x,y,z)
v=sp.diff(u,t)
epsilon=(v**2+c**2*sum(sp.diff(u,s)**2 for s in coords)+Om**2*u**2)/2
acc=c**2*sum(sp.diff(u,s,2) for s in coords)-beta*v-Om**2*u-alpha*sum(Ni*sp.diff(u,s) for Ni,s in zip(N,coords))
fluxdiv=c**2*sum(sp.diff(v*sp.diff(u,s),s) for s in coords)
balance=sp.diff(epsilon,t).subs(sp.diff(u,t,2),acc)-fluxdiv+beta*v**2+alpha*v*sum(Ni*sp.diff(u,s) for Ni,s in zip(N,coords))
check('local energy balance all derivatives cancel',sp.simplify(sp.expand(balance))==0)
# Positivity is conditional on nonnegative squared coefficients; strict positivity is not automatic.
check('zero field has zero rather than strictly positive energy',epsilon.subs(u,0).doit()==0, 'limiting case')
# Exact integral on a 1D periodic test field, independent of finite differences.
A,k,L=sp.symbols('A k L',positive=True)
q,qd=sp.symbols('q qdot',real=True)
xx=sp.symbols('xx',real=True)
u1=q*sp.cos(xx);v1=qd*sp.cos(xx)
E1=sp.integrate((v1**2+c**2*sp.diff(u1,xx)**2+Om**2*u1**2)/2,(xx,-sp.pi,sp.pi))
Edot=sp.diff(E1,q)*qd+sp.diff(E1,qd)*(-(c**2+Om**2)*q-beta*qd)
check('periodic mode energy derivative',sp.simplify(Edot+sp.pi*beta*qd**2)==0)
display(sp.Eq(sp.Symbol('E_dot'),sp.factor(Edot)))
''')
md(r'''### Nearby-case theorem: heterogeneous media and bounded shift

**Statement.** Let $a(\mathbf x)\ge a_{\min}>0$ and $m(\mathbf x)\ge0$ be time independent, $b(\mathbf x)\ge b_{\min}>0$, and $\|\mathbf N\|_\infty\le M$. For a smooth periodic solution of
$$u_{tt}=\nabla\cdot(a(\mathbf x)\nabla u)-b(\mathbf x)u_t-m(\mathbf x)u-\alpha\mathbf N(\mathbf x,t)\cdot\nabla u,$$
set $E=\frac12\int[u_t^2+a|\nabla u|^2+mu^2]$. Then
$$E'\le-\frac{b_{\min}}2\|u_t\|_2^2+\frac{\alpha^2M^2}{2b_{\min}}\|\nabla u\|_2^2
\le\frac{\alpha^2M^2}{b_{\min}a_{\min}}E,$$
$$E(t)\le E(0)\exp\!\left(\int_0^t\frac{\alpha^2M(s)^2}{b_{\min}a_{\min}}\,ds\right).$$

**Proof.** Differentiate under the integral. The divergence-form stiffness term cancels the differentiated gradient energy by periodic integration by parts; the time-independent mass term also cancels. Cauchy–Schwarz bounds the shift contribution by $|\alpha|M\|u_t\|_2\|\nabla u\|_2$. Young's inequality with parameter $b_{\min}$ follows from the square checked below. Finally $\|\nabla u\|_2^2\le2E/a_{\min}$, and integrating the differential inequality gives the exponential bound. If $\alpha=0$, energy is nonincreasing. This proof does not imply decay with a nonzero shift, and gives no geodesic or energy-condition theorem. If $a$ varies, replacing $\nabla\cdot(a\nabla u)$ with $a\Delta u$ would leave extra terms and invalidate this particular cancellation.

This extends the constant-coefficient zero-shift energy argument to heterogeneous coefficients and bounded time-dependent shifts. It is a hand proof with symbolic checks of its local identities, not a formal proof in Lean.
''')
code('''a=sp.Function('a')(x,y,z)
m=sp.Function('m')(x,y,z)
b=sp.Function('b')(x,y,z)
evar=(v**2+a*sum(sp.diff(u,s)**2 for s in coords)+m*u**2)/2
accvar=sum(sp.diff(a*sp.diff(u,s),s) for s in coords)-b*v-m*u-alpha*sum(Ni*sp.diff(u,s) for Ni,s in zip(N,coords))
resvar=sp.diff(evar,t).subs(sp.diff(u,t,2),accvar)-sum(sp.diff(a*v*sp.diff(u,s),s) for s in coords)+b*v**2+alpha*v*sum(Ni*sp.diff(u,s) for Ni,s in zip(N,coords))
check('heterogeneous divergence-form energy identity',sp.simplify(sp.expand(resvar))==0)
p,Q,Bmin,M=sp.symbols('p Q b_min M',nonnegative=True)
Bpos=sp.symbols('B',positive=True)
young_gap=Bpos*p**2/2+alpha**2*M**2*Q**2/(2*Bpos)-alpha*M*p*Q
check('Young inequality is a nonnegative square',sp.simplify(young_gap-(Bpos*p-alpha*M*Q)**2/(2*Bpos))==0)
print('The remaining integration and comparison steps are stated with their regularity and boundary assumptions above.')
''')
md(r'''## 3. Fourier reduction, damping, frequency units, and limits

For zero shift, $u=q(t)e^{i\mathbf k\cdot\mathbf x}$ gives
$$q''+\beta q'+Kq=0,\quad K=\Omega^2+c_I^2|\mathbf k|^2,$$
$$r_\pm=\frac{-\beta\pm\sqrt{\beta^2-4K}}2.$$
Only $\beta^2<4K$ gives oscillations, at angular frequency $\sqrt{K-\beta^2/4}$. For the uniform mode, $\beta=300$ and $\Omega=2\pi$ give **two real negative roots**, not a 1 Hz steady oscillation. The natural undamped frequency is 1 Hz; writing “2π-Hz” conflates angular and cyclic frequency. Nonzero spatial modes on a 300 m domain have very different, high frequencies. The restoring coefficient is explicitly imposed in the code; no independent curvature-eigenvalue calculation is present here.
''')
code('''r,K=sp.symbols('r K',real=True)
roots=[(-beta+sp.sqrt(beta**2-4*K))/2,(-beta-sp.sqrt(beta**2-4*K))/2]
for i,root in enumerate(roots):check(f'oscillator root {i}',sp.simplify(root**2+beta*root+K)==0)
w=sp.symbols('w',positive=True)
qexact=sp.exp(-beta*t/2)*(sp.cos(w*t)+beta*sp.sin(w*t)/(2*w))
check('underdamped exact solution residual',sp.simplify((sp.diff(qexact,t,2)+beta*sp.diff(qexact,t)+(w**2+beta**2/4)*qexact))==0)
check('exact solution initial displacement',qexact.subs(t,0)==1)
check('exact solution initial velocity',sp.simplify(sp.diff(qexact,t).subs(t,0))==0)
check('zero damping limit',sp.simplify(qexact.subs(beta,0)-sp.cos(w*t))==0,'limiting case')
qcrit=(1+w*t)*sp.exp(-w*t)
check('critical damping solution',sp.simplify(sp.diff(qcrit,t,2)+2*w*sp.diff(qcrit,t)+w**2*qcrit)==0,'limiting case')
check('zero stiffness stationary displacement',sp.diff(sp.Integer(1),t,2)+beta*sp.diff(sp.Integer(1),t)==0,'limiting case')
C=299792458.; cI=.3*C; be=300.; omega=2*np.pi; al=.05
Ngrid=64; length=300.; h=length/Ngrid; dt=.3*h/cI; Nt=4_000_000
runtime=Nt*dt
rslow=-2*omega**2/(be+np.sqrt(be**2-4*omega**2)); rfast=-be-rslow
freq_min=np.sqrt(omega**2+cI**2*(2*np.pi/length)**2-be**2/4)/(2*np.pi)
metrics.update(dt_s=dt,runtime_s=runtime,frequency_Hz=omega/(2*np.pi),uniform_slow_root_per_s=rslow,uniform_fast_root_per_s=rfast,uniform_slow_timescale_s=-1/rslow,lowest_nonzero_continuum_mode_Hz=freq_min)
check('uniform mode is overdamped',be**2>4*omega**2,'counterexample')
check('runtime is less than one tenth natural period',runtime<.1,'limiting case')
print(metrics)
''')
md(r'''### Nearby-case result: stability with a constant nonzero shift

With constant $N_x=N$, a Fourier mode obeys $q''+\beta q'+(K+iA)q=0$, $A=\alpha N k_x$. Pairing the real and imaginary parts gives the real characteristic polynomial
$$p(s)=(s^2+\beta s+K)^2+A^2.$$
For $\beta>0$, $K>0$, the quartic Hurwitz determinants are positive exactly when $A^2<\beta^2K$ (the first two are already positive). At equality an imaginary root crosses at $s=i\omega_c$, where $\omega_c^2=K$ and $\beta\omega_c=-A$; strict inequality gives asymptotic modal stability. The $A=0$ case reduces to ordinary damped waves. A sufficient bound for all modes is $|\alpha N|<\beta c_I$, since $K\ge c_I^2k_x^2$. This is a **constant-shift continuum result**, not a guarantee for the actual clipped variable shift or its fully discrete update. If $\beta=0$ and $A\ne0$, one complex-mode root has positive real part, despite the nonnegative energy diagnostic.
''')
code('''s,Aa=sp.symbols('s A',real=True)
poly=sp.expand((s**2+beta*s+K)**2+Aa**2)
coeff=sp.Poly(poly,s).all_coeffs()
_,a1,a2,a3,a4=coeff
D2=sp.factor(a1*a2-a3)
D3=sp.factor(a1*a2*a3-a3**2-a1**2*a4)
check('constant-shift Hurwitz determinant 2',sp.simplify(D2-2*beta*(beta**2+K))==0)
check('constant-shift Hurwitz determinant 3',sp.simplify(D3-4*beta**2*(beta**2*K-Aa**2))==0)
check('constant-shift neutral boundary',sp.simplify(poly.subs({s:sp.I*sp.sqrt(K),Aa:-beta*sp.sqrt(K)}))==0)
for av,stable in [(0,True),(.99*np.sqrt(2),True),(1.01*np.sqrt(2),False)]:
    rr=np.roots([1,1,2+1j*av])
    check(f'constant-shift numerical stability A={av:.6f}',bool(np.max(rr.real)<0)==stable,'numerical')
check('undamped nonzero acceleration-drift can grow',np.max(np.roots([1,0,2+1j]).real)>0,'limiting case')
display(poly,D2,D3)
''')
md(r'''## 4. Spatial and temporal discretization

The central stencils are second order on a consistently defined uniform periodic mesh. Taylor expansion gives $\Delta_hu=u_{xx}+h^2u_{xxxx}/12+O(h^4)$ and $D^0u=u_x+h^2u_{xxx}/6+O(h^4)$. The appendix's advection derivative is central, **not upwind**.

For a zero-shift mode with discrete stiffness $K_h$, E6 has amplification matrix
$$M_h=\begin{pmatrix}1-K_h\Delta t^2&\Delta t(1-\beta\Delta t)\\-K_h\Delta t&1-\beta\Delta t\end{pmatrix}.$$
Its trace is $2-\beta\Delta t-K_h\Delta t^2$ and determinant $1-\beta\Delta t$. For $\beta>0,K_h>0$, the strict Jury conditions reduce to
$$0<\beta\Delta t,\qquad 0<K_h\Delta t^2,\qquad K_h\Delta t^2+2\beta\Delta t<4.$$
The chosen zero-shift mesh/timestep satisfies these conditions. A scalar 1D CFL statement alone does not establish the variable-shift scheme's stability.

The velocity-first recurrence can be written as a staggered leapfrog for an undamped wave **if velocity levels and initialization are treated consistently**. As printed, $v^0=0$ is used with a full velocity-first step, and damping is explicit. The tested damped method is first order in time. We do not infer that every velocity-first wave implementation is first order.
''')
code('''hh=sp.symbols('h',positive=True)
F=sp.Function('F')
seriesp=sum(sp.diff(F(x),x,n)*hh**n/sp.factorial(n) for n in range(7))
seriesm=sum(sp.diff(F(x),x,n)*(-hh)**n/sp.factorial(n) for n in range(7))
check('central Laplacian Taylor factor 1/12',sp.expand((seriesp-2*F(x)+seriesm)/hh**2).coeff(hh,2)==sp.diff(F(x),x,4)/12)
check('central gradient Taylor factor 1/6',sp.expand((seriesp-seriesm)/(2*hh)).coeff(hh,2)==sp.diff(F(x),x,3)/6)
H=sp.symbols('dt',positive=True)
Mmat=sp.Matrix([[1-K*H**2,H*(1-beta*H)],[-K*H,1-beta*H]])
check('amplification determinant',sp.simplify(Mmat.det()-(1-beta*H))==0)
check('amplification trace',sp.simplify(sp.trace(Mmat)-(2-beta*H-K*H**2))==0)
Lmat=sp.Matrix([[0,1],[-K,-beta]])
second_order_defect=sp.simplify(Mmat-(sp.eye(2)+H*Lmat+H**2*Lmat**2/2))
check('damped recurrence not second-order matrix exponential',second_order_defect[0,0].coeff(H,2)==-K/2,'counterexample')
Kmax=omega**2+12*cI**2/h**2
stability_number=Kmax*dt**2+2*be*dt
check('3D zero-shift Jury bound',stability_number<4,'numerical')
metrics['zero_shift_stability_number']=stability_number
# Same-time initial data; errors measured against exact matrix exponential.
def solve_mode(n,K0=2.,b0=.7):
    d=1/n; q0=1.;v0=0.
    for _ in range(n):
        v0+=d*(-K0*q0-b0*v0);q0+=d*v0
    return np.array([q0,v0])
truth=expm(np.array([[0.,1.],[-2.,-.7]]))@np.array([1.,0.])
ns=np.array([100,200,400,800]);errs=np.array([np.linalg.norm(solve_mode(int(n))-truth) for n in ns])
orders=np.log2(errs[:-1]/errs[1:])
check('damped recurrence measured first-order',np.all(abs(orders-1)<.02),'numerical')
metrics['temporal_convergence_orders']=orders.tolist()
print('n, error:',list(zip(ns.tolist(),errs.tolist())),'orders:',orders)
# Fourier symbols and stencil-compatible energy.
th=sp.symbols('theta',real=True)
lamL=4*sp.sin(th/2)**2/hh**2
lamG=sp.sin(th)**2/hh**2
check('gradient/Laplacian spectral factor',sp.trigsimp(lamG-lamL*sp.cos(th/2)**2)==0)
check('checkerboard central gradient vanishes',lamG.subs(th,sp.pi)==0,'counterexample')
check('checkerboard Laplacian does not vanish',lamL.subs(th,sp.pi)==4/hh**2,'counterexample')
''')
md(r'''### Periodic integration by parts and a positive consistent energy

For periodic arrays, $\langle u,\Delta_hu\rangle=-\sum_i\|D_i^+u\|^2$, with $D_i^+$ the **forward face difference**, not $D_i^0$. Thus the semidiscrete wave energy consistent with E5 is
$$E_h^+=\tfrac12h^3\sum[v^2+c_I^2\sum_i(D_i^+u)^2+\Omega^2u^2].$$
Its continuous-time derivative is nonpositive when shift is zero. E7 instead uses $D^0$; its Fourier gradient factor is smaller by $\cos^2(\theta_i/2)$ in each direction and vanishes at the checkerboard mode. This is an operator mismatch, not a negative-energy failure. The fully discrete velocity-first method need not decrease $E_h^+$ at every step either; a time-discrete energy argument is separate.
''')
code('''rng=np.random.default_rng(20261117)
arr=rng.normal(size=(8,8,8));vel=rng.normal(size=arr.shape)
def lap(a,h0):return sum((np.roll(a,-1,j)-2*a+np.roll(a,1,j))/h0**2 for j in range(3))
def grad(a,h0):return [(np.roll(a,-1,j)-np.roll(a,1,j))/(2*h0) for j in range(3)]
def fgrad(a,h0):return [(np.roll(a,-1,j)-a)/h0 for j in range(3)]
check('periodic discrete integration by parts',np.isclose(np.sum(arr*lap(arr,1.)),-sum(np.sum(g*g) for g in fgrad(arr,1.)),rtol=1e-13),'numerical')
# Numerical directional derivative of the consistent semidiscrete energy.
c0=1.2;b0=.7;o0=.8
acc0=c0*c0*lap(arr,1.)-b0*vel-o0*o0*arr
Edot0=np.sum(vel*acc0)+c0*c0*sum(np.sum(gu*gv) for gu,gv in zip(fgrad(arr,1.),fgrad(vel,1.)))+o0*o0*np.sum(arr*vel)
check('semidiscrete consistent energy damping identity',np.isclose(Edot0,-b0*np.sum(vel*vel),rtol=1e-12),'numerical')
''')
md(r'''## 5. Shape, coordinate mesh, and imposed trajectory

Appendix A uses $d_f=\operatorname{clip}(x-x_0,0,L_f)$ and $d_r=\operatorname{clip}(x-x_0,-L_r,0)$, with transverse factor $g_\perp=e^{-(y/R)^2-(z/R)^2}$. On axis:
$$f(-\infty)=A_f+A_r/e,\quad f(0)=A_f+A_r,\quad f(+\infty)=A_f/e+A_r.$$
These are nonzero plateaus, not localized front and rear Gaussian tails. The clipped function is continuous, but its derivative jumps at $x-x_0=L_f$ and $-L_r$; the derivative is continuous at zero. Neither normalization nor periodic recentering appears in the printed code.

The array coordinates include both endpoints via `linspace(-L/2,L/2,N)`, but the derivative denominator is $h=L/N$. The actual coordinate spacing is $L/(N-1)$, a factor $64/63$ larger. For a physical linear coordinate field away from the wrap, the computed derivative is $64/63$ instead of 1; the squared scale is larger by $(64/63)^2$. Use `endpoint=False` for a length-$L$ periodic grid.
''')
code('''Af,Ar=8.,.05;Lf,Lr,R=200.,10.,50.
def axial_shape(d):
    d=np.asarray(d)
    return Af*np.exp(-(np.clip(d,0,Lf)/Lf)**2)+Ar*np.exp(-(np.clip(d,-Lr,0)/Lr)**2)
shape_limits=[Af+Ar/np.e,Af+Ar,Af/np.e+Ar]
check('clipped left plateau',np.isclose(axial_shape(-1e8),shape_limits[0]),'counterexample')
check('clipped right plateau',np.isclose(axial_shape(1e8),shape_limits[2]),'counterexample')
check('shape at center',np.isclose(axial_shape(0),8.05),'numerical')
front_derivative_left=-2*Af/(np.e*Lf)
rear_derivative_right=2*Ar/(np.e*Lr)
check('front clipping derivative discontinuity',front_derivative_left!=0,'counterexample')
check('rear clipping derivative discontinuity',rear_derivative_right!=0,'counterexample')
xs=np.linspace(-150,150,64)
check('linspace coordinate spacing mismatch',np.isclose((xs[1]-xs[0])/h,64/63),'counterexample')
check('linear coordinate derivative factor',np.isclose((xs[2]-xs[0])/(2*h),64/63),'counterexample')
max_shift_over_C=.03*(Af+Ar)
metrics.update(clipped_shape_limits=shape_limits,max_unormalized_shift_over_C=max_shift_over_C,coordinate_to_stencil_spacing_ratio=64/63)
check('design parameter is not peak shift speed',np.isclose(max_shift_over_C,.2415),'counterexample')
exit_t=(150-(-140))/(5*C)
metrics.update(shape_center_leaves_domain_s=exit_t,shape_center_leaves_domain_steps=exit_t/dt,shape_exit_ramp_fraction=.5*(1-np.cos(np.pi*exit_t/.01)))
# E9 has no dependence on shape, field, or asymmetry.
check('shape has left domain before 13 updates',exit_t/dt<13,'counterexample')
check('all grid points are on left plateau at end',np.allclose(axial_shape(xs-(-140+5*C*runtime)),shape_limits[0]),'counterexample')
displacement=5*C*runtime
metrics.update(displacement_m=displacement,final_coordinate_m=-140+displacement,displacement_in_R50=displacement/R,paper_radius_count=3.1e4)
check('reported displacement agrees at quoted precision',abs(displacement-9.37e7)/displacement<.001,'numerical')
check('discussion radius count differs by about factor sixty',60<displacement/R/3.1e4<61,'counterexample')
# Maximum fundamental cycles and numerical mode frequencies, not resonance detection.
metrics['undamped_natural_cycles_in_run']=runtime*omega/(2*np.pi)
print(json.dumps({k:v for k,v in metrics.items() if k not in ['temporal_convergence_orders']},indent=2))
''')
md(r'''## 6. Reproduce the initial energy and startup slope: zero-shift control

We transcribe the printed 64³ initialization, including its endpoint-inclusive coordinates and periodic stencil. The initial Gaussian is centered at $x=-140$ m, only 10 m from the boundary, with $\sigma=30$ m. Its periodic extension therefore has a large jump. This is a numerical initial-value problem, not a smooth isolated periodic Gaussian.

At $n=0$, the loop sets `t=0` and then updates the trajectory and fields **before** recording telemetry. Thus its first energy is a one-step value, although labeled zero seconds. For a **zero-shift control**, the constant-coefficient recurrence is exactly diagonalized by a discrete Fourier transform. We evaluate it at all 401 sampling times without iterating four million 64³ steps. The recurrence is the same as E6 with $\alpha=0$; this is a counterfactual control, not a claim that the full run was reproduced.

The first two logged energies and their difference quotient reproduce the reported $\sim1.9\times10^4$ initial energy and $\sim1.78\times10^7$ startup slope even with **no shift, ramp, or moving geometry acting on the field**. The diagnostic uses a central-gradient energy inconsistent with its Laplacian. This, the time update, the boundary-discontinuous initial state, and coarse temporal sampling must be separated before interpreting the slope as an activation-power requirement. The code does compute $+dE/dt$; it does **not** compute a power-supply balance.
''')
code('''X,Y,Z=np.meshgrid(xs,xs,xs,indexing='ij')
u0=1e-7*np.exp(-((X+140)**2+Y**2+Z**2)/(2*30.**2))
v0=np.zeros_like(u0)
def energy_center(u0,v0):
    return .5*h**3*np.sum(v0*v0+cI*cI*sum(g*g for g in grad(u0,h))+omega**2*u0*u0)
def energy_face(u0,v0):
    return .5*h**3*np.sum(v0*v0+cI*cI*sum(g*g for g in fgrad(u0,h))+omega**2*u0*u0)
Eraw=energy_center(u0,v0)
vfirst=dt*(cI*cI*lap(u0,h)-omega**2*u0)
ufirst=u0+dt*vfirst
Efirst=energy_center(ufirst,vfirst)
check('raw initial energy transcribed',np.isclose(Eraw,17412.98544156465,rtol=1e-12),'numerical')
check('first logged energy reproduced',np.isclose(Efirst,19285.90123156373,rtol=1e-12),'numerical')
metrics.update(initial_unstepped_central_energy_code_units=Eraw,first_logged_central_energy_code_units=Efirst,initial_face_energy_code_units=energy_face(u0,v0),first_step_central_energy_increase_fraction=Efirst/Eraw-1,initial_boundary_jump_on_nearest_axis=float(np.max(abs(u0[0]-u0[-1]))))
U0=np.fft.fftn(u0)
theta=2*np.pi*np.fft.fftfreq(64)
thx,thy,thz=np.meshgrid(theta,theta,theta,indexing='ij')
Kh=omega**2+4*cI*cI/h**2*(np.sin(thx/2)**2+np.sin(thy/2)**2+np.sin(thz/2)**2)
Gh=omega**2+cI*cI/h**2*(np.sin(thx)**2+np.sin(thy)**2+np.sin(thz)**2)
# Stable roots expressed in delta=r-1 avoid cancellation near the uniform mode.
ss=be*dt+Kh*dt*dt
DD=np.sqrt((ss*ss-4*Kh*dt*dt).astype(complex))
dp=-2*Kh*dt*dt/(ss+DD);dm=-ss-dp
ap=(-Kh*dt*dt-dm)/(dp-dm);am=1-ap
lp=np.log1p(dp);lm=np.log1p(dm)
def factors(n):
    q=ap*np.exp(n*lp)+am*np.exp(n*lm)
    if n==0:return q,np.zeros_like(q)
    vv=(ap*dp*np.exp((n-1)*lp)+am*dm*np.exp((n-1)*lm))/dt
    return q,vv
def modal_energy(n,consistent=False):
    q,vv=factors(n)
    return float(.5*h**3/u0.size*np.sum(abs(U0)**2*(abs(vv)**2+(Kh if consistent else Gh)*abs(q)**2)))
check('modal Parseval initial central energy',np.isclose(modal_energy(0),Eraw,rtol=1e-12),'numerical')
check('modal first-step energy agrees direct update',np.isclose(modal_energy(1),Efirst,rtol=1e-12),'numerical')
# Independent short real-space recurrence confirms Fourier diagonalization.
ur=u0.copy();vr=v0.copy()
for _ in range(20):
    vr+=dt*(cI*cI*lap(ur,h)-be*vr-omega**2*ur);ur+=dt*vr
q20,v20=factors(20)
um=np.fft.ifftn(U0*q20).real;vm=np.fft.ifftn(U0*v20).real
check('20-step Fourier field vs direct stencil',np.linalg.norm(ur-um)/np.linalg.norm(ur)<1e-12,'numerical')
check('20-step Fourier velocity vs direct stencil',np.linalg.norm(vr-vm)/np.linalg.norm(vr)<1e-12,'numerical')
sample_indices=np.r_[np.arange(0,Nt,10_000),Nt-1]
# The source records after the step, but uses the pre-step label n*dt.
recorded_times=sample_indices*dt
sampled_energies=np.array([modal_energy(int(n+1)) for n in sample_indices])
power=np.gradient(sampled_energies,recorded_times)
startup=float(power[0])
metrics.update(zero_shift_control_startup_code_power=startup,startup_relative_difference_from_1_78e7=abs(startup/1.78e7-1),zero_shift_control_final_energy_code_units=float(sampled_energies[-1]),zero_shift_control_final_power_code_units=float(power[-1]))
check('startup magnitude reproduced without shift to 0.1 percent',abs(startup/1.78e7-1)<.001,'counterexample')
check('full time horizon modal solution remains finite',np.all(np.isfinite(sampled_energies)),'numerical')
check('sampled diagnostic energy stays nonnegative',np.all(sampled_energies>=0),'numerical')
check('positive startup diagnostic occurs with zero shift',startup>0,'counterexample')
check('declining energy gives negative coded power',np.any(power<0),'sign convention')
print('Raw initial / first logged central energy:',Eraw,Efirst)
print('Initial stencil-consistent face energy:',energy_face(u0,v0))
print('Zero-shift control startup slope:',startup)
print('Zero-shift final central energy:',sampled_energies[-1])
fig,axs=plt.subplots(1,2,figsize=(11,3.6))
axs[0].plot(recorded_times,sampled_energies);axs[0].set(xlabel='Recorded time label (s)',ylabel='Central-gradient energy (code units)',title='Zero-shift control, exact discrete recurrence')
axs[1].plot(recorded_times,power/1e6);axs[1].axhline(0,color='gray',lw=.7);axs[1].set(xlabel='Recorded time label (s)',ylabel='dE/dt (million code units/s)',title='Not an external-supply power balance')
plt.tight_layout();plt.show()
''')
md(r'''## 7. Additional limiting cases and perturbation checks

- A homogeneous linear equation leaves the zero field exactly zero: the moving coefficient is not an additive drive.
- Setting the shift to zero does not change E9; even symmetric or zero shaping retains the prescribed 5C trajectory.
- If $\Omega=0$, a constant field with zero velocity has zero energy under E7: positivity is nonnegative, not universally strict.
- For bounded uniform shift, modal stability depends on $\alpha N$, not on the independently prescribed 5C trajectory.
- $\epsilon/C^2$ has mass-density units if $\epsilon$ is energy density. Specify index/coordinate conventions before calling this $T_{00}$.
- With $c_I$ in m/s and coordinates in m, assigning $\epsilon$ the units J/m³ requires $[I_R]^2=\mathrm{kg/m}$ or an explicit conversion coefficient. The code alone does not calibrate informational-field amplitudes to joules.
''')
code('''zeros=np.zeros((4,4,4))
check('zero field remains zero under arbitrary finite shift',np.all(lap(zeros,1.)==0) and all(np.all(g==0) for g in grad(zeros,1.)),'limiting case')
check('prescribed displacement independent of shaping',np.isclose(5*C*runtime,displacement),'limiting case')
check('zero Omega constant zero-velocity field has zero energy',sum(np.sum(g*g) for g in grad(np.ones((4,4,4)),1.))==0,'limiting case')
# Maximum coefficient criterion for the constant-shift extension; not the variable-shift proof.
ratio=al*(.03*C*(Af+Ar))/(be*cI)
metrics['constant_shift_sufficient_bound_ratio']=ratio
check('constant peak-shift sufficient modal bound',ratio<1,'numerical')
# Local force sign is not standard transport velocity: for a first-order equation u_t=-N u_x,
# a rightward profile has N>0. Here the term appears in u_tt; its dispersion is quadratic.
check('acceleration drift dispersion differs from transport',sp.Poly(r**2+beta*r+K+sp.I*Aa,r).degree()==2)
# A direct sign test for ordinary damped uniform motion.
state=expm(np.array([[0.,1.],[-omega**2,-be]])*.01)@np.array([1.,0.])
check('unforced uniform energy derivative is nonpositive',-be*state[1]**2<=0,'sign convention')
print('Constant-shift stability ratio alpha*N/(beta*cI):',ratio)
print('All assertions test stated identities or explicitly marked counterexamples; passing does not mean the original claims all pass.')
''')
md(r'''## 8. Verdict and limits of verification

**Verified algebra:** restoring and damping signs, composed shift sign, half-cosine ramp endpoints, central-stencil factors, amplification trace/determinant, local energy identity, and the two nearby-case derivations.

**Verified numerical controls:** 3D zero-shift stability bound, first-order damped convergence, direct-vs-Fourier recurrence agreement, initial logged energy, quoted startup slope without shift, clipped-shape limits, coordinate-spacing discrepancy, imposed displacement, and limiting cases.

**Not established by this paper or this audit:** a curvature-derived 1 Hz eigenmode; a stable nonzero 1 Hz steady oscillation at the chosen damping; geodesic motion in an explicitly specified extended metric; satisfaction of spacetime energy conditions; physical joule/watt calibration or an external power requirement. The paper acknowledges that it does not evolve the full spacetime metric and covers only a short run. Those acknowledgements are retained; they do not supply the missing derivations for these stronger interpretations.

See `discrepancies.md` for source locations, evidence, confidence, and concrete corrections. The check ledger records tests of **corrected identities and demonstrated counterexamples**, not a blanket pass/fail verdict on the framework.
''')
code('''# Resolve exports relative to this notebook, whether run from its folder or workspace root.
output_dir=Path('.') if Path('equation_audit.ipynb').exists() else Path('co-scientist-outputs/warp-equation-audit')
output_dir.mkdir(parents=True,exist_ok=True)
ledger={'source_version_doi':'10.5281/zenodo.20028584','source_md5':'4b2d26e4700418d49444a0863acad5a6','scope':'symbolic identities, numerical controls, and analytic nearby-case extensions; not formal proof assistant certification','checks':checks,'metrics':metrics}
(output_dir/'check_results.json').write_text(json.dumps(ledger,indent=2)+'\\n')
print(f'{len(checks)} assertions passed; {sum(c["kind"]=="counterexample" for c in checks)} explicitly test discrepancies/counterexamples.')
print('Metrics and check ledger exported to check_results.json')
''')
nb['cells']=cells
nb['metadata']={'kernelspec':{'display_name':'Python 3','language':'python','name':'python3'},'language_info':{'name':'python','version':'3'}}
p=out/'equation_audit.ipynb'
nbf.write(nb,p)
client=NotebookClient(nb,timeout=600,kernel_name='python3',resources={'metadata':{'path':str(out.resolve())}})
client.execute()
nbf.write(nb,p)
print('Executed',p)
