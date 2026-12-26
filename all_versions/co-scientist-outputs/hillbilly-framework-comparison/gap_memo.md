# Gap memo: observer-dependent information geometry

**Review date:** 17 November 2026  
**Companion:** [cross_referenced_matrix.xlsx](cross_referenced_matrix.xlsx), with Models, Criteria, Gaps, Code audit, Sources, and Replay sheets. IDs below match those sheets.

## Decision summary

The paper belongs to **observer-dependent information-geometric/emergent-spacetime frameworks**, with a second, operational layer of **baryon-associated galactic-dynamics phenomenology**. Its closest mathematical comparators are Fisher/divergence geometry and information-geometric geometrodynamics; its closest empirical comparators are MOND/RAR laws and baryons-plus-halo models. Thermodynamic gravity is a conceptual comparator, not an interchangeable fitting model. The superconductivity, engineered-media, and UPC sections require separate experimental criteria; a shared ratio notation is not evidence of a shared physical mechanism.

**One important result survives a direct replay:** the public galaxy implementation gives joint χ² = **362.543870**, reproducing the reported 362.54. **The interpretation does not survive unchanged:** the replay partitions this into **57.394874 for the Milky Way and 305.148996 for Draco**, not the target paper’s 214.73 and 147.81. The seven Draco predictions are only **0.62–1.62 km/s**, against the repository’s **16.0–18.4 km/s** inputs. Thus numerical reproduction of the aggregate is not evidence of an acceptable joint physical fit. [H01, H02, C01–C05; G01–G03]

Before extending the universal-geometry claim, reconcile the equations and executable model, establish row-level data provenance, and fit Draco in observable dispersion space. These steps have higher priority than adding more domains.

## 1. Version identity and review boundaries

