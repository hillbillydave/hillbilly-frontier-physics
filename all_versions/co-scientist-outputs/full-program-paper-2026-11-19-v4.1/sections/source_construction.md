## 12. T4E — Typed Matter-to-Source Construction and Completion Program

The physical source problem requires a map between different mathematical categories, not an untyped identification of a stress tensor with an internal probe operator. The proposed chain is

$$
T_{\mu\nu}\xrightarrow{\mathcal C}O\xrightarrow{\Pi}M\in\operatorname{Herm}(\mathcal H).
$$

Here $\mathcal C$ is a specified coarse-graining, $O\in\mathcal V_{\mathrm{obs}}$ a finite observable representation and $\Pi$ a specified map to Hermitian operators. A classical vector is not itself a quantum operator. To expose that missing step, factor the last map as

$$
\Pi=\mathsf P_{\mathcal V}\circ\mathcal E,\qquad
\mathcal E:\mathcal V_{\mathrm{obs}}\longrightarrow\operatorname{Herm}(\mathcal H),
$$

where $\mathcal E$ is an interaction-defined representation/embedding and $\mathsf P_{\mathcal V}$ is an operator-space projection. If $O$ is already a consistently truncated quantum operator, $\mathcal E$ can be that identified inclusion. An arbitrary embedding chosen for high alignment does not solve source selection. All maps must be fixed before reduction scores are examined.

### 12.1. T4E.1 — Coarse-graining program

A candidate matter model must specify whether $T_{\mu\nu}$ denotes a classical field, a quantum operator distribution or a state expectation. It must fix the background, hypersurface, smearing, resolution, units and boundary conditions before constructing $O$. The following are candidate definitions, not equivalent or automatically physically preferred maps.

- **Charge construction:**

$$
Q_\xi=\int_\Sigma T_{\mu\nu}\xi^\mu\,d\Sigma^\nu.
$$

Calling this a conserved charge additionally requires the appropriate stress conservation, symmetry conditions on $\xi$ and control of boundary flux. Conservation is not obtained merely by naming the integral a charge.

- **Moment construction:**

$$
Q_n=\int_V r^nT_{00}\,d^3x.
$$

The spatial frame, origin, radial coordinate, measure and moment units are inputs; this expression is not automatically covariant under arbitrary coordinate changes.

- **Averaged stress:**

$$
\overline T_{\mu\nu}=\frac1{V}\int_V T_{\mu\nu}\,dV.
$$

On a curved prescribed background, tensor components at different points require a common frame or transport convention, and $V$ is defined with the chosen volume measure. This construction does not derive a spacetime metric.

- **Modal construction:**

$$
T_{\mu\nu}=\sum_{i=1}^{N}a_i f^{(i)}_{\mu\nu}+\mathcal R_{N,\mu\nu},\qquad
O=(a_1,\ldots,a_N).
$$

The tensor modes, inner product, cutoff and residual norm must be declared. A finite expansion is exact only if the remainder vanishes. The discarded modal residual is part of HA1/HA2, not an omitted zero.

**Completion obligation.** Derive or bound the coarse-graining error and show that the chosen observable representation and embedding retain the information required for the claimed source and response. A scalar integrated energy by itself does not specify a Hermitian operator direction: mapping it to its value times $I$ gives zero source variance, not a normalized alignment score.

### 12.2. T4E.2 — Maximum Alignment Theorem

[[_MAXIMUM_ALIGNMENT_]]

### 12.3. Covariance projection: domain, quotient and projection bias

Use the real symmetrized covariance of Chapter 10. A trial operator set can be written

$$
\mathcal B_{\mathrm{trial}}=\{I,K,K^2,\ldots,K^p\}.
$$

It is a generating set, not generally a linearly independent basis. Covariance has the identity null direction. First center the operators, remove zero/dependent directions and orthogonalize the remaining real operator space. Write the retained nonzero orthogonal elements as $B_1,\ldots,B_r$, so

$$
\operatorname{Cov}_\sigma(B_i,B_j)=0\ (i\ne j),\qquad
\operatorname{Var}_\sigma(B_i)>0.
$$

