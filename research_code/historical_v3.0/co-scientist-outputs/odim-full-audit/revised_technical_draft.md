# Observer-weighted path lengths in CMS D⁰ photonuclear cross-section data

*Proposed replacement technical core for the audited manuscript. Numerical methods and interpretations have been changed explicitly; this is not an edit to the published PDF. Author review is required. The uncertainty scenarios below are not official CMS confidence intervals.*

## Abstract

We examine observer-weighted feature geometry constructed from nine published CMS inclusive photonuclear D⁰ cross sections in ultraperipheral PbPb collisions at a nucleon–nucleon energy of 5.36 TeV. Three independent proxy coordinates are mapped to six features, and three phenomenological positive-definite metrics assign different lengths to a specified traversal of the bins. We distinguish the original finite-step functional from continuous path length and from shortest ambient distance. The original observer totals reproduce, but a continuously integrated path constrained by the derived-feature map gives lengths 52.4132, 12672.7223 and 40074.5055 in fixed reference-feature units. The ambient metrics admit separable coordinate transformations to Euclidean geometry. Their flatness does not establish flatness of the induced surface. Published statistical and systematic errors are retained and propagated under stated covariance scenarios. Metric sweeps, path-order tests and kinematic-proxy changes show that the results depend on analysis choices; exact metric rigidity is not supported. We interpret the constructed lengths and disagreement thresholds as descriptive diagnostics, without identifying them with calibrated physical time or causal horizons.

## 1. Data and provenance

We use Tables 2–4 of HEPData version 1, DOI 10.17182/hepdata.156822.v1, associated with the CMS measurement reported in Ref. [1]. These tables contain d²σ/(dy dpT) in mb/GeV for 2<pT<5 GeV with −1<y<1, and for 5<pT<8 and 8<pT<12 GeV in four unit-width rapidity bins spanning −2<y<2. The measurement is inclusive photonuclear D⁰ production, including prompt and nonprompt contributions, in the selected neutron-topology and rapidity-gap event sample. The source normalization averages D⁰ and anti-D⁰ contributions. It is not an exclusive coherent-D⁰ measurement at 5.02 TeV.

The nine cross sections are 2.15; 0.181, 0.197, 0.104, 0.041; and 0.0325, 0.0300, 0.0158, 0.0040 mb/GeV in the order listed above. We retain each bin's statistical and systematic errors. The source analysis treats statistical errors as uncorrelated and individual systematic sources as correlated across bins [1]. Aggregate systematic error bars do not uniquely determine the full covariance, so alternative dependence scenarios are identified as assumptions rather than reconstructed experimental covariance.

## 2. Feature construction

For comparability with the original implementation, we use arithmetic bin midpoints and the proxies

\[
q=p_{T,D^0}^2+m_c^2,\qquad x=e^{-y}\sqrt q/\sqrt{s_{NN}},
\]

with mc=1.3 GeV and √sNN=5360 GeV. These variables are inferred proxies, not additional measured columns. The CMS discussion instead refers to a parent-charm momentum scale and approximately half-momentum hadron fragmentation [1]. We therefore report a multiplier-two parent-pT scenario as a sensitivity check, not as an eventwise correction or unfolding.

Define U=(x,q,σ) and

\[
F(U)=X=(x,q,\sigma,\kappa,\Pi,C),
\]
\[
\kappa=\frac{\log(1+q)}{x+\delta},\qquad
\Pi=\frac{\kappa\sigma}{1+q},\qquad C=\Pi/10^5,
\]

where δ=10⁻¹². The formulas use numerical q values in GeV² and σ values in mb/GeV; the added constants and weights fix reference-unit conventions. The feature called κ is not a calculated Riemann curvature scalar.

The first three components of F are its inputs, so its Jacobian J has rank three. Six features therefore describe an analytically specified three-input surface in a six-dimensional ambient space, not six independent measured degrees of freedom. With an ambient positive-definite metric g, the induced metric is G=JᵀgJ.

## 3. Observer metrics and path functionals

The three metrics reproduce the original numerical weights:

