# Corpus-wide audit and change ledger

**Revision 1.1 — 17 November 2026.** The formal-bridge and terminal-state corrections below supplement, rather than retrospectively replace, the original verification records.

## Scope: the full-audit request remains partly open

This delivery supplies one consolidated working manuscript, an inventory of all **29 profile records**, and tested repairs. It does **not** certify every page, reference, dataset and original repository. All listed full texts were located, but several long papers received targeted review. Earlier detailed audits are carried forward as earlier work, not silently presented as newly rerun analyses. The inventory states the actual coverage.

Original publications and code were not overwritten or pushed. “Removed” below means removed from the working manuscript's established results, not deleted from the author's files. No automatic future continuation is implied.

## Retain, repair, add, remove

- **Retain:** the finite-observer research question, defined feature geometry, explicit residual statistics, declared effective models and peaceful-use intent.
- **Repair:** demonstrated algebra/sign errors, QSTF numerical input validation, source/version tracking, radial discretization and material-map inversion.
- **Add:** an operational measurement-channel example; a rank-two QSTF surface with actual induced curvature; ADM shift restrictions; a discrete energy law; application-specific acceptance tests.
- **Remove from established results:** physical-time detection, causal horizons from thresholds, independently derived universal gravity, demonstrated room-temperature material performance, light solidification, antigravity and physical FTL transport.
- **Preserve as open questions:** proposed physical connections that can be given independent measurements and discriminating tests. Common notation does not establish a shared mechanism.

## New findings actually checked

### Frontier III: numerical coefficients reproduce; printed operators disagree

The appendix was transcribed from PDF pp.12–16, excluding plotting. Its four rounded coefficient pairs on p.7 reproduce:

| Observer | Recomputed C0 | Recomputed C1 | Last logged model time | Terminal field time |
|---|---:|---:|---:|---:|
| Gaussian | 0.997880818 | 0.045640535 | 5.0 | 5.001 |
| Power-law | 0.999844488 | 0.004290338 | 5.0 | 5.001 |
| Exponential | 0.997895339 | 0.069483456 | 5.0 | 5.001 |
| Flat | 0.999752359 | 0.005097092 | 1.4 | 1.501 |

**Historical-table warning:** the table above reproduces the original published **last-logged** values, not current terminal-state results. The v1.1 manuscript §6.2 now reports coefficients recomputed from actual terminal fields, and `v1.1/bridge_verification.json` stores both states. The historical table is retained only to document the original reproduction.

Table values were checked against the page image and aligned layout. They are finite-window fit coefficients, not measured asymptotic charges. Early stopping uses logged diagnostics, and full-duration cases take an extra update after the last log. Final summaries should use the actual terminal state/time.

The p.6 stencil gives **10+2h²/r²** on u=r², rather than the correct radial Laplacian **6**. The different double-centered appendix operator gives **6+2h²/r²** in the smooth interior: it does converge on this test. Thus the appendix is not accused of implementing the incorrect printed stencil. Its checkerboard blind spot and boundary/energy adjoint properties are separate questions.

The replacement uses shared face fluxes and exact shell volumes. It gives 6 on all non-outer cells, including the origin. For its quadratic energy, backward Euler has a provably nonpositive energy decrement. This explicitly changes the discretization and time integrator; it does not reproduce every original trajectory. Backward Euler remains first order in time.

### Superconductivity: the printed point does not round-trip

The printed knobs give **Tc=299.351871 K** and **Jc=29,461,485.05 A/m²**, not the quoted approximately 295 K and 25,600,000 A/m². The knobs are rounded, so this does not prove that no nearby vector attains the targets.

The corrected inverse at fixed L=0 attains the separate target pair (295 K,25,000,000 A/m²) with **AB=0.29860089** and **Ceff=2.80529824**. This solves phenomenological equations; it does not discover a material. Four material controls map through three active combinations, with a null direction. The printed I variable does not enter the outputs.

### Other verified additions