There is no division by the covariance norm of $B_0=I$. Full rank makes the centered quotient positive definite. With $q$ distinct eigenvalues of $K$, centered polynomials in $K$ have dimension at most $q-1\le\dim\mathcal H-1$; they cannot represent arbitrary coherence channels. The basis rank and numerical cutoff must be fixed independently of the desired alignment.

For a Hermitian $X$ the covariance projection is

$$
\mathsf P_{\mathcal V}(X)=\sum_{j=1}^{r}
\frac{\operatorname{Cov}_\sigma(X,B_j)}{\operatorname{Var}_\sigma(B_j)}B_j.
$$

For a nonorthogonal centered generating set, its Gram matrix and a declared pseudoinverse/rank rule replace the diagonal division. For finite data vectors the well-typed expression is $\Pi(O)=\mathsf P_{\mathcal V}(\mathcal E(O))$. Thus

$$
M_E=\Pi(O_E),\qquad M_T=\Pi(O_T),\qquad M_S=\Pi(O_S).
$$

**Projection theorem.** Let $X$ be the embedded raw source, let $M=\mathsf P_{\mathcal V}X$, and suppose the retained covariance space contains the centered $K$. Set $R=X-M$. Orthogonality gives

$$
\operatorname{Cov}_\sigma(K,X)=\operatorname{Cov}_\sigma(K,M),\qquad
\operatorname{Var}_\sigma(X)=\operatorname{Var}_\sigma(M)+\operatorname{Var}_\sigma(R).
$$

When the source variances are positive,

$$
r_{KX}^2=r_{KM}^2\frac{\operatorname{Var}_\sigma(M)}{\operatorname{Var}_\sigma(X)}\le r_{KM}^2.
$$

If the common aligned coefficient $a=\operatorname{Cov}_\sigma(K,X)/v$ is nonzero, then

$$
\eta_{\mathrm{raw}}=\eta_{\mathrm{projected}}+
\frac{\operatorname{Var}_\sigma(R)}{a^2v}.
$$

**Proof.** A covariance-orthogonal projection is self-adjoint in the centered quotient; it fixes centered $K$. Hence the residual is orthogonal to both $M$ and $K$. Expand the variance and use T4C for the common aligned coefficient. This proves every displayed identity.

**Interpretive failure mode.** Projection can manufacture a perfect score. If the retained space is only the span of centered $K$, every nonzero projection has $r^2=1$, regardless of the discarded source component. Even the full polynomial algebra discards off-diagonal channels. The raw score, projected score and residual budget must all be reported. Alignment after projection is not evidence that the physical interaction was aligned before projection.

### 12.4. Hidden hypothesis H-K: physical energy identification

The benchmark defines an informational/probe Hamiltonian and reference by

$$
K=\beta H_{\mathrm{info}},\qquad\sigma=e^{-K}/Z.
$$

Identifying this with physical matter energy is an additional assumption. If the physical Hamiltonian acts on another space, a meaningful comparison requires a specified identification or truncation, for example

$$
H_{\mathrm{info}}\approx U_N^\dagger H_{\mathrm{phys}}U_N.
$$

The norm, units, domain and approximation error must be declared. Equality in a chosen toy model is an imposed identification, not a theorem that all physical matter sectors supply the framework's modular operator. H-K/HA3 remains an assumption until independently derived or controlled. An energy map can look perfectly aligned simply because this identification and the projection basis were selected together.

### 12.5. Explicit source-map candidates and primary family

The finite representation and embedding are part of every map. Scalar integrals below denote channels before that representation; they must not be passed directly to an operator covariance formula without it.

#### 12.5.1. Map A — Energy-aligned control

Set $M_A=H_{\mathrm{info}}$. Under $K=\beta H_{\mathrm{info}}$, nonzero $\beta$ and nonconstant energy, $r_{KM_A}^2=1$. This is a sanity check for geometry and code. Because the direction is imposed, it is not a source-selection test or evidence for H-K.

#### 12.5.2. Map B — Free-scalar energy construction

