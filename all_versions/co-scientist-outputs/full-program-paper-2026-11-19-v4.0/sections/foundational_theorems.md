## 4. T1 — Matter–State Excitation Theorem

### 4.1. Question, assumptions and quantifiers

T1 asks whether a physically specified source law can excite informational states. Its mathematical content is response detectability for a supplied dynamical family. It cannot derive the matter coupling merely from complete positivity.

Work on a finite-dimensional Hilbert space. Let $J\mapsto\mathcal L_J$ be a differentiable family, near a real $J_0$, of time-independent generators whose semigroups $e^{t\mathcal L_J}$ are CPTP for $t\ge0$ [R5,R6]. Preparation is independent of $J$. Suppose that the derivative as a linear superoperator is nonzero:

$$
\mathcal A:=\left.\partial_J\mathcal L_J\right|_{J_0}\ne0.
$$

Observables are Hermitian operators, so the observable sector separates density operators. If only a restricted measurement algebra or a single fixed initial state is allowed, nontrivial response in that restricted experiment requires a separate test.

**Theorem T1 — existential source detectability.** There exist a full-rank density operator $\tau$, a Hermitian observable $O$ and a $t_*>0$ such that the constant-source, finite-time response

$$
\chi^{\mathrm{step}}_{OJ}(t)
:=\left.\partial_J\operatorname{Tr}\left(Oe^{t\mathcal L_J}\tau\right)\right|_{J_0}
\ne0,\qquad 0<t<t_*.
$$

The quantifiers are “some preparation and some observable,” not “every preparation,” “the chosen modular-energy observable,” or “a nonzero stationary response.”

### 4.2. Proof and response kernel

Because $\mathcal L_J$ preserves Hermiticity and trace, $\mathcal A$ preserves Hermiticity and has traceless outputs. Density operators span the Hermitian operator space over the reals. Moreover, the full-rank density operators contain a relatively open neighborhood in the trace-one affine hyperplane. If $\mathcal A$ vanished on all such states, it would vanish on their traceless differences and on one trace-one state, hence on every Hermitian operator and, by complex linearity, on every operator. This contradicts $\mathcal A\ne0$.

Choose a full-rank $\tau$ with $X=\mathcal A\tau\ne0$. It is Hermitian and traceless. Set $O=X$. Duhamel differentiation gives

$$
\left.\partial_J e^{t\mathcal L_J}\tau\right|_{J_0}
=\int_0^t e^{(t-s)\mathcal L_0}\mathcal A e^{s\mathcal L_0}\tau\,ds
=tX+O(t^2),\qquad \mathcal L_0=\mathcal L_{J_0}.
$$

Consequently

$$
\chi^{\mathrm{step}}_{OJ}(t)=t\operatorname{Tr}(X^2)+O(t^2).
$$

Since $\operatorname{Tr}(X^2)>0$, the response is nonzero for sufficiently small positive $t$. Finite dimension and differentiability of the bounded generator family justify the derivative and the short-time expansion.

For a small prescribed time-dependent perturbation $\delta J(s)$ around $J_0$, the first-order response has the causal form

$$
\delta\langle O\rangle(t)
=\int_0^t\chi_{OJ}(t,s)\delta J(s)\,ds,
\qquad
\chi_{OJ}(t,s)=\operatorname{Tr}\left[Oe^{(t-s)\mathcal L_0}\mathcal A\rho_0(s)\right],
$$

where $\rho_0(s)=e^{s\mathcal L_0}\tau$. A nonzero step response implies that this kernel is not identically zero for the witnessing experiment. This connects the theorem to the functional-susceptibility notation without identifying a finite-time derivative with a static susceptibility.

### 4.3. Why a preparation-independent version is false

Consider a qubit with $\mathcal L_J\rho=-iJ[Z,\rho]$, where $Z=\operatorname{diag}(1,-1)$. The generator derivative is nonzero as a superoperator. Yet for the fixed preparation $\rho(0)=I/2$, every state trajectory is $I/2$ for every $J$, and every observable response vanishes. A restricted observable can also be blind to a changing state. Nontrivial dependence of the generator therefore does not guarantee excitation of the selected informational coordinate in every experiment.

**Deliverable.** T1 supplies a rigorous observable-response witness once a source-dependent matter/probe/bath law and an admissible preparation/measurement class are specified. It does not derive that law from $T_{\mu\nu}$. That physical obligation belongs to T4A/T4E.

### 4.4. Adopted thermal realization

The framework's selected two-level benchmark fixes $q_0=(1+e^{\theta_0})^{-1}$, $s_0=\sqrt{q_0(1-q_0)}$ and $\phi=(q-q_0)/s_0$. Its specified target and dissipative law give

$$
\dot q=-\Gamma(q-q_J),\qquad
\dot c=(iE_J-\Gamma/2-\gamma_d)c.
$$