The normalized QSTF surface (R,RS,S) has rank two and Gaussian curvature −1/(1+R²+S²)² for its selected Euclidean embedding. A binary-flip likelihood supplies a genuine observer-dependent Fisher metric. A common mixing channel decreases the tested KL divergence. Exact variation of the written Part II action differs from its printed equations. The new QSTF core rejects previously demonstrated invalid parameter combinations and conflicting equal-time summaries.

**Execution:** **44 named notebook checks** and **40 unit tests** pass. Some checks establish counterexamples to original claims. They are not 84 independent confirmations of physics. The prior CMS package retains its separate 56-test suite.

## Disposition ledger

| ID | Issue and source | Decision |
|---|---|---|
| U01 | Duplicate records and concept DOI drift | Pin original Frontier to .19531294; keep Part III .21973023 separate; flag metadata mismatch |
| U02 | ODIM-U claims universal entropy increase under channels | Replace with checked contraction example; no arbitrary time-derivative theorem |
| U03 | State/reference/support unspecified | Require normalized states and operational reconstruction/reference model |
| U04 | Dimensionless entropy compared with information density | Remove universal numerical bound pending volume/units/calibration |
| U05 | Raw scalar Hessian treated as a metric after nonlinear coordinate change | Use full chain rule and proper pullback |
| U06 | Positive information metric identified with Lorentzian spacetime | Separate geometries and state the proposed bridge |
| U07 | Undefined metric wave operator / nonsymmetric source | Do not adopt as a closed law; same-metric Levi-Civita □g vanishes |
| U08 | QSTF statistic called measured proper time | Rename TQ and RQ; seconds do not establish physical elapsed time |
| U09 | Centered Hann sign and boost baseline | Correct taper; zero added boost leaves inverse-residual weighting |
| U10 | Three independent QSTF time coordinates | Enforce TQ=RQ×span; supply checked rank-two surface |
| U11 | Determinant, angle or density Hessian called curvature tensor | Remove those identifications; distinguish intrinsic and ambient geometry |
| U12 | QSTF validation, duplicates and import side effects | New validated import-safe core; old parsers/exporters not all patched |
| U13 | Orphan species and cross-family ranking | Withhold discovery conclusions pending original event/model reconstruction |
| U14 | −E²Pi replaced by −Pi/E | Ratio is a separate postulate, not that derivation |
| U15 | g00, lapse, shift and proper-time factors conflated | Use ADM relation, square root and trajectory restrictions |
| U16 | Threshold interpreted as causal horizon | Remove causal conclusion without full metric and causal analysis |
| U17 | ODIM-U action signs, variation and energy-condition claims | Propose explicit minimal replacement; original full action audit remains open |
| U18 | Potential positivity and automatic Minkowski limit | Require stationary zero potential; GR need not be flat |
| U19 | Part II unnormalized entropy and negative one-term expression | Give normalized Bernoulli alternative, labeled a model change |
| U20 | Part II equations do not follow from written action | Supply exact compact variations before any new BVP solve |
| U21 | Part II indefinite radial gradients and generic 1/r claim | Withhold minimum-energy stability and generic massless-tail conclusions |
| U22 | Part III gradient inner product and printed/code mismatch | Specify weighted gradient; separate operators; conservative replacement |
| U23 | Part III forcing, asymptotic interpretation and stale logs | Preserve non-universal outcome; report source, terminal times and screening |
| U24 | Solar metric fixed before being “derived” | Reclassify as conditional GR consistency; parameter cancellation checked |
| U25 | Galaxy potential sign, outer slope and paper/code mismatch | Carry forward corrections; no common galaxy fit certified |
| U26 | CMS identity, rank, quadrature, sweeps and errors | Retain prior repaired pipeline with explicit assumptions/unconverged paths |
| U27 | Resonance dimensions, flat internal metric and frequency origin | Retain effective mechanics; distinguish 1 Hz and 2pi rad/s |
| U28 | Warp method label, prescribed 5c motion, physical energy | Retain verified reference PDE; no propulsion or spacetime energy-condition inference |
| U29 | Virtual vehicle prescribes thrust and ambiguous gravity offset | Keep control simulation; require physical momentum exchange/calibration |
| U30 | Kerr baseline lacks spin; step numbers called invariants | Keep analogy; require actual Kerr equations and invariant/converged events |
| U31 | Material forward point, inverse and identifiability | Repair algebra; remove demonstrated-material claim |
| U32 | Coherent/incoherent optics, “solidification,” photon force | Separate models and numerical geometry; remove unsupported load claim |
| U33 | Weather proxy units, clock precision and forecast evidence | Retain prospective forecast question; no new gravitational/attention effect established |
| U34 | Repeated introductions, dedications, unsupported priority statements | Consolidate narrative/acknowledgments; preserve source credits and unresolved references |
| U35 | License interpreted as science or universal legal certainty | Preserve peaceful-use intent and originals; no enforceability certification |
| U36 | Capacity-lag inequality treated as cosmic acceleration | Add constant-scale-factor counterexample; require actual cosmological field and light-propagation model |