Use a matter field $\psi$ to distinguish it from the informational coordinate $\phi$. On a prescribed flat background with signature $(-,+,+,+)$, take the minimally coupled canonical free scalar with

$$
\mathcal L_m=-\frac12\eta^{\mu\nu}\partial_\mu\psi\partial_\nu\psi-\frac12m^2\psi^2.
$$

This sign convention gives

$$
T_{00}=\frac12\dot\psi^2+\frac12|\nabla\psi|^2+\frac12m^2\psi^2,\qquad
O_E=\int_V w(x)T_{00}(x)\,d^3x.
$$

The associated source is $M_B=\Pi(O_E)$ after finite representation. Fix the region, smearing, quantization or classical representation, embedding and truncation before computing $r^2(M_B)$. Taking the total Hamiltonian on a matched energy basis may reproduce Map A; that coincidence is not independent source selection.

#### 12.5.3. Map C — Trace construction

Use the same declared stress convention. Its minimally coupled canonical trace is

$$
T=T^\mu{}_{\mu}=\dot\psi^2-|\nabla\psi|^2-2m^2\psi^2,
\qquad O_T=\int_V w(x)T(x)\,d^3x,\qquad M_C=\Pi(O_T).
$$

The formula follows by contracting the canonical stress tensor in four dimensions. An improved stress tensor defines a different map and must not be silently substituted. Compute raw and projected scores, degeneracies and residuals; the trace channel need not commute with $H_{\mathrm{info}}$.

#### 12.5.4. Map D — Multi-channel construction

Define a stress channel $O_S$ by a specified tensor contraction and smearing; its meaning cannot remain an unnamed adjustable feature. Let

$$
O_D=(O_E,O_T,O_S),\qquad
M_D=c_EM_E+c_TM_T+c_SM_S.
$$

The multi-channel family is the primary proposed source-map benchmark family. Derive its coefficients from the interaction, or freeze their permitted development-data fitting rule before confirmatory evaluation. Choosing them to maximize held-out alignment is hidden tuning. Report channel dependence, covariance Gram rank and cancellation cases, not merely the best achievable score.

#### 12.5.5. A finite synthetic illustration of projection bias

This illustration is a deliberately specified oscillator truncation, not a physical matter-to-probe derivation or pulsar model. Let a homogeneous free mode have unit frequency, unit volume, unit $\hbar$ and three retained number states. Define $H=\operatorname{diag}(1/2,3/2,5/2)$, $K=H$ and $\sigma=e^{-H}/Z$. Use exact compressions of the quadratic operators, rather than squaring already truncated position/momentum matrices. If $A$ is the compressed two-quantum lowering-plus-raising matrix, with $A_{02}=A_{20}=\sqrt2$, then

$$
P=-\frac12A,\qquad T=-H+3P.
$$

Here $P$ is the isotropic pressure channel; it is not an independent shear channel. The three channels are linearly dependent in this homogeneous example, and no three-channel identifiability claim is made. Project onto the centered polynomial algebra of $K$ and use the prechosen illustrative coefficients $(c_E,c_T,c_S)=(1,1/4,1/2)$. The results are:

[[_TOY_SOURCE_MAP_TABLE_]]

The pressure contribution is off diagonal and the chosen polynomial projection removes it. Consequently every nondegenerate projected map in this example aligns perfectly, while the raw trace and multi-channel sources do not. If $c_E=c_T$, the projected combination can vanish and its normalized alignment is undefined. This is a falsification witness for treating projected alignment alone as physical source selection.

The raw trace and multi-channel operators are noncommuting. Their geometric contamination ratios must **not** be interpreted through the commuting weak-static entropy theorem without a new dynamical derivation. The table computes covariance geometry only. A discarded-operator/dynamical error bound would be needed to justify replacing those raw interactions by their projections.

### 12.6. Reference robustness program

