# ODIM numerical repair package 1.0

This is a clean, isolated repair implementation for the equations in David E. Blackwell, *Observer-Dependent Information Metrics and Emergent Time in CMS D⁰ Production Data*, version DOI **10.5281/zenodo.19393462**, and its linked repository at commit **17d42ab6bdc7b8f73e602de9b0ddccfebcb70652**. It does not modify that publication or repository. It is not an official CMS analysis.

## What is and is not repaired

The package provides symmetric exact ambient distances, a three-input derived-feature map and its Jacobian, quadrature along explicitly specified surface paths, a symmetric graph of feasible surface paths, and a local variational path experiment. It restores published measurement errors, rebuilds dependent features during perturbations, makes metric-sweep parameters active, handles zero-divergence and undefined-angle cases, and tests duplicate-bin merging.

The original numbers remain available through `legacy_cumulative`. Default surface-path totals are **different quantities**: they integrate continuously after rebuilding derived features. The default path is piecewise linear in U=(x,q,sigma), in canonical bin order. This is an analyst-selected traversal of nine cross-section bins, not a measured event history or physical time coordinate.

The code does not establish causal horizons, a CMS Fisher likelihood, Kerr geometry or physical clock calibration. The six-dimensional ambient metrics are flat under an explicit coordinate transform; the derived three-input surface need not be flat. Local optimized curves are feasible upper bounds, not certified global geodesics. Solver failures are reported, not hidden.

## Files

- `odim_fixed.py`: reusable, import-safe functions, input validation and geometry.
- `run_audit.py`: offline reproduction of the complete numerical repair audit.
- `test_odim_fixed.py`: 56 regression/property tests.
- `data/hepdata_table_2.json`, `hepdata_table_3.json`, `hepdata_table_4.json`: public HEPData v1 snapshots, including statistical/systematic errors and license metadata.
- `data/provenance.json`: original URLs, snapshot SHA-256 hashes and static audit of all seven Python files in the original repository.
- `reference_results.json`: reference run, including every local optimizer status, assumed uncertainty covariance, test log and source hashes.
- `requirements.txt`: minimum runtime dependencies; exact tested versions are in the reference result.

## Run without changing directories

From the extracted archive's parent folder, where `repair_package/` is visible:

```bash
python3 -m unittest discover -s repair_package -p 'test_*.py' -v
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 repair_package/run_audit.py --output rerun_results.json --runs 200
```

Use `--skip-optimizer` for a faster run. This omits the exploratory local geodesic candidates; it does not omit the exact ambient distances or the feasible surface graph. No network is needed. Pass an explicit `--output` path to avoid accidental writes. Running the module imports does not read input or write output.

The single-thread environment settings reduce numerical-library overhead; they do not change the model. Floating-point optimizer paths can differ across platforms. Do not require byte-identical JSON; compare central quadrature values at the documented tolerances, then inspect each solver status.

## Inputs and assumptions

**Measurement:** CMS-HIN-24-003, inclusive photonuclear D⁰ meson production in PbPb UPCs at **5.36 TeV**, including prompt and nonprompt contributions, HEPData **10.17182/hepdata.156822.v1**. This is not the coherent-production measurement at 5.02 TeV cited by the audited paper. The nine central values match the original processed table.

**Reference units:** x is dimensionless; q=Q² uses numerical values in GeV²; sigma uses mb/GeV. Original derived-feature formulas and the default numerical weights/regulators are retained to isolate numerical changes. Terms such as log(1+q) require these fixed numerical reference conventions. Merely changing feature units without transforming weights/regulators changes the model. `Metric.change_units` implements the ambient coordinate transformation consistently.

**Kinematic map:** default q=pT,D0²+1.3² and x=exp(-y)sqrt(q)/5360 reproduce the old proxy. The alternative multiplier 2 is an explicitly labeled sensitivity scenario informed by the CMS discussion of parent-charm momentum, not an eventwise correction or unfolding. Neither x nor q is an additional measured HEPData column.

**Uncertainty scenarios:** statistical-only; independent aggregate statistical and systematic errors; and independent statistics with a shared systematic latent variable. Positive lognormal surrogates exactly match the supplied marginal means and selected marginal variances. Shared-latent dependence is not an assertion that aggregate systematic covariance is known. CMS states that each individual systematic source is correlated across bins, but aggregate error bars do not uniquely determine its full covariance. Monte Carlo quantiles here are scenario distributions, not official confidence intervals. Seed: 20261117; 200 replicas per scenario by default.

**Integrated cross section:** sum sigma_i ΔpT_i Δy_i over the disjoint measured bin union. It preserves the source's D⁰/anti-D⁰ averaging and selected photonuclear topology. It is not a detector event count, a total over unmeasured phase space, or a clock. Exact duplicate bins are removed by `merge_bins`; conflicting duplicate estimates or geometric overlaps are rejected rather than silently averaged.

## Numerical conventions

- Adaptive surface-path quadrature defaults to relative and absolute tolerances 1e−9; its reported errors are numerical estimates, not rigorous interval certificates.
- Monte Carlo uses 128-node Gauss quadrature and is checked against 256 nodes; the run stops if relative disagreement exceeds 1e−6.
- Turning angles use one-sided surface tangents at a common point. Missing/zero tangents and padded endpoints are undefined (`NaN`, serialized as JSON `null`). They are not intrinsic curvature scalars.
- Second differences require an explicit increasing grid and use the nonuniform second-derivative formula. They remain parameter-dependent, not tensors.
- Disagreement masks are retrospective half-maximum diagnostics, with an all-zero guard. Both raw and final-normalized time-series diagnostics are reported. Neither is a causal horizon.
- Local path optimization uses log-U finite elements restricted to the endpoint log-coordinate box. This domain is a declared modeling choice, not an experimentally reconstructed manifold. Iteration-limit results remain feasible curves but are not converged optima.

## Source attribution

HEPData tables are CC0 1.0; their metadata and URLs are retained in the snapshots. The audited paper is CC-BY-4.0. The original GitHub checkout had no root license file in the inspected commit, so this package does not redistribute its original source tree. It supplies a new repair implementation with attribution to the published definitions. No endorsement by the author or CMS is implied.

Primary sources:

- Audited paper: https://doi.org/10.5281/zenodo.19393462
- Original code pin: https://github.com/hillbillydave/time_engine/tree/17d42ab6bdc7b8f73e602de9b0ddccfebcb70652
- CMS measurement: https://doi.org/10.1103/lckg-sdh9 and https://arxiv.org/abs/2509.08626
- CMS public analysis page: https://cms-results.web.cern.ch/cms-results/public-results/publications/HIN-24-003/
- HEPData: https://doi.org/10.17182/hepdata.156822.v1