## v1.1 bridge and closure dispositions

| ID | Change | Status / remaining boundary |
|---|---|---|
| U37 | Common measurement/feature interface, B1–B5 | A: checked algebra; B: selected channels/weights/calibration; C: unmeasured physical identification |
| U38 | Proposed metric-derived QSTF residual | B: define a separate optional S_geo with a time scale; C: equality with actual residual S unvalidated. Original observed-residual definition retained |
| U39 | General lapse constitutive map, B6 | B: positive normalized monotone map; identity remains default. C: information-to-gravity calibration and coupled constraints not closed |
| U40 | Proposed spatial-energy addition to spacetime action | D: proposed mixed-measure expression not accepted as an action. B: separate fixed-background two-field host supplied with explicit static-reduction factors |
| U41 | Radial host and original dissipative flow | A: flat static reduction and fixed-source energy balance checked. B: first-order gradient flow remains independent dynamics. C: field-dependent lapse/source coupling unresolved |
| U42 | Terminal diagnostics and original Part II equations | A: terminal coefficients recomputed without changing original integration histories; exact Part II variations rechecked. D: printed Part II equations and minimum-energy claims retired |
| U43 | Conditional application status and acceptance tests | A/B/C statuses stated per module; required observables/controls and rejection conditions supplied, not falsely reported as completed tests |
| U44 | Source titles, coverage and original Frontier retrieval link | W18/W28 display titles normalized; original catalog strings retained. Targeted-page locations and uncertified remainder listed. W03 link corrected to original version rather than Part III |

The supplement passes **20 targeted checks**, including counterexamples/limitations; it does not replace the earlier 44-check notebook, 40 core tests or 56 CMS tests. No complete original repository audit or new galaxy/material/atmospheric fit is claimed. H-C is designated for empirical continuation as a phenomenological operational baseline; the printed H-P force prescription is retired. This policy is not observational validation of H-C.

## Work still required for a complete all-paper audit

1. Read every remaining page and dependent figure/table in targeted-review sources. Availability is not completed review.
2. Obtain version-linked executable code/data for atmospheric, material, vehicle and Kerr claims; reproduce every reported number on actual code paths.
3. Vary the complete original ODIM-U action, including nonminimal/curvature/Fisher terms and state dependence. A new minimal sector is not completion of that calculation.
4. Patch and rerun the QSTF timing-input/export/report workflow, not only its numerical core. Wideband timing fits and original-event reconstruction remain separate.
5. Obtain covariance and calibrated observation maps; rerun fit/model-comparison studies on the same physical observables.
6. Verify the complete external bibliography and any retained priority claims. This consolidation does not complete a literature review.
7. Review contributor authorship and scientific changes. Existing licenses are not revoked or silently replaced; enforceability needs qualified legal review.

**Release recommendation:** use the manuscript as a working synthesis and test specification, not as a fully audited, experimentally unified or submission-ready theory. Its present contribution is the explicit separation of checked equations, model choices and missing evidence.
