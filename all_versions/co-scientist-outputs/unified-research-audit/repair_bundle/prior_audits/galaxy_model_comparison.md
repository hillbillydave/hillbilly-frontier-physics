# Where the accounts diverge

## Main result

The strongest discriminants are **the radial force sign near a baryonic core** and **the outer rotation-curve slope**, not the paper’s qualitative observer-dependent interpretation. The printed capacity–expansion equations predict outward inner forces under the stated positive-exponent, constant-estrangement closure. Their stated outer condition `γδ+ηζ≈2` gives `v∝1/r`, not a flat rotation curve.

There is also an important source distinction: the linked v3.3 implementation uses a **different additive halo-speed law**, not the paper’s printed ratio potential. Its reported joint χ² can be approximately reconstructed, but that does not validate the manuscript’s equation-level derivation or its claimed dwarf Jeans calculation.

I simulated both operational versions separately against a Newtonian baryons-only control, Newtonian baryons plus an NFW halo, and isolated spherical MOND. All receive identical baryonic inputs within each synthetic experiment. **These simulations identify conditional predictions; they do not establish an observational winner or reproduce a 14-parameter posterior.**

## 1. What the paper is trying to explain

The central phenomenon is excess galactic kinematic support relative to the baryonic Newtonian force: spiral rotation curves and dwarf-spheroidal stellar velocity dispersions. The rival mechanisms are:

| Account | Mechanism used in this comparison | Source status |
|---|---|---|
| Baryons-only Newtonian control | Gravity from the specified visible mass | Control, not the paper’s main rival |
| Dark matter | Baryonic gravity plus a positive NFW halo | Precise representative of the paper’s explicit halo rival |
| MOND | `μ(g/a0)g=gN`, with `μ(x)=x/(1+x)` | Precise representative of its explicit MOND rival |
| Printed hybrid, H-P | `Φ=c²(1−Π/E)/2`; circular motion from its derivative | Equations transcribed from §§7.2–7.5 |
| Repository hybrid, H-C | Additive squared halo speed with two cores, growth, and taper | Separate executable model recovered from linked code |

The source is locked to April version DOI **10.5281/zenodo.19531294**, which matches the requested title. The supplied concept DOI currently resolves to a later installment. All page references below are PDF page numbers in the 53-page April paper.

## 2. Two algebraic discriminants precede numerical fitting

### A. Inner-force sign

Write `q=Π/E`. From the paper’s operational potential and velocity relation,

\[
v_c^2=-\frac{c^2q}{2}\frac{d\ln q}{d\ln r}.
\]

For a Plummer baryonic input, constant estrangement and the paper’s smooth transition factors,

\[
\frac{d\ln q}{d\ln r}
=\alpha\frac{3a^2}{r^2+a^2}
-\gamma\delta\frac{(r/r_c)^\gamma}{1+(r/r_c)^\gamma}
-\eta\zeta\frac{(r/r_s)^\eta}{1+(r/r_s)^\eta}.
\]

Near a finite-density core, the first term tends to `3α`, while the transition terms tend to zero. With positive `α`, **the paper’s `v²` is negative sufficiently close to the center**. Newtonian baryons, positive-density NFW, and the chosen MOND law give nonnegative inward force there. This is not removable by rescaling the hybrid amplitude.

A changing estrangement field can alter this result: an extra term `−λ d ln e/d ln r` enters the expression. Such a closure must be specified and independently constrained; it is not supplied by the numerical best-fit table in this paper. The result here applies to the declared constant-estrangement completion, not every imaginable observer-dependent extension.

### B. Outer slope

Section 7.5 (p.17) says that flat curves arise when `γδ+ηζ≈2`. But §7.4’s own asymptotic expression is `q∝r^(−n)`, with `n=γδ+ηζ`. Differentiating the printed potential gives

\[
v_c^2=\frac{c^2nq}{2}\propto r^{-n},
\qquad v_c\propto r^{-n/2}.
\]

Thus `n=2` means **a factor of two speed decline when radius doubles**, once the asymptotic regime is reached. A flat curve instead requires `dq/d ln r≈−2v_flat²/c²`, approximately a logarithmic ratio profile over the observed interval. A constant limiting potential is not the same as a constant circular speed.

This supplies an equation-level distinction even before nuisance fitting. The nominal simulation verifies `v(2r)/v(r)=0.50000000004` at sufficiently large radius.

### Other consistency limits

- **Metric versus force sign:** combining `g00=−q` with the usual weak-field metric gives a geodesic potential `c²(q−1)/2`, opposite to the printed operational potential. The simulation follows the latter literally; it is not a relativistic validation.
- **Chain-rule derivation:** §6.3 (p.15) writes the surviving expression as `−E²Π` and then concludes `−Π/E`. Those expressions differ by `E³` for nonzero Π. Appendix A instead assumes another interaction-coordinate mapping. The ratio can be studied as a postulate, but it does not follow from that displayed algebra without an additional relation.