\[
g_1=\operatorname{diag}\left(\frac1{x^2+\epsilon},\frac1{q^2+\epsilon},\frac1{\sigma^2+\epsilon},\frac{10}{\kappa^2+\epsilon},\frac5{\Pi^2+\epsilon},\frac1{C^2+\epsilon}\right),
\]
\[
g_2=\operatorname{diag}\left(\frac{20}{x^2+\epsilon},\frac{10}{q^2+\epsilon},1,0.1,0.1,0.1\right),
\]
\[
g_3=\operatorname{diag}\left(0.1,0.1,\frac{20}{\sigma^2+\epsilon},1,1,\frac{15}{C^2+\epsilon}\right),
\]

where ε=10⁻¹² in the fixed reference-feature conventions. These are phenomenological metrics. No likelihood for the CMS measurement is supplied that derives these weights as its Fisher information.

We retain the original finite-step definition for reproduction:

\[
T_O^{left}=\sum_k\sqrt{\Delta X_k^Tg_O(X_k)\Delta X_k}.
\]

It uses the departing-point metric and need not be reversal-invariant on a coarse grid. To define a continuous surface-path quantity, we additionally choose U_k(s)=(1−s)U_k+sU_{k+1} for 0≤s≤1 and integrate

\[
L_O=\sum_k\int_0^1\sqrt{\dot U_k^TG_O(U_k(s))\dot U_k}\,ds.
\]

Every derived feature is rebuilt along the path. This is a declared interpolation and ordering policy; the sequence of cross-section bins is not a measured temporal trajectory. The lengths have reference-feature units, not seconds. A metric rescaling g→cg gives L→√c L, so raw cross-observer length ratios require calibration before physical interpretation.

## 4. Exact ambient geometry and constrained paths

For a separable positive metric diag(gᵢ(Xᵢ)), define zᵢ=∫√gᵢ(u)du. Then ds²=Σdzᵢ². For gᵢ=aᵢ/(Xᵢ²+ε), this is

\[
z_i=\sqrt{a_i}\operatorname{asinh}(X_i/\sqrt\epsilon),
\]

while constant metric entries give linear transformations. On the product coordinate domain, the Euclidean straight line in z minimizes ambient length. Thus the supplied ambient metrics are flat and their endpoint distances are available without a nearest-row metric approximation.

This result does not imply that F(U) has a flat induced metric. Ambient minimizing curves generally leave F(U). We therefore distinguish exact ambient lower bounds from feasible surface curves, graph paths and locally optimized candidates. The complete undirected surface graph assigns each edge the integrated length of F((1−s)Ua+sUb), rather than a directed departing-point weight.

For O2 between the first and last rows, the exact ambient lower bound is 2268.384063. A direct feasible surface curve and its complete-graph path have length 2272.146711. A converged four-element local log-U optimization gives 2270.110566. An eight-element feasible curve has length 2269.081687 but reaches the iteration limit; neither convergence nor global minimality is claimed. All optimization domains and statuses are retained in the numerical results.

## 5. Diagnostics and uncertainty treatment

Local angles are computed from the one-sided surface tangents evaluated at a common point under the chosen metric. Endpoints and zero tangents are undefined rather than assigned artificial curvature values. These angles are not intrinsic Riemann curvature.

For an explicitly chosen parameter grid, we report normalized nonuniform second differences of accumulated length as parameter-dependent diagnostics, not a time-curvature tensor. A half-maximum pairwise-disagreement mask is reported only as a retrospective superlevel set, with a guard returning no detections when the disagreement is zero. It defines neither a causal cone nor a physical horizon.

The original trapezoidal sigma accumulation is retained only with an explicit index measure. An independently interpretable observable is the integral over the union of the measured bins,

\[
\sigma_{union}=\sum_i\sigma_i\Delta p_{T,i}\Delta y_i.
\]

It preserves the source normalization and is not a detector count or a calibrated clock. Exact duplicate bins are removed under a documented set-union policy; overlapping or conflicting estimates are rejected unless a statistical combination model is supplied.