With the prescribed dimensionless coupling,

$$
q_J=q_0-s_0^2g_JJ+O(J^2),\qquad
\dot\phi+\Gamma\phi=-\Gamma s_0g_JJ+O(J^2).
$$

This is a conditional excitation result for the chosen coordinate, stronger than mere existential detectability but tied to the supplied thermal law and reference protocol. It does not derive $g_J$, a matter-stress projection, the bath or the reference. Appendix A gives its exact geometry, finite-time channel and reference-following countercase. Chapter 7 gives the many-state realization and its explicit susceptibility.

## 5. T2 — Controlled Reduction Theorem

### 5.1. Scalar estimate and proof

T2 asks whether discarded coordinates remain quantitatively controlled. A full-rank reference supplies regular information-geometric coordinates on a declared domain; contraction and bounded forcing are additional dynamical hypotheses, not automatic consequences of that rank condition.

**Theorem T2 — forced contraction.** Let $\xi$ be an absolutely continuous scalar satisfying

$$
\dot\xi=-\Gamma\xi+R(t),\qquad \Gamma>0,
$$

with $R$ integrable and essentially bounded on the finite interval $[t_0,t]$. Then

$$
|\xi(t)|\le e^{-\Gamma(t-t_0)}|\xi(t_0)|
+\int_{t_0}^t e^{-\Gamma(t-s)}|R(s)|\,ds,
$$

and therefore

$$
\boxed{|\xi(t)|\le e^{-\Gamma(t-t_0)}|\xi(t_0)|
+\frac{1-e^{-\Gamma(t-t_0)}}{\Gamma}\|R\|_{L^\infty[t_0,t]}.}
$$

**Proof.** Multiply the equation by $e^{\Gamma(t-t_0)}$, integrate, take the absolute value and bound the integral of the exponential kernel. The result also follows from the scalar comparison inequality and Grönwall's lemma. The forcing term carries the relaxation factor $1/\Gamma$; dropping it without a declared normalization is generally incorrect and dimensionally misleading.

### 5.2. Vector extension and the meaning of spectral separation

For $\dot\xi=-A(t)\xi+R(t)$, let the homogeneous propagator satisfy the **uniform** bound

$$
\|U(t,s)\|\le C_Ae^{-\gamma(t-s)},\qquad t\ge s,\quad C_A\ge1,\quad\gamma>0.
$$

Variation of constants gives

$$
\|\xi(t)\|\le C_Ae^{-\gamma(t-t_0)}\|\xi(t_0)\|
+\frac{C_A}{\gamma}\left(1-e^{-\gamma(t-t_0)}\right)
\|R\|_{L^\infty[t_0,t]}.
$$

A spectral gap is useful only when it supports the asserted propagator bound in the relevant norm and parameter domain. For example,

$$
A_N=\begin{pmatrix}1&-N\\0&1\end{pmatrix},\qquad
e^{-tA_N}=e^{-t}\begin{pmatrix}1&Nt\\0&1\end{pmatrix}.
$$

The spectrum is fixed, but transient amplification is not uniformly controlled as $N$ grows. Instantaneous eigenvalue information is still less sufficient for a time-dependent nonnormal problem. The necessary prefactor, norm and uniformity cannot be hidden inside an unqualified spectral-separation claim.

### 5.3. Information-geometric specialization and limits

If a fixed positive Fisher matrix defines $r=\|\xi\|_H$, and the dissipation/residual hypotheses give

$$
D^+r\le-(\gamma-\varepsilon)r+\varepsilon|\phi|,
\qquad 0\le\varepsilon<\gamma,
$$

then comparison yields

$$
r(t)\le e^{-(\gamma-\varepsilon)(t-t_0)}r(t_0)
+\varepsilon\int_{t_0}^t e^{-(\gamma-\varepsilon)(t-s)}|\phi(s)|\,ds.
$$

The trajectory must stay in the regular domain where these hypotheses hold. Exact invariance of $\xi=0$ additionally requires zero transverse forcing there and local uniqueness. A small attracting tube is not a proof of a single-valued reduced-state graph. Appendix B supplies the corresponding proofs and driven-graph obstruction.

Even within the accepted two-level dynamics, absolute coherence decay does not imply scalar-relative entropy dominance. At zero drive, for nonzero initial departures,

$$
\frac{r^2(t)}{\phi^2(t)}
=\frac{r^2(t_0)}{\phi^2(t_0)}e^{(\Gamma-2\gamma_d)(t-t_0)}.
$$

For $\gamma_d<\Gamma/2$ this ratio grows. Eliminating stable modes may also leave memory, initial slip and colored noise. **Deliverable:** a controlled estimate under specified contraction and forcing assumptions, not automatic entropy dominance, a reduced action or a physical bath derivation. T3 next asks the narrower observable question and controls its error without presuming full-state reconstruction.