Write $r^2(\sigma)$ only after declaring how $K$, $M$, the embedding and projection depend on the reference. An admissible reference family must respect the modular relation: holding $K$ fixed while independently varying $\sigma$ is not the same Gibbs-reference model. Fix a physically derived rule $\sigma=\Sigma(T_{\mu\nu},\rho,\ldots)$, or declare consistent reference pairs and their uncertainty class before inspecting alignment. Deriving a reference rule does not automatically prove robustness to its physical uncertainty.

On a prespecified class $\mathfrak R$ with positive variance lower bounds, the target is

$$
R_\sigma=\sup_{\mathfrak R}\left|r^2(\sigma_1)-r^2(\sigma_2)\right|<\epsilon_\sigma.
$$

The tolerance is not assigned a value here. Record undefined/degenerate scores rather than excluding them after inspection.

**Conditional moment-continuity lemma.** Let $r_i^2=c_i^2/(v_iw_i)$ with $|c_i|\le C_*$, $v_i\ge v_*>0$ and $w_i\ge w_*>0$. Then

$$
|r_1^2-r_2^2|\le
\frac{2C_*}{v_*w_*}|c_1-c_2|
+\frac{C_*^2}{v_*^2w_*}|v_1-v_2|
+\frac{C_*^2}{v_*w_*^2}|w_1-w_2|.
$$

**Proof.** Apply the mean-value bound to $c^2/(vw)$ along the line segment between the two moment triples; the stated rectangular lower/upper bounds hold along that segment. This proves a conditional geometric estimate, not a physical reference law or the desired robustness tolerance. The program must still bound the moment changes over the actual reference family.

### 12.7. Smearing robustness program

Fix a nontrivial class $\mathfrak W$ of admissible smearings with declared support, resolution, measure and normalization, for example nonnegative weights of unit integral. With the representation and source algorithm held fixed, define

$$
r^2[w],\qquad
R_w=\sup_{w_1,w_2\in\mathfrak W}|r^2[w_1]-r^2[w_2]|.
$$

Completion requires $R_w<\epsilon_w$ on the declared class, plus nondegeneracy and a controlled projection/coarse-graining residual. Testing only $w_2=\lambda w_1$ merely tests scale invariance, not profile robustness. The homogeneous one-mode illustration cannot establish spatial-profile robustness. A finite grid maximum is a sampled diagnostic, not a proof of the supremum without an extension bound.

### 12.8. Generator robustness program

At fixed $K,M,\sigma$, the squared covariance score has **no independent generator argument**. Therefore $r^2(\mathcal L)$ and $R_{\mathcal L}$ are meaningful only when a specified physical construction assigns $(K_{\mathcal L},M_{\mathcal L},\sigma_{\mathcal L})$ to each generator, with the same frozen algorithm. Then one may define

$$
R_{\mathcal L}=\sup_{\mathcal L_1,\mathcal L_2\in\mathfrak G}
|r^2(K_{\mathcal L_1},M_{\mathcal L_1};\sigma_{\mathcal L_1})-
r^2(K_{\mathcal L_2},M_{\mathcal L_2};\sigma_{\mathcal L_2})|.
$$

If the triple is held fixed, this geometric quantity is identically zero and can be vacuous. The nontrivial robustness tasks are to control $B_{\mathcal L}=\mathcal L^\dagger(K)$, its optimized T3C residual constant, susceptibility, state-reconstruction error and any memory approximation throughout $\mathfrak G$. The fixed-rate and responsive reset laws already show that equal alignment need not give equal source response. The reversible non-reset fixture in Appendix E also shows that equal geometric data do not force exact observable closure.

### 12.9. Scale-Invariance Theorem

**Theorem.** For real $\lambda\ne0$ and positive source variance,

$$
r_{K,\lambda M}^2=r_{KM}^2.
$$

**Proof.** Covariance with $K$ scales by $\lambda$ and source variance by $\lambda^2$, so numerator and denominator of the normalized squared score scale by the same $\lambda^2$. Identity shifts likewise do not change the score. For $\lambda=0$ the source variance vanishes and the normalized score is undefined, not invariant by evaluation of $0/0$.