Uncertainty sensitivity is explored using 200 positive, marginal-matched lognormal replicas per scenario, with seed 20261117. We consider statistical errors alone, independent aggregate statistical/systematic errors, and independent statistics with a shared systematic latent variable. The latter two are covariance assumptions, not official experimental uncertainty models. Derived features are rebuilt for every replica. Fixed-order quadrature is checked at 128 and 256 nodes.

## 6. Results

The original finite-step totals reproduce as 74.098552, 12674.443519 and 40071.897571. The chosen continuous surface path instead gives **52.413199, 12672.722289 and 40074.505528**. Reversal and subdivision of the same surface segments preserve these integrated lengths within numerical tolerance.

The repaired O2 metric sweep changes the continuous path length from 12672.544290 at weights (5,2.5) to 12673.434089 at (80,40). This is small sensitivity, not exact invariance. All 100 random settings are passed to the computation rather than returning an unchanged stored total.

For statistical errors alone, the length standard deviations are 0.3172, 2.1992 and 6.9822 for O1–O3. Under independent aggregate systematic effects they become 1.8851, 9.2897 and 29.4759; under the shared-systematic-latent scenario they are 0.3538, 9.1281 and 28.8457. These are scenario distributions, not confidence intervals derived from a complete CMS likelihood.

Path policy and kinematic mapping have larger effects than the selected metric sweep. Across 200 random bin orderings, O2 length ranges from 6820.97 to 17903.50; summing paths only within pT blocks gives 7459.17. The illustrative parent-pT multiplier-two scenario gives O2 length 8673.53. These tests measure analysis-choice sensitivity, not temporal variability of collision events.

The measured-bin cross-section integral is **14.7982 mb**, with an uncorrelated statistical uncertainty of **0.9005 mb**. Alternative aggregate-systematic assumptions give 3.4903 mb for independent bin errors and 4.0498 mb for a single fully correlated linear nuisance. They are not a unique reconstruction of the missing systematic covariance.

The raw disagreement masks still select the final four rows. Independently normalizing each observer's final accumulated length to one changes the masks, demonstrating their dependence on clock-scale conventions. Exact ambient-distance embeddings have low projection stress even though the ambient metric is flat; embedding arcs are not evidence of intrinsic curvature.

## 7. Discussion and conclusion

The data support a reproducible construction of observer-weighted feature lengths once the mapping, metric scale, path and integration rule are specified. They do not by themselves identify those lengths with physical time. Numerical stability under a selected perturbation is distinct from invariance under metric changes or validation of an emergent-time interpretation.

A stronger physical analysis would require a justified kinematic response model, a path or order-independent prediction tied to an observable, full experimental covariance information, and a physical-time calibration if temporal claims are retained. Intrinsic surface curvature, if central to the interpretation, must be computed for the induced metric rather than inferred from turning angles or embeddings. Kerr and holography extensions are outside the verified results presented here.

## References and reproducibility sources

[1] CMS Collaboration, “Measurement of D⁰ Meson Photoproduction in Ultraperipheral Heavy Ion Collisions,” *Physical Review Letters* **136**, 122303 (2026), DOI: https://doi.org/10.1103/lckg-sdh9; arXiv: https://arxiv.org/abs/2509.08626; analysis identifier CMS-HIN-24-003.

[2] CMS Collaboration, HEPData record for CMS-HIN-24-003, version 1, https://doi.org/10.17182/hepdata.156822.v1, Tables 2–4.

[3] D. E. Blackwell, “Observer-Dependent Information Metrics and Emergent Time in CMS D⁰ Production Data,” v1.0 (2026), https://doi.org/10.5281/zenodo.19393462. Original implementation pin: https://github.com/hillbillydave/time_engine/tree/17d42ab6bdc7b8f73e602de9b0ddccfebcb70652.

The accompanying numerical repair package contains the offline input snapshots, source hashes, stated scenarios, local-optimizer diagnostics and 56 passing regression tests. It does not claim proof-assistant certification or author/CMS endorsement.