These issues are reported separately from the numerical toy choices because parameter fitting cannot repair an algebraic identity.

## 3. Shared simulation conditions

The spiral-scale toy has a spherical Plummer mass `M=6×10¹⁰ Msun`, scale `a=3 kpc`. The dwarf-scale toy has `M=3×10⁵ Msun`, `a=0.22 kpc`. Neither is an observational reconstruction of the Milky Way or Draco.

The NFW normalization is set to a synthetic circular-speed anchor in each system: 200 km/s at 10 kpc, or 18 km/s at 0.3 kpc. Its halo scale radii are 20 and 1 kpc. MOND uses `a0=1.2×10⁻¹⁰ m/s²`, with no fitted normalization.

H-P uses `α=0.5`, `rc=rs=10 kpc`, `γ=η=2`, `δ=ζ=0.5`, constant estrangement, and no unspecified correction functions. Its amplitude is calibrated to the same spiral anchor and transferred unchanged to the dwarf. H-C uses the posted rounded joint parameter vector, but its baryonic force is replaced by the shared Plummer force. The original learned baryon curve is retained only in a separate source audit.

The unequal calibration freedoms are deliberate and explicit. The curves are **not equal-complexity fits** and cannot be used as a likelihood or information-criterion ranking.

## 4. Numerical discriminating predictions

Values below are deterministic forward predictions for the stated toy systems. “Invalid” means negative circular-speed squared, not a zero-speed prediction. H-C means its halo function combined with shared baryons, not its original learned-baryon fit.

| Condition / observable | Newton baryons | NFW + baryons | Isolated MOND | H-P printed law | H-C shared baryons |
|---|---:|---:|---:|---:|---:|
| Spiral, `v_c(30 kpc)` [km/s] | 92.06 | 183.84 | 187.64 | 131.37 | 92.14 |
| Spiral, `v_c(40 kpc)` [km/s] | 79.98 | 179.81 | 184.79 | 103.40 | 80.10 |
| Spiral, `v_c(100 kpc)` [km/s] | 50.76 | 159.99 | 179.46 | 43.67 | 50.77 |
| Spiral, `v(40)/v(30)` | 0.86885 | 0.97811 | 0.98478 | 0.78709 | 0.86940 |
| Dwarf, `σ_los(R=0.4 kpc)` [km/s] | 0.65 | 10.50 | 3.81 | Not evaluated¹ | 1.04 |
| Spiral, `v(4M)/v(M)` at 30 kpc² | 2.000 | 1.324 | 1.513 | 1.414 | 1.999 |

¹ H-P has outward force through much of this tracer, below 1.378 kpc. The chosen inward-attraction Jeans comparison is therefore not applied. In the spiral toy the force changes sign at 4.988 kpc.

² Baryonic size is fixed, and no halo or hybrid amplitude is recalibrated after multiplying mass by four. This is a model intervention, not a population-level galaxy scaling relation.

The separate CSV contains 27 contrasts, including 0.1-kpc domain failures, outer ratios, dwarf projected dispersions at three radii, and mass interventions. Its precision column divides the fixed prediction gap by three. It is an **illustrative required uncertainty**, not an observed detection significance.

### Which observations would actually separate the accounts?

**Inner kinematics with independently measured baryonic cores.** Under constant estrangement and positive capacity exponents, the printed law changes force sign; the other implemented accounts do not. This is the most structural discriminator within that closure. Unresolved cores, an added baseline force, or a new estrangement profile would require a different calculation.

**Extended outer rotation curves.** The nominal H-P ratio is 0.787 from 30 to 40 kpc, versus 0.978 for NFW and 0.985 for MOND. The paper’s prose prediction of 230 to 221 km/s (§12.7, p.29) is a ratio of 0.96087. That value is not reproduced by this nominal `n=2` example. It is not proven impossible over a finite interval: transition radii and exponents can be changed.

**Dwarf dispersions, jointly with nuisance constraints.** At projected radius 0.4 kpc the toy NFW–MOND separation is 6.69 km/s, and H-C–MOND separation is 2.78 km/s. These differences depend on the selected halo anchor. Applying them to actual satellite data requires an external-field-aware MOND calculation, common anisotropy treatment, and the same tracer membership and binary model. No conclusion about actual Draco follows from these toy numbers.

**Mass scaling does not by itself identify the framework.** H-P has `v∝M^(α/2)` at fixed shape. Choosing `α=1/2` yields the same fourth-root scaling as deep MOND, even though the radial laws differ. Reproducing a Tully–Fisher-like exponent alone therefore does not distinguish these mechanisms.

## 5. How much survives parameter variation?

The simulations include a restricted sensitivity study, with all ranges specified in the model document and the full draws in the bundle. These are not fitted posterior intervals.

| Family and intervention | Draws | Range of `v(40)/v(30)` |
|---|---:|---:|
| H-P: vary α, outer exponent and both transition radii; re-anchor each | 512 | 0.6510–0.9672 |
| NFW: vary halo scale radius 5–50 kpc; re-anchor each | 64 | 0.9205–1.0287 |
| MOND: vary `a0` from 0.8 to 1.5×10⁻¹⁰ m/s² | 64 | 0.9811–0.9865 |

