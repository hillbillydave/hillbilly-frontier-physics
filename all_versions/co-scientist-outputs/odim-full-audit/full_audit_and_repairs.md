# Full audit and numerical repair

## Verdict

The accessible paper and implementation can be repaired into a **reproducible, observer-weighted feature-geometry analysis of nine published cross-section bins**. They do not currently establish emergent physical time, causal horizons, a CMS-derived Fisher metric or Kerr geometry. Those conclusions need additional models or evidence, not a change of signs or a software patch.

A new isolated implementation now passes **56 regression/property tests**. It retains the original calculation explicitly, adds symmetric exact ambient distances, integrates paths on the derived-feature surface, restores published uncertainties and records solver failures. No original paper, uploaded file or GitHub repository was overwritten or pushed.

**Important distinction:** the repaired default changes the mathematical object being calculated. It integrates a chosen path continuously in three independent proxy coordinates and rebuilds the derived features throughout. It is not a silently substituted value for the original coarse left-endpoint definition.

## Audit scope and reproducibility

- **Publication:** all 21 PDF pages of v1.0, version DOI [10.5281/zenodo.19393462](https://doi.org/10.5281/zenodo.19393462), reached through the requested concept DOI 10.5281/zenodo.19393461. The previous equation audit supplies the detailed transcription and 84 checks.
- **Code:** numerical behavior of the supplied functions, archived outputs, and static syntax/dependency inspection of all seven Python files at [commit 17d42ab6bdc7b8f73e602de9b0ddccfebcb70652](https://github.com/hillbillydave/time_engine/tree/17d42ab6bdc7b8f73e602de9b0ddccfebcb70652). All seven parse, but the stress suite imports a missing `time_engine_v2.py`. The source engine also executes data loading and output generation at import time and uses a local Windows input path.
- **Data:** direct retrieval of HEPData v1 Tables 2–4, checking all nine central values, bin boundaries, collision energy, statistical errors and systematic errors. These are corrected published cross sections, not detector event data.
- **Numerics:** symbolic identities, adaptive/fixed-order quadrature, symmetry, refinement, units, geometric inequalities, metric sweeps, 600 uncertainty replicas, 200 random path orderings, 200 yield-shuffle sensitivity runs, duplicate/overlap tests and local surface-path optimization.
- **References:** primary data provenance and selected identifiable reference metadata were checked. Several self-citations lack persistent identifiers; this is not a certification of every external paper's content or every bibliography entry.

The repair package includes offline data snapshots, SHA-256 provenance, reusable code, tests, reference results and commands. The companion notebook recomputes the central derivations/calculations and displays the recorded full-run experiments. The package reruns those experiments.

## 1. New provenance finding: identify the actual CMS measurement

All nine central values match **HEPData 10.17182/hepdata.156822.v1**, associated with **CMS-HIN-24-003**, *Measurement of D⁰ Meson Photoproduction in Ultraperipheral Heavy Ion Collisions*, [Phys. Rev. Lett. 136, 122303 (2026), DOI 10.1103/lckg-sdh9](https://doi.org/10.1103/lckg-sdh9), [arXiv:2509.08626](https://arxiv.org/abs/2509.08626).

This is an **inclusive photonuclear D⁰ measurement at 5.36 TeV**, including prompt and nonprompt contributions. It is not the coherent-production measurement at 5.02 TeV described in the audited paper's CMS citation. The code's numerical energy **5360 GeV is correct for these data**; changing it to match the erroneous reference would make the analysis worse.

The published observable is d²σ/(dy dpT), in mb/GeV. The D⁰ and anti-D⁰ contributions are averaged in the source normalization, and the photonuclear neutron-topology/event selection remains part of the measurement definition. The bin centers used by ODIM are arithmetic midpoints, not additional measured points.

Direct data APIs:

- Table 2: https://www.hepdata.net/record/data/156822/1817168/1/
- Table 3: https://www.hepdata.net/record/data/156822/1817169/1/
- Table 4: https://www.hepdata.net/record/data/156822/1817170/1/

The original preprocessing discards statistical and systematic errors. The repair retains both. The source CMS analysis states that each individual systematic source is correlated across bins, with uncorrelated statistical errors. Aggregate systematic error bars do **not** uniquely specify the full covariance: the per-source binwise components are needed. The repair therefore labels its alternative covariance scenarios as assumptions.

## 2. Define the mathematical objects before comparing results

Write q=Q², so q is the coordinate called `Q2`, not its square. Retain the original numerical reference conventions:

\[
q=p_{T,D^0}^{\,2}+1.3^2,\quad x=e^{-y}\sqrt q/5360,
\]
\[
F(x,q,\sigma)=\left(x,q,\sigma,\frac{\log(1+q)}{x+\delta},\frac{\kappa\sigma}{1+q},\frac{\Pi}{10^5}\right),\qquad\delta=10^{-12}.
\]

These are **author-selected proxy and feature definitions**. Terms such as log(1+q) implicitly require fixed numerical reference units. In particular, CMS discusses the parent charm-quark pT scale, whereas the original code inserts the D⁰ bin midpoint directly. Neither x nor q is a tabulated independent CMS measurement.

The embedding F has rank three wherever defined because its first three components are its inputs. Thus it describes a chosen three-input surface in a six-feature ambient space. Neither its smoothness nor its dimension is an empirical manifold reconstruction from nine points.

For each supplied metric g, the induced metric is

\[
G(U)=J_F(U)^Tg(F(U))J_F(U),\quad U=(x,q,\sigma).
\]

The repaired default uses the original bin order and linear interpolation in U between consecutive rows:

\[
L_O=\sum_k\int_0^1\sqrt{\dot U_k^TG_O(U_k(s))\dot U_k}\,ds.
\]

This choice is explicit, reversible and invariant under subdivision of the same U segments. It is still a chosen path through bins, not a chronological trajectory.

### Results of distinct constructions

| Construction | O1 | O2 | O3 |
|---|---:|---:|---:|
| Original left-endpoint sum | 74.098552 | 12674.443519 | 40071.897571 |
| Continuous ambient path, linear in all six original features | 54.645043 | 12672.059272 | 40072.399751 |
| Sum of ambient shortest distances between successive rows | 51.924949 | 12671.992972 | 40071.965136 |
| **Repaired default: continuous path on F(U), linear in U** | **52.413199** | **12672.722289** | **40074.505528** |
| Ambient shortest distance between first and last rows | 19.050101 | 2268.384063 | 7173.388261 |

These rows do not all describe the same path. In particular, the shortest ambient curves generally leave F(U). Their lengths are lower bounds for surface-constrained distances, not substitute surface distances.

Reversing the repaired default gives the same totals to numerical precision. Adaptive quadrature reports summed error estimates approximately 7.5×10⁻⁹, 5.8×10⁻⁹ and 1.2×10⁻⁷. Those are numerical error estimates, not interval-proof certificates or experimental uncertainties.

## 3. Repair and claim-disposition ledger

The first 13 IDs correspond to the earlier discrepancy list. Additional findings extend its scope.

| ID | Finding | Repair or disposition |
|---|---|---|
| D01 | Claimed discrete/continuous geodesic agreement fails; the source routine does no spline minimization | Separate exact ambient distance, feasible surface graph and exploratory local surface candidates; never equate them by assumption |
| D02 | Archived metric sweeps repeat a constant output despite active metric dependence | New immutable metric instances reach the actual calculation; deterministic and 100 random-weight sweeps change results |
| D03 | Noise perturbation changes sigma without consistently changing dependent features | Rebuild F and J for every draw and every integration point |
| D04 | Published configuration merges one input, not two | Test genuine disjoint-input union and duplicate-input union; reject conflicting or overlapping measurements |
| D05 | Left-endpoint functional depends strongly on traversal direction | Retain it as `legacy_cumulative`; repaired continuous path passes reversal and subdivision tests |
| D06 | MDS input distances depend on row ordering and violate triangle inequalities | Use exact transformed ambient distances; permutation/triangle tests pass; report embedding distortion |
| D07 | Raw second difference lacks h² normalization and is called a tensor | Require an explicit grid and use the nonuniform second-derivative formula; call it parameter-dependent, not a tensor |
| D08 | Integrated-sigma index sum is presented as a physical clock | Retain an explicitly labeled index integral; add the bin-area cross-section integral; neither is called a calibrated clock |
| D09 | Identical observers satisfy the printed horizon threshold everywhere | Add zero guard and report retrospective disagreement masks; causal claim remains unsupported |
| D10 | Six derived features are treated as independent dimensions | Use rank-three F and G=JᵀgJ; distinguish ambient geometry from induced geometry |
| D11 | Turning angle is treated as intrinsic curvature; zero tangents return π/2 | Use one-sided surface tangent angles; return undefined values for zero tangents and endpoints; no intrinsic-curvature claim |
| D12 | Metric scale/regulator/units are not controlled | Expose immutable metric parameters; test T[cg]=√c T[g] and consistent ambient unit transformations; physical scale calibration remains open |
| D13 | Fisher, Kerr and spacetime assertions lack supplied derivations | Keep metrics phenomenological; remove physical conclusions from replacement text; do not insert a negative g00 into a positive-definite information metric |
| D14 | Data citation describes a different process/energy | Correct provenance to CMS-HIN-24-003 and HEPData v1 at 5.36 TeV |
| D15 | D⁰ midpoint pT is substituted for a parent-charm scale without qualification | Retain it as a legacy proxy; expose multiplier and report an illustrative factor-two sensitivity, not an automatic unfolding |
| D16 | Concatenated pT/rapidity bins are treated as an observed temporal path | State path-order policy; test alternate orderings and within-pT-block paths; no chronological interpretation |
| D17 | Real measurement errors/correlations are absent from robustness claims | Restore all errors; propagate positive marginal-matched scenario draws; exact experimental systematic covariance remains unavailable |
| D18 | Several reference titles/identifiers are inaccurate or incomplete | Provide corrected primary-data and selected article metadata below; unresolved self-citations need author-supplied DOIs |
| D19 | Missing V2 engine and local input paths prevent full archived execution | Supply a clean offline engine with source/data hashes and 56 tests; the cause of the original V2 sweep failure remains unknown |
| D20 | Correlations/embeddings/stability are interpreted as physical validation without a discriminating test | Treat them as descriptive; include labeled sensitivity/null diagnostics without claiming calibrated p-values or causal evidence |

**Closure is not binary.** Numerical defects are repaired and tested; some interpretation problems are addressed by narrowing claims. No software test validates emergent physical time or reconstructs missing experimental covariance.

## 4. Geodesics: analytic baseline and a controlled attempt

All supplied ambient metrics are separable. For an entry gᵢ=aᵢ/(Xᵢ²+epsilon), use

\[
z_i=\sqrt{a_i}\operatorname{asinh}(X_i/\sqrt\epsilon).
\]

Constant entries use zᵢ=√bᵢ Xᵢ. This makes the ambient line element Euclidean, so ambient endpoint distances are exact Euclidean distances in z. SymPy and numerical tests verify the transformation and its limits. It proves ambient flatness, not surface flatness.

For O2 between the first and last rows:

| Quantity | Length |
|---|---:|
| Exact ambient lower bound | 2268.38406295 |
| Direct feasible surface curve, linear in U | 2272.14671089 |
| Complete undirected surface-edge graph | 2272.14671089, path [0, 8] |
| Best converged four-element local log-U candidate | 2270.11056645 |
| Shorter feasible eight-element candidate, **not converged** | 2269.08168681 |

All optimized curves remain on F(U), inside a declared endpoint log-coordinate box. The eight-element candidates hit 300 iterations. Their lengths were independently reintegrated with 128 quadrature nodes, but neither convergence nor global optimality is certified. The best feasible curve is only **0.03075%** above the exact ambient lower bound; this is a useful numerical bound, not a proof of the surface geodesic.

This replaces the old false agreement claim with quantities whose meanings and optimization status are stated.

## 5. Sensitivity and uncertainty findings

### Metric sweep

For the repaired surface path, O2 changes from **12672.5442903** at (a,b)=(5,2.5) to **12673.4340889** at (80,40). This particular sweep is weak because other weighted features dominate; it is not exact invariance. Scaling the entire metric by 16 multiplies length by four, as tested.

### Actual published measurement errors

There are 200 positive lognormal replicas in each scenario, seed 20261117. Their arithmetic means and marginal variances match the selected input moments exactly at the model level. The shared systematic latent model is an explicit surrogate, not the unavailable full CMS systematic covariance.

| Scenario | O1 length SD | O2 length SD | O3 length SD |
|---|---:|---:|---:|
| Statistical errors only | 0.3172 | 2.1992 | 6.9822 |
| Independent statistical and aggregate systematic effects | 1.8851 | 9.2897 | 29.4759 |
| Independent statistics, shared systematic latent variable | 0.3538 | 9.1281 | 28.8457 |

These are Monte Carlo scenario standard deviations, not official confidence intervals. All derived features are rebuilt. Every scenario was checked at 128 and 256 quadrature nodes. Full covariance matrices, quantiles and convergence discrepancies are in the results file.

### Path choice is scientifically consequential

Across 200 random bin orderings, O2 path length ranges from **6820.97 to 17903.50**, compared with 12672.72 for the original order. Summing only within pT blocks gives **7459.17**. Changing the order changes the path; it is not a failure of distance-matrix permutation invariance. These experiments show why arbitrary table order cannot supply observed chronological time.

The factor-two parent-charm-pT proxy scenario changes O2 length to **8673.53**, approximately **31.56% lower**. This sensitivity is much larger than the selected O2 weight-sweep change. It is not grounds to replace the original proxy with an asserted true value: proper kinematic inference would require a response/fragmentation model.

### Threshold regions depend on clock calibration

Raw repaired times still mark rows [5,6,7,8] for every pair. After independently normalizing each final time to one, O1/O2 and O1/O3 instead mark [1,2,3], and O2/O3 marks [1,2,3,4,5]. Neither mask is a causal horizon. Clock calibration changes the descriptive disagreement question.

### Embedding shape is not intrinsic curvature

Using exact ambient distances, normalized distance stress is about **1.06×10⁻⁵** in two dimensions and **5.23×10⁻⁶** in three dimensions. A low-distortion plot is available even though the ambient metric is flat. Ridges or arcs in a projection do not establish intrinsic surface curvature or hidden forces.

## 6. A physically interpretable quantity that can be retained

Over the union of the nine disjoint published bins,

\[
\sigma_{\mathrm{measured\ union}}=\sum_i\sigma_i\Delta p_{T,i}\Delta y_i
=14.7982\ \mathrm{mb}.
\]

The statistical uncertainty, treating the stated statistical errors as uncorrelated, is **0.9005 mb**. Aggregate-systematic scenarios give **3.4903 mb** for independent total-systematic bin errors and **4.0498 mb** for a single fully correlated linear total-systematic nuisance. These are alternative assumptions, not a reconstructed exact systematic uncertainty.

The integral preserves the source selection and D⁰/anti-D⁰ average. It is not a total over unmeasured phase space, detector count or time observable. Exact duplicate-bin union leaves it unchanged; naive concatenation would double count. Conflicting measurements are rejected until a covariance/combination model is supplied.

## 7. Reference corrections and editorial disposition

The replacement manuscript includes the verified primary measurement and HEPData DOIs. Additional identifiable corrections are:

- CMS JINST 9 (2014) P10009 is **“Description and performance of track and primary-vertex reconstruction with the CMS tracker”**, DOI [10.1088/1748-0221/9/10/P10009](https://doi.org/10.1088/1748-0221/9/10/P10009), rather than the shortened title printed in the audited paper.
- Klein and Nystrand, Phys. Rev. C 60, 014903 (1999), is **“Exclusive vector meson production in relativistic heavy ion collisions”**, DOI [10.1103/PhysRevC.60.014903](https://doi.org/10.1103/PhysRevC.60.014903).
- Guzey, Kryshen and Zhalov, Phys. Rev. C 93, 055206 (2016), is **“Coherent photoproduction of vector mesons in ultraperipheral heavy ion collisions: Update for run 2 at the CERN Large Hadron Collider”**, DOI [10.1103/PhysRevC.93.055206](https://doi.org/10.1103/PhysRevC.93.055206).
- The Advanced Photonics DOI [10.1117/1.AP.8.2.026002](https://doi.org/10.1117/1.AP.8.2.026002) resolves in scholarly metadata to **“Light–matter interaction in van der Waals heterostructures with Mie voids.”** That metadata check does not establish the proposed ODIM-to-holography bridge. The replacement technical core makes no such claim.

The self-cited ODIM/QSTF/Foundry entries and unspecified ScienceDaily item need complete version identifiers or URLs before their contents can be checked against the missing derivations. Search failure is not evidence that a work does not exist. The prior paper also contains repeated dedication text and list-only appendices; those are editorial issues, not substitutes for methods or results.

## 8. What still needs the researcher's decision or new material

1. **Scientific target:** retain a descriptive information-geometry study, or supply an independently testable physical-time hypothesis with units, calibration and a prediction not fixed by the definitions.
2. **Path policy:** justify a traversal of bins, or remove chronological language and study order-independent relations instead. No ordering in this dataset is an event-time history.
3. **Kinematics:** choose and justify the proxy/fragmentation treatment rather than inferring partonic variables directly from hadron bin midpoints.
4. **Experimental covariance:** obtain per-source binwise systematics or a covariance matrix from the source analysis before claiming complete uncertainty propagation.
5. **Geometry:** if intrinsic surface curvature is central, calculate it for the specified induced metric and test its sampling/model dependence. The repaired angles are not that calculation.
6. **Geodesics:** improve/refine the constrained optimization if a converged minimizer is needed; both eight-element attempts remain unresolved. No proof-assistant certificate or global minimizer is claimed.
7. **Missing source:** recover V2 to diagnose why archived sweeps were constant and reproduce the original stress suite itself.
8. **Manuscript acceptance:** the companion draft is a proposed replacement technical core, not a silently edited published article or a submission-ready certification.

## Practical recommendation

Retain the measured cross sections and the explicit observer-weighted geometry as a numerical construction. Replace the physical-clock, causal-horizon and metric-rigidity claims with the tested, conditional statements in the draft. Publish the repaired code and uncertainty assumptions alongside any revised manuscript, after deciding the kinematic and path policies. The current evidence supports that narrower paper; it does not yet support the original physical interpretation.