The supplied DOI, [10.5281/zenodo.19531293](https://doi.org/10.5281/zenodo.19531293), is a **concept DOI**. On review it resolves to the Part III record, whose metadata title still says Part II. The requested title belongs to the **12 April 2026 original, version DOI [10.5281/zenodo.19531294](https://doi.org/10.5281/zenodo.19531294)**. That 53-page PDF is the target [H01]. Part II, DOI .21881077 [H05], and Part III, DOI .21973023 [H06], are treated as later developments, not silently substituted for it.

The target, its hybrid-law precursor, ODIM, and the relevant sections of the Foundry and cross-domain papers were read directly. External entries explicitly indicate whether assessment rests on full text, abstract, or metadata. The QSTF v1/v2 papers [H10–H11], Realization Principle [H12], and generalized Foundry [H13] are included as linked foundational records, but their complete pipelines/derivations were not independently audited. Sources include workspace PDFs, Zenodo records, publisher/arXiv pages, and commit-pinned public code. The main-program PDFs are accessible through the H-source DOI links in the workbook; full PDFs of every external comparator were not downloaded. This is a purposive comparison, not an exhaustive or PRISMA-style review. CiteRight was attempted but returned malformed token-fragment claims; it was not used as evidence. No comparator fits were rerun. Only the galaxy fit was replayed; the Part III and cross-domain findings below are static mathematical/code checks.

## 2. Family and criteria inferred from the paper

| Comparison layer | Relevant models | Appropriate evaluation |
|---|---|---|
| Statistical geometry | Nielsen [R01]; Caticha [R02] | Define probability families, specify differentiation point/connection, prove covariance and explain Lorentzian structure. |
| Emergent gravitation | Jacobson [R03]; Verlinde [R04] | Separate assumed thermodynamic or informational inputs from derived field equations and mass normalization. |
| Galaxy phenomenology | MOND [R05], TeVeS [R06], NFW [R07], RAR fits [R10] | Same observations, baryon uncertainties, likelihood, parameter accounting, residuals, and held-out galaxies. |
| Observational benchmarks | SPARC [R08], RAR [R09], Wolf et al. [R11], lensing [R12–R13] | Distinguish global relations from individual fits; use dispersion observables for dwarfs and an explicit light-propagation model for lensing. |
| Cross-domain extensions | Blackwell channel [H07], Holagraph Slabs [H09], UPC diagnostics [H08] | Material-specific superconductivity tests; calibrated physical field measurements; predictive cross sections and uncertainty propagation, respectively. |

The workbook operationalizes these as E01–E10. They are review criteria, **not an author-reported score**. No single leaderboard is defensible across a mathematical derivation, a simulation, and an experimental measurement.

## 3. Blocking gaps

### G01 — Three different galaxy models are being conflated

The target [H01, §§7–9] defines capacity using enclosed baryonic mass and decaying radial factors, expansion using increasing factors, then computes velocity by differentiating their ratio. Its 14-vector includes three correction terms whose functions are not supplied.

The precursor [H02, §§3–5] instead uses two saturating capacity components, an expansion product, and an approximate halo velocity proportional to √(ρ⋆Π/E), added in quadrature to a learned baryonic law. The public code [C01, `halo_capacity_term`, lines 157–181] actually implements

`v_halo² = rho_star × core × halo_growth × taper × env`.

Because the precursor defines `E = halo_growth × taper × env`, the code multiplies by the named expansion factors rather than dividing by them. These are not equivalent discretizations of one documented equation. The code also has no input enclosed-baryonic-mass function in the halo term.

**Required test:** publish a versioned equation-to-function map with units, distinguish exact from approximate dynamics, and compare both velocity constructions pointwise over the fitted radial range. If expansion is redefined, state the redefinition. [E01, E02, E07]

### G02 — Reproduced χ², incompatible claims about fit quality

At commit `2e9c3c87797fd6d3aabc2b96d618601b46935c91`, the repository contains **21 MW rows at 5–25 kpc and 7 Draco rows at 0.052–0.520 kpc**. These are not the 0.1–100 kpc, 50–70-point MW compilation described in the precursor. Exact upstream row identifiers and preprocessing are absent from the two CSVs. This does not establish that the data are synthetic; it establishes that their provenance is unresolved.

The default `foundry` mode discards the supplied MW baryon column and estimates `v_f, R_f` from the same kinematics. Draco’s baryonic term is zero in the likelihood. Consequently, “only measured baryonic inputs” is not an accurate description of this executable run. [C02–C04]

The joint replay uses the original initial vector, original prior bounds, Nelder–Mead, and the original iteration/tolerance settings. Optimization reports success after 4,439 evaluations. Its Draco χ² alone exceeds the target’s reported 147.81. Even a deliberately loose upper bound on the code’s Draco velocities over all allowed priors implies **χ²_Draco ≥ 257.41** for these inputs, ruling out 147.81 for this code/data/bounds combination, independent of local-optimizer failure. Derivation: with `x=r/0.5`, capacity is at most `4[1−exp(−max(x,x⁴))]`, growth at most `1+2√(r/3)`, taper at most 1, environment at most 1.8, and ρ⋆ at most 2. Apply these velocity ceilings to the seven residuals. The workbook records the replay, parameters, hashes, and environment.

Nominally, 28 rows minus 14 fitted parameters gives χ²/(N−k) ≈ **25.90**. Boundary optima and non-identifiability mean this is not a calibrated goodness-of-fit test, but it certainly cannot support an unqualified “successful fit.”

**Required test:** release the actual publication inputs and per-point predictions, resolve the component χ² values, document systematics/covariance, and show a predeclared goodness-of-fit assessment. [E03, E04]

### G03 — Draco likelihood and plotting do not describe the same observable

The target [H01, §9] describes a Plummer tracer and isotropic spherical Jeans projection. The precursor [H02, §4] uses `v_c ≈ √3 σ_los` as a pseudo-rotation curve. The public implementation [C01] simply reads velocities; it solves no Jeans equation and supplies no tracer density, anisotropy, binary-star model, or membership likelihood.

Wolf et al. [R11] justify a mass estimator near the deprojected half-light radius under stated conditions, **not a universal pointwise conversion of every projected dispersion bin**. In addition, the public Draco decomposition and summary plotting functions add a nonzero learned MW-style baryonic curve, although Draco’s likelihood uses zero baryons. Some plotted curves therefore are not predictions of the fitted Draco likelihood. [C05]

**Required test:** fit σ_los(R) directly with tracer, anisotropy, membership, and binary uncertainties; make plots call the same prediction function as the likelihood. Repeat under tides, flattening, and external fields. [E04, E06]

### G04 — The lapse derivation has an algebraic discontinuity

In [H01, §6.3, p.15], the paper writes “−E²ΠO,” drops a first-derivative term, then concludes `g00 = −ΠO/E`. Dropping that term leaves **−E²ΠO**, not **−ΠO/E**. The two agree only under an extra restriction, such as E³=1 for nonzero ΠO, or changed definitions.

Appendix A [pp.47–48] obtains the ratio only after assuming `dξ/dτ ∝ E^(−1/2)` and adding a Lorentzian sign. The earlier Foundry paper [H04] instead imposes the ratio by a Lagrange multiplier. A constraint can define a consistent model, but it is not an independent derivation of the constraint.

**Required test:** provide explicit Pθ and Qθ, distinguish assumptions from conclusions, and show the same lapse follows in every formulation. [E01, E02]

### G05 — The claimed flat-curve asymptote does not follow

The target states `Π/E ∝ r^(−s)`, with `s=γδ+ηζ≈2`, and `Φ=(1−Π/E)/2`, `v²=rΦ′` [H01, §§7.4–7.5, p.17]. Direct differentiation gives **v² ∝ r^(−s)**, hence **v ∝ r⁻¹** for s=2, not a nonzero constant. A finite radial interval can still appear approximately flat, but that requires demonstrated fits and is not this asymptotic argument. The statement assumes the large-radius mass and estrangement factors behave as the paper’s displayed limit assumes.

There is also a sign-convention issue: for the usual weak-field convention `g00=−(1+2Φ_N/c²)`, the paper’s `(1+g00)/2` is `−Φ_N/c²`; using `+rΦ′` then needs reconciliation. With a Schwarzschild lapse it gives a negative circular-speed square under that convention.

**Required test:** derive circular motion from the declared line element, restore units, and test the Newtonian, flat-curve, and asymptotically flat limits separately. [E02]

## 4. Gaps that affect generalization and interpretation

**G06 — Fine-tuning and identifiability.** A best fit in the far-left tail of random prior draws does not prove a broad successful basin. The target reports 10⁵ mixed-strategy samples; the precursor and public code use 2,000 uniform samples, with no seed set in the galaxy stress test. There is an exact local scaling degeneracy: `rho_star→a rho_star`, `Pi0→Pi0/a`, `Pi1→Pi1/a` leaves halo velocities unchanged while bounds permit it. A 1% scaling check changed velocities by less than 10⁻¹⁵ km/s. Use identifiable parameter combinations, posterior/profile intervals, normalized local sensitivities, and prior-measure sensitivity. Record the actual success fraction and its sampling uncertainty. [C06–C07; E05]

**G07 — Generalization is asserted but not auditable.** H01 §12 names NGC 2403, NGC 3198, DDO 154, IC 2574, and Fornax, but contains unresolved figure references and no per-galaxy numeric χ² or residual tables. The target’s best-fit table lists meanings, not fitted values; it supplies ranges for only five parameters. The public galaxy tree has no held-out inputs for these systems. Freeze global parameters before testing full galaxies, not random radial bins. Compare to RAR/MOND and NFW with the same nuisance priors and likelihood. Li et al.’s reported 0.057 dex residual scatter [R10] is a useful benchmark, not a directly comparable score for the present MW–Draco fit. [E03, E06]

**G08 — Statistical geometry is not yet physical spacetime.** A general coordinate Hessian away from a stationary point is not automatically a tensor; its transformation includes a gradient term. Ordinary Fisher geometry is positive (semi)definite. Assigning a minus sign to one component does not by itself derive a causal Lorentzian geometry. Nielsen [R01] supplies the divergence/connection criteria; Caticha [R02] explicitly adds spacelike embedding and deformation-algebra consistency rather than treating four-dimensional statistical distance as a light cone. Operationally define observer changes, predict which observables remain invariant, and distinguish detector-dependent estimates from changed physical clock rates. QSTF metadata [H10–H11] reports timing-residual-based dilation and backend-dependent effects; these need comparisons against red/chromatic/instrumental-noise models, fixed preprocessing, source/backend holdouts, and an independent clock observable. Those companion pipelines were not replayed here. [E01, E08]

**G09 — Later gravity work narrows, rather than closes, the claim.** Part II explicitly requires external flux matching to fix C1=−2M. Its entropy definitions also need checking: `rho=Π/(Π+αE)` and `sigma=E/(Π+αE)` sum to one only when α=1, and `rho ln(rho/sigma)` alone is not the full binary KL divergence. Its action/appendices give different ratio-strain forms. A corrected variational analysis must precede a nonlinear solver claim. Part III reports positive C1 values (Gaussian 0.0456, power 0.0043, exponential 0.0695, flat 0.0051), not universal −2M. These are **reported**, not replayed here. The reduced energy is quadratic and separates f from E, with no mass variable; its equations are linear relaxation with prescribed observer forcing. It cannot test mass normalization absent from the model. The code fixes the outer values to one despite prose about free relaxation; its nested centered derivatives also differ from the printed stencil. Test residual convergence, mesh/time/domain dependence, fit-window sensitivity, and the discrete energy gradient. A mid-range 1/r regression is not proof of a true asymptotic 1/r tail. [H05–H06; E07, E08]

**G10 — UPC diagnostic agreement is partly built in.** The original CMS measurement is **photonuclear D⁰ production**, not a direct photon–photon-scattering or measured impact-parameter threshold result [R14, D03]. The public ODIM harness [C08] sets `K=ln(1+Q²)/(x+10⁻¹²)`, `Π=Kσ/(1+Q²)`, and `collapse=Π/10⁵`. Thus a rise of K at small x is programmed, and capacity and collapse are exactly proportional, not independent confirmations. These formulas differ from the paper’s derivatives of `ln E` and its `χ=K/(Π+ε)`. Restore the equation/code map and propagate correlated cross-section errors; test predictive residuals against NLO nPDF and CGC references on withheld bins or systems. No UPC code was executed here. [H08; E09]

**G11 — Room-temperature superconductivity is a model output.** H07 is explicit that it is phenomenological. It reports a design point near 295 K and 2.56×10⁷ A/m² at about 23.6 GPa, not an ambient-pressure sample measurement. Its code uses fixed polynomial/exponential coefficients, sets all four subchannels equal to AB, and accepts a geometric input I that does not enter the forward observables. Neither the target nor the inspected four-page paper reports a sample-specific transport/Meissner dataset. Fit actual materials with held-out conditions; measure zero resistance, magnetic response, and field/current/pressure dependence independently. [H07, C09; E10]

**G12 — Engineered geometry remains an experimental proposal in the target.** H01 §14 gives emitter-grid, coherence-control, and feedback architecture, but no measured metric, force, transfer function, or energy budget. A public Holagraph repository exists, but its tree is not evidence of constructed hardware; only its file listing was inspected here. Declare whether the measurable quantity is electromagnetic field shaping, an analogue effective metric, mechanical force, or gravitational curvature. Calibrate against conventional Maxwell/material models before claiming realized spacetime geometry or solid light. [H09, C10; E10]

## 5. Recommended test order and reporting gates

1. **Release gate:** reconcile H01/H02/C01; publish immutable inputs, parameter units, uncertainty definitions, and the exact publication run. Export objective-consistent per-point curves and component χ². [G01–G03]
2. **Mathematics gate:** repair the lapse chain, metric construction, weak-field sign, and flat-curve limit. State which relations are postulates. [G04–G05, G08]
3. **Inference gate:** remove exact redundant parameters, fit direct dwarf observables, profile nuisance parameters, and report uncertainty and fit adequacy rather than raw χ² alone. [G02–G03, G06]
4. **Prediction gate:** lock global parameters, then test whole held-out SPARC galaxies and several dwarfs. Report RAR scatter/residual trends and compare matched baselines. Lelli et al. [R13] show why radius-dependent residuals can discriminate models that share an asymptotic law; Brouwer et al. [R12] show that lensing agreement still depends on assumptions about light propagation and background cosmology. [G07]
5. **Relativistic/domain gate:** specify the spatial metric and matter/light coupling before lensing, Solar-System, cosmological, or strong-field claims. Keep UPC and materials results as separate studies until parameters are operationally calibrated across domains. [G08–G12]

**Supported conclusion now:** a public phenomenological implementation reproduces one reported aggregate objective, but that result does not validate the target’s derivation, component fits, claimed generalization, or universal cross-domain mechanism. The gaps are specific and testable; this review is not a claim that every possible observer-dependent information-geometric model is excluded.

## Source and replay notes

Full titles, authors, URLs, evidence depth, code revisions, and locators are in the workbook’s **Sources** sheet. H = author-program paper; R = external reference; C = code; D = dataset resource. G and E IDs index gaps and evaluation criteria. “Not reported” means absent from the inspected material, not proven nonexistent elsewhere.

The galaxy replay imported only the inspected source functions and ran the original joint objective; it did not execute plotting/export routines or modify the original repository. Python 3.14.4, NumPy 2.5.4, SciPy 1.18.1. The pinned commit postdates the April paper, so it is a present public reproduction candidate, not a verified snapshot of the publication environment. The full parameter vector and SHA-256 hashes are recorded in **Replay**. No new physical observations were collected.