This theorem does not make the physical response scale invariant at fixed coupling and input: the linear susceptibility in Chapter 7 scales with $M$. Alignment alone therefore cannot determine the magnitude, sign or time dependence of $\phi$. A chain ending in that observable still needs the generator, source amplitude, initial state and reference protocol.

### 12.10. Hidden-assumption register

| ID | Hypothesis requiring evidence | What would not establish it |
|---|---|---|
| HA1 | A finite-dimensional truncation with a controlled error exists | Merely choosing a matrix size |
| HA2 | The observable representation, embedding and retained basis capture the relevant source information | A high score after discarding transverse channels |
| HA3 / H-K | Informational and physical energy are identified on a declared space/domain with controlled error | Naming both operators H |
| HA4 | The reference is physically meaningful and independently selected | Retuning it for alignment |
| HA5 | The reduction metric has a justified, calibrated map to the selected observational proxy | Equating eta to a timing variance by notation |
| HA6 | The declared generator class represents the relevant dynamics and source-frequency regime | One convenient reset law |
| HA7 | Admissible smearing choices do not dominate the conclusion | An arbitrary favorable weight or pure rescaling test |

An assumption is not false merely because it is unproved. It must nonetheless remain visible in every theorem, candidate prediction and interpretation that depends on it.

### 12.11. Failure-mode register and falsification scope

| ID | Failure mode | Consequence for a claim |
|---|---|---|
| F1 | Coarse-graining ambiguity | A map is not uniquely specified without a protocol |
| F2 | Reference dependence | Alignment is conditional on the reference |
| F3 | Generator dependence | Geometry alone does not transfer the dynamics |
| F4 | No acceptable aligned map in the declared candidate class | Reject that class/domain; do not infer a universal no-go without an exhaustive theorem |
| F5 | Observable closure survives while state reduction fails | Retain the scalar prediction theorem; reject the stronger state claim |
| F6 | Held-out predictive failure | Reject the registered pipeline claim under its assumptions |
| F7 | Hidden tuning | Confirmatory status is lost |
| F8 | Basis truncation destroys or manufactures alignment | HA1/HA2 and the projection-error claim fail |
| F9 | Reference variation destroys alignment | The stated reference-robustness gate fails |
| F10 | Smearing variation destroys alignment | The stated smearing-robustness gate fails |
| F11 | Generator variation destroys the claimed control | The stated generator-domain gate fails |
| F12 | Proxy disconnected from the reduction metric | The proposed observational interpretation is unsupported |

A statistically negative test does not logically isolate $\mathcal S$ if the reference, generator, embedding or proxy bridge is also unverified. Attribution to the source map requires those auxiliary assumptions to have independent support. A counterexample with all mathematical hypotheses satisfied refutes that theorem statement; a violated hypothesis instead marks the application out of scope.

### 12.12. T4E completion and the derived-component claim

The proposed full program is complete only after:

1. Defining the matter sector and stress convention.
2. Defining coarse-graining, resolution and its error.
3. Defining the finite representation, operator embedding, projection and rank rule.
4. Deriving the source construction, physical amplitude and applicable dynamics.
5. Predicting raw/projected alignment and handling zero-variance cases.
6. Predicting reduction quality on a proved source/state/time domain, not just quoting a limiting ratio outside its scope.
7. Verifying smearing robustness on the registered admissible class.
8. Verifying reference robustness on the registered admissible class.
9. Verifying the nontrivial generator-dependent response/reduction claims.
10. Surviving eligible, externally preregistered held-out tests and independent replication of the specified proxy predictions.
11. Disclosing and excluding hidden tuning, including basis, reference, smearing, generator and proxy selection.

These are conjunctive completion gates. Mathematical construction, conditional reduction certification and empirical corroboration are distinct milestones; passing tests does not prove a universal law of nature.

The diagnostic chain can then be reported schematically as matter $\to$ source $\to$ alignment $\to$ a scoped reduction-error prediction. The observable $\phi(t)$ must still be derived from its dynamics; it is not a function of the scale-invariant alignment/error ratio alone. The justified final structure is a typed source construction feeding both geometric diagnostics and a separately specified response law, not an unqualified composition of numerical scores.