The H-P and NFW envelopes **overlap**: a finite-radius decline near 4% is not unique to either account. H-P does not reach the MOND interval within this selected scan, but that separation is not a theorem over unspecified estrangement functions or all parameter bounds.

Every H-P draw has negative `v²` at 0.03 kpc in this experiment. The analytic inner limit explains this persistence. The restricted scan is not a reproduction of the paper’s claimed full 14-dimensional stress test.

## 6. What the repository does—and what can be reconstructed

The April paper’s Appendix B (p.50), inspected as both an image and a column-aligned table, lists parameter descriptions and five prior ranges. It does **not** provide numeric best-fit values for the printed law. Three proposed correction functions are undefined. The linked repository, however, supplies a different 14-parameter vector and a rounded joint-fit log.

Evaluating that logged vector against its 21 MW and 7 Draco input rows, using exactly the source’s learned MW baryonic curve and zero Draco baryonic curve, gives:

| Quantity | Re-evaluation from rounded vector |
|---|---:|
| MW direct-speed χ² | 57.379 |
| Draco direct-speed χ² | 305.152 |
| Sum | **362.531** |

The total is close to the advertised **362.54**. This is useful reproducibility evidence for that repository objective. Its components do not match the manuscript’s 214.73 and 147.81 (§§8–10); this calculation is not their reproduction. The repository’s separate logged MW-only and Draco-only fits are also different parameter vectors, not the components of its joint vector.

Three distinctions matter for interpretation:

1. **Learned baryons dominate the MW fit.** The default source learns `vf` and `Rf` from the velocity data rather than using the supplied baryonic column. With the logged vector the halo contribution peaks at only about 4.47 km/s across 0.03–300 kpc. Replacing learned MW baryons with the file’s fixed baryonic column, without refitting, changes MW χ² to about 3136.45. This is an intervention, not an optimized fixed-baryon fit.
2. **The dwarf observable changes.** The repository compares a model circular speed directly with a CSV speed column; it does not execute the manuscript’s Jeans dispersion calculation. The observational meaning of those CSV values was not independently established here.
3. **An exact amplitude degeneracy exists.** In the halo law, `ρ*→kρ*`, `Π0→Π0/k`, `Π1→Π1/k` leaves every predicted halo speed unchanged wherever the prior bounds permit. The numerical check confirms this to floating-point precision. A low-χ² left tail alone does not measure a successful prior volume or remove this degeneracy.

## 7. Related phenomena: predictions that are not yet identified

**Lensing.** In a specified weak-field metric `ds²=−(1+2Φ/c²)c²dt²+(1−2Ψ/c²)dx²`, nonrelativistic dynamics constrain Φ, while deflection also depends on Ψ. If one adds the assumption `Ψ=ηΦ` with constant η, then at the same Φ the deflection scales as `(1+η)/2` relative to the `η=1` case. The paper does not provide a closed galaxy-specific spatial metric or field equation fixing this relation. Its qualitative outer-lensing statement therefore does not determine a numerical rival prediction. No invented hybrid lensing curve is delivered.

**Observer interventions and pulsar clocks.** The paper does not specify a calibrated mapping from a physical change in observer channel, resolution, or pulse rate to the parameters of `Π(r)` and `E(r)` for a real source. Changing an arbitrary simulation parameter is not a prediction for changing an instrument. The lapse–force sign and normalization must also be resolved before interpreting a synthetic redshift.

**Coherence, slabs, and UPC scattering.** A threshold `Π/E≈1` does not specify transport coefficients, a critical temperature, or an event-rate/cross-section likelihood. Those outputs cannot be simulated uniquely from this paper. This is a limitation of identification, not evidence that the proposed phenomena cannot exist.

## 8. Reproducibility and next discriminating step

The archive contains the offline simulation script, pinned author source snapshot, source CSVs, provenance hashes, numeric outputs, sensitivity draws, and validation record. Checks include:

- Analytic hybrid force versus finite differences: maximum error relative to peak force `4.91×10⁻¹¹`.
- Reimplemented code halo versus the original function squared: maximum absolute difference `3.55×10⁻¹⁵ (km/s)²`.
- Isotropic Newtonian Plummer dispersion versus its analytic solution: agreement to the reported precision.
- Exact calibration anchors, outer-slope limit, and the code’s amplitude-rescaling identity.

The next useful step is to **choose which hybrid is the intended physical model**. For the printed law, specify the estrangement closure and resolve the potential–metric sign before fitting. For the repository law, freeze independently inferred baryons and implement the actual projected Jeans observable for dwarfs. Then use held-out outer radii or additional galaxies with common nuisance priors; do not use the synthetic anchor comparisons as evidence ratios.

See `model_specifications.md` for every implemented equation, parameter, unit, and intervention. Source links and external-model references are recorded there and in the archive.
