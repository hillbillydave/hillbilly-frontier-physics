# Equation audit and discrepancy list

## Main result

The QSTF chain rule is correct. The claimed Foundry identity does not follow from the definitions used in §6.3: even after its drift term vanishes, the calculation gives **−E²Π**, not **−Π/E**. Independently, the stated outer-power condition gives declining rather than flat rotation speeds under the paper’s own velocity prescription. The potential also has the opposite sign from the weak-field potential derived from its stated temporal metric component.

These are mathematical discrepancies in the original version, not a verdict on later revisions or on every possible observer-dependent model.

## Source and scope

- **Requested DOI:** [10.5281/zenodo.19531293](https://doi.org/10.5281/zenodo.19531293), a concept DOI covering multiple versions.
- **Audited DOI:** [10.5281/zenodo.19531294](https://doi.org/10.5281/zenodo.19531294), April 12, 2026, the original 53-page PDF matching the requested title, by David E. Blackwell.
- The current concept DOI resolves to record 21973023, whose PDF is Part III. Substituting that file would audit a different paper. Neither Part II nor Part III is assessed here.
- All 53 original pages were read. The main derivations, Appendix A, and parameter tables were checked; decisive formulas on pp. 6, 15, 17, 47–48 and the tables on p. 50 were inspected as page images.
- Equation labels below are audit labels; the original formulas are unnumbered. Page references match PDF page numbers.

The executed notebook contains **43 named checks**, plus additional assertions and numerical comparisons. Counts describe checks, not independent theorems. Eight named checks intentionally establish nonzero residuals or counterexamples. The remaining checks validate identities, limits or conditional examples. All cells executed without errors in the delivered notebook.

## Key equation inventory

| Audit label | Source | Transcription | Outcome |
|---|---|---|---|
| K1 | §2.2, p. 6 | D = ∫P log(P/Q) dx; gμν = ∂μ∂νD | Definition; raw Hessian has coordinate and signature qualifications |
| K2 | §§2.3, 3.4, pp. 6, 8–9 | g00 = −Dττ | Separate temporal sign convention, not the same unsigned Hessian rule |
| K3 | §§3.2–3.4, 6.1–6.2 | dφ/dτ = a(φ); Dττ = a²Dφφ + aa′Dφ | Verified between pulses on smooth invertible branches |
| K4 | §6.3, p. 15 | Π = Dφφ; E = a; g00 claimed = −Π/E | Does not follow; residual established exactly |
| K5 | A.1–A.3, pp. 47–48 | Π = Dξξ; ξ̇ ∝ E⁻¹ᐟ² | Conditional construction; mapping, normalization and sign need explicit assumptions |
| K6 | §4.4, p. 11 | Φpaper = (1 + g00)/2 = (1 − Π/E)/2 | Substitution verified; physical potential sign is inconsistent with the metric-derived weak-field force |
| K7 | §7.2, p. 16 | Π = P0(Mb/M0)^h[1+(r/rc)^γ]^−δ; E = E0[1+(r/rs)^η]^ζ a(r)^λ | Exact logarithmic derivative verified |
| K8 | §§7.2, 7.5 | v² = rΦ′; γδ+ηζ ≈ 2 claimed to give flat curves | Power-law conclusion fails |
| K9 | §9.1, p. 21 | ρ = ρ0(1+r²/aP²)^−5/2; Mb = M⋆r³/(r²+aP²)^3/2 | Consistent if ρ0 = 3M⋆/(4πaP³) |
| K10 | §9.2, p. 21 | (ρσr²)′ + 2βJρσr²/r = −ρΦ′; isotropic LOS projection | Verified in a solvable nearby Plummer case, including quadrature |
| K11 | §§8.3, 10.1 | χ² = Σ(vobs−vmodel)²/σ²; 214.73+147.81=362.54 | Arithmetic verified; fits not reproduced |
| K12 | §11.5; Appendix B | Si = ∂χ²/∂Θi | Valid definition; not sufficient to establish stability at an optimum |
| K13 | §§13.4, 15.4 | Π/E > 1 or Π/E ≈ 1 | Threshold hypotheses, not derived phase-transition theorems |

Here **a** is the QSTF rate and **h** is the hybrid baryonic exponent. The paper uses α for both roles. Natural units c=1 are used in symbolic tests. All numerical examples are illustrative, not inferred best-fit parameter values.

## Discrepancy list

### D02 — Expansion changes from a square to an inverse
**Confirmed algebraic error · major · high confidence**  
**Source:** §6.3, p. 15; notebook §3.

The paper explicitly obtains “−E²ΠO” and then states: “Thus the lapse reduces to” the displayed −ΠO/E. With the stated definitions and Dφ=0, their difference is

\[
\Delta g=\Pi(1-E^3)/E.
\]

For positive dimensionless E and nonzero Π, equality requires E=1. An actual equal-variance Gaussian KL divergence D=(φ−1)²/2, constant rate a=E=2, at φ=1 gives **g00=−4**, while the claimed identity gives **−1/2**. The discrepancy is a factor of eight, with the drift term exactly zero.

**Fix:** Replace the final step of §6.3 with g00=−E²Π when E=a, or g00=−E²Π/β² when E=βa. Alternatively define a different capacity and derive its transformation explicitly. Changing E from proportional to a to inverse-square in a would change the model, not merely correct algebra.

### D07 — Potential and circular-force signs disagree
**Confirmed under the stated static Lorentzian interpretation · major · high confidence**  
**Source:** §4.4, p. 11; §7.2, p. 16; notebook §6.

The paper combines Φpaper=(1−A)/2 with v²=rΦpaper′, where A=−g00=Π/E. For ds²=−A dt²+B dr²+r²dΩ², the circular radial geodesic equation instead gives Ω²=A′/(2r). In the weak field ΦN=(A−1)/2, the negative of the paper’s potential. The notebook derives the Christoffel terms rather than assuming this relation.

For the Schwarzschild limiting case A=1−2m/r, the paper’s prescription gives **v²=−m/r**; the metric gives **vcoord²=+m/r**. The local static speed is rA′/(2A), with the same sign.

**Fix:** Use ΦN=c²(A−1)/2 for a metric-derived Newtonian force and propagate that choice through rotation and Jeans equations. If Φpaper is intentionally the negative of ΦN, change its force law and Jeans sign accordingly. A name change alone does not resolve both prescriptions.

### D08 — A flattening potential is not a flat rotation curve
**Confirmed mathematical error · major · high confidence**  
**Source:** §§7.4–7.5, p. 17; notebook §8.

The text states “Flat rotation curves arise when:” and displays γδ+ηζ≈2. Under the preceding constant-rate, finite-mass outer approximation, R=Π/E∼Cr^−p and

\[
v^2=-rR'/2=(pC/2)r^{-p}.
\]

Thus p=2 gives **v∝1/r**, not constant nonzero v. At p=0 the leading pure power gives zero speed. A constant potential has zero radial force.

**Fix:** Replace the flat-curve claim with its actual declining power law. If a finite-radius flat-speed window is intended, specify and test a ratio approximately of the form C−2v0²log(r/r0) under the paper’s force convention. It cannot remain positive out to arbitrary radius; see the nearby no-go proof below.

### D03 — Monotonic estrangement does not remove the drift term
**Unsupported general implication · major · high confidence**  
**Source:** §6.3, p. 15; notebook §2.

The text says the second term vanishes where the quiet scalar evolves monotonically and DKL is locally extremized along the interaction direction. At an actual stationary point in the same coordinate, Dφ=0 does remove aa′Dφ. Monotonicity alone does not, and updating at discrete pulses does not establish stationarity throughout the between-pulse interval. Also, ξ-stationarity and φ-stationarity require their coordinate relation.

For φ=e^τ, a=φ and Gaussian KL D=φ²/2, the drift term is φ², nonzero everywhere on this monotone branch.

**Fix:** Retain aa′Dφ, or restrict the equation explicitly to points satisfying Dφ=0 or a′=0. State how pulse/reset matching is handled before extending the restriction to an interval.

### D01 — Temporal minus sign is additional geometric structure
**Incompatible prescriptions unless qualified · major · high confidence**  
**Source:** §§2.2–2.3, p. 6; A.3, p. 48; notebook §1.

The general definition gμν=∂μ∂νD has no temporal sign; the next subsection uses g00=−Dττ. Appendix A inserts the minus sign after obtaining a positive pullback. A positive-definite Gaussian KL Hessian cannot become Lorentzian by a real invertible coordinate map.

**Fix:** Introduce the Lorentzian structure as a separate postulate or construction, and specify temporal/mixed components consistently rather than describing the sign as a consequence of the unsigned Hessian definition.

### D04 — Hessian reparameterization omits a first-gradient term
**Confirmed away from stationary points · major · high confidence**  
**Source:** §2.2; A.1, p. 47; A.7, p. 49; notebook §1.

For a scalar D and coordinate ξ(u),
\[
\frac{d^2D}{du^2}=D_{\xi\xi}\left(\frac{d\xi}{du}\right)^2+D_\xi\frac{d^2\xi}{du^2}.
\] Appendix A retains only the first term. That first term is a valid metric pullback, but is not generally the raw Hessian in the new coordinate. For D=ξ²/2 and ξ=u², the raw second derivative is 6u² and the pullback is 4u².

**Fix:** Distinguish the metric pullback from a new raw Hessian; retain Dξ ξ″ when differentiating the scalar, or explicitly restrict to stationary points. A covariant Hessian would require a connection that is not specified here.

### D05 — Appendix A assumes the mapping needed for its conclusion
**Missing assumption and normalization · major · high confidence**  
**Source:** A.2–A.3, p. 48; notebook §4.

The appendix asserts ξ̇∝1/√E. With ξ̇=k/√E, the pullback is k²Π/E, not Π/E until k²=1 is fixed. E=βa and φ̇=a require dξ/dφ = k/(√β a^{3/2}), a specific differential relation not implied by monotonicity. If ξ=φ, βa³=k²; a variable-rate identity is not obtained.

**Fix:** Add the explicit coordinate-map assumption and normalization, distinguish Dξξ from Dφφ, and label the result a conditional construction. Do not present Appendix A as an independent derivation from monotonicity alone.

### D06 — Reparameterization invariance needs transformation rules
**Unproven as written; simple fixed-constant counterexample · major · high confidence**  
**Source:** A.7, p. 49; notebook §4.

The text says: “The identity is invariant under reparameterizations of ξ and ϕ, ensuring that observer-dependence is physical, not gauge-artificial.” Replacing φ by qφ with ξ fixed sends a to qa and E=βa to qE if β is fixed, while Π=Dξξ is unchanged. The proposed lapse then changes by 1/q. A nonlinear ξ change also invokes D04.

**Fix:** State transformation laws for β, the coordinates, capacity and expansion, and show the complete invariance calculation. Appropriate compensating transformations might make a revised construction invariant; the current definitions alone do not establish it.

### D09 — Inner and outer limits omit required hypotheses
**Conditional-limit omissions · major · high confidence**  
**Source:** §7.4, p. 17; notebook §§7–8.

The small-radius claim E≈E0 requires r≪rs in addition to the displayed r≪rc, and requires the rate factor a^λ≈1 or an explicit normalization absorbing it. At large radius both transition scales must be exceeded. If Mb∼r^m and a∼r^q, the actual ratio exponent is

\[
p=\gamma\delta+\eta\zeta+\lambda q-hm.
\]

**Fix:** Add the missing scale/rate/mass assumptions immediately before the asymptotic formulas, or use the generalized exponent. The two limits cannot justify claims independently of the unspecified rate field.

### D10 — Regular baryonic centers can give negative speed squared
**Confirmed counterexample for the displayed model · major · high confidence**  
**Source:** §§7.2–7.4; §9.1; notebook §§7–8.

With a regular Plummer center Mb∼r³, h>0, finite nonzero rate and the stated positive transition exponents, R∼Cr^3h. The paper’s own prescription gives v²∼−3hCr^3h/2<0. The notebook confirms the sign with an exact illustrative full hybrid profile and finite differences, not only an asymptotic argument.

**Fix:** Check v²≥0 throughout every modeled domain and specify the rate or correction terms that would alter the central behavior. Do not claim that the displayed inner limit automatically reproduces baryon-dominated rotation curves. Revisit the force convention alongside D07.

### D11 — High expansion does not by itself give flat spacetime
**Limit interpretation not supported by the displayed lapse · major · high confidence**  
**Source:** A.5, p. 48; notebook §8.

The high-expansion limit is described as “Flattened geometry, decoherence-dominated regimes.” At fixed Π, E→∞ sends g00=−Π/E to 0, not the Minkowski value −1. With a fixed nonsingular spatial block, the limiting determinant vanishes. Full curvature cannot be calculated from this component alone; the metric elsewhere could change too.

**Fix:** Replace the flat-geometry implication with the actual lapse limit and supply a complete metric before making curvature claims. R=1 gives the usual temporal normalization; it is not by itself a transition theorem.

### D12 — Numerical fit and stress-test claims are not reproducible from this version
**Verification blocked, not a demonstrated bad fit · major · high confidence**  
**Source:** §§8.4–8.5, 9.4, 11; Data and Code Availability, p. 44; Appendix B, p. 50.

The paper points to “Table ??” for numerical fitted values. Appendix B contains parameter names/descriptions, five prior intervals, and qualitative sensitivities—not a numerical best-fit vector. The three correction functions are not defined. The PDF contains conceptual diagrams, not numerical rotation/dispersion data or stress-test samples. The title-matching Zenodo record lists only this PDF. Earlier cited repositories may contain additional materials; their absence is not claimed.

**Fix:** Supply the numerical vector, units, every prior and correction function, input data and uncertainty model, rate profile, numerical solver/boundary settings, and the actual stress-test outputs in a version-linked archive. Until then, retain only the verified arithmetic 214.73+147.81=362.54; no refit or goodness-of-fit verdict is established here.

### D13 — The written model has exact parameter degeneracies
**Confirmed for the displayed uncorrected law · major · high confidence**  
**Source:** §11.6, p. 26; notebook §10.

The text says “The hybrid law exhibits none of these pathologies” after listing strong parameter degeneracies. Yet the displayed forward model depends on amplitude through (P0/E0)M0^−h. Both (P0,E0)→(kP0,kE0) and (M0,P0)→(qM0,q^hP0) leave R and ratio-derived predictions unchanged. With a constant rate, λ affects only amplitude; at rate=1 it disappears.

**Fix:** Reparameterize in identifiable combinations or fix reference normalizations. If corrections or other observables break these invariances, define them and demonstrate the resulting rank rather than asserting absence of degeneracies.

### D14 — First-gradient and left-tail arguments do not prove basin stability
**Inference gap · major · high confidence**  
**Source:** §§10.3, 11.3–11.5, pp. 23, 25–26; notebook §10.

At an interior differentiable optimum, all first derivatives of χ² vanish, regardless of basin width. The notebook’s χ²=(θ−1)²/w² has zero gradient for every w, while its curvature is 2/w². Likewise a left-tail optimum can have an arbitrarily small successful prior volume: χ²=1+(θ/ε)² for θ uniform on [−1,1] has success fraction ε for χ²<2. This does not disprove the paper’s separately stated basin claims; those require the actual samples.

**Fix:** Report dimensionless perturbation responses or a scaled Hessian, and supply success-volume estimates with the sampling measure and uncertainty. Demonstrate connectedness and local basin behavior from data, rather than inferring them from an optimum’s tail position.

### D15 — Cross-domain threshold algebra is not a phase-transition proof
**Assumption rather than derived theorem · major scope qualification · high confidence**  
**Source:** §§13.4, 13.7, 15.4, pp. 31–37; notebook §§8, 11.

For E>0, Π/E>1 is equivalent to Π>E; inserting the stated material factors preserves that inequality. However, at R=Π/E=1 the displayed algebra only gives g00=−1 and Φpaper=0. It contains no resistance law, order parameter or dynamical stability change. A phase transition can be added by further physics, but is not derived by this threshold alone.

**Fix:** Label these thresholds as physical hypotheses and supply the constitutive dynamics and measurable observables needed to test each domain. Do not identify an algebraic equality with a demonstrated universal transition.

## Nearby results established instead of proof-assistant certification

No Lean/lake, Coq or Isabelle executable was available. No uncompiled formal file is presented as a verified proof. The requested alternative—extension to a nearby case—was used:

1. **Full-drift compatibility theorem.** For positive dimensionless E=a, the QSTF lapse equals −D″/E if and only if
   \[(E^3-1)D''+E^2E'D'=0.\]
   Subtracting the two lapse expressions and multiplying by −E proves the equivalence. This is exact and reversible for E>0. A nontrivial E>1 branch has D′=C(E³−1)^−1/3; substituting E=φ+2 verifies a varying-expansion solution. This local scalar solution is not asserted to be a KL divergence of any specified statistical family.
2. **Positive-ratio flat-speed obstruction.** Suppose R>0 eventually and −rR′/2 tends to v0²>0. Eventually −rR′/2≥v0²/2; integrating gives R(r)≤R(r0)−v0²log(r/r0), which must become negative. Therefore this force convention and a globally positive ratio cannot produce a nonzero asymptotically flat speed. Finite-radius approximate plateaus remain possible. The notebook verifies the exact constant-speed logarithmic solution and its limiting sign.
3. **Static spherical geodesic extension.** An explicit symbolic metric calculation derives circular frequencies and exposes the force-sign issue independently of the paper’s assumed Newtonian potential.
4. **Solvable isotropic Plummer extension.** The Jeans residual vanishes exactly for a self-consistent Newtonian Plummer potential; independent integration verifies radial dispersion and LOS projection, including R=0 and a far-field point. Anisotropic projection requires the factor 1−βJ(r)R²/r²; the paper’s stated isotropic formula is not erroneous for omitting it.

These are analytical arguments with computer-algebra checks, **not proof-assistant-certified theorems**.

## Reproduction and interpretation

Open `equation_audit.ipynb` in a Python Jupyter environment with SymPy, NumPy, SciPy, IPython and a Python kernel; run all cells in order. The delivered notebook already includes executed outputs. No network call is needed to rerun its mathematical tests. Versions used are printed in its first code cell. `execution_log.txt` provides the text output, and `provenance.json` records the pinned PDF URL/checksum and SHA-256.

The notebook distinguishes positive algebraic verifications from deliberately nonzero counterexamples. Numerical spot checks are not proofs or empirical validations. No missing observational data were synthesized, no reported parameter values were guessed, and no claim is made to have reproduced the Milky Way, Draco or 100,000-sample stress test.
