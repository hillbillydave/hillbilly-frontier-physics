# QSTF correction record and remaining requirements

**Status:** A corrected technical working draft has been prepared. This is a substantive reframing, not a cosmetic edit or a completed reanalysis. It requires author approval. The uploaded PDF remains unchanged.

## What changed

| Audit finding | Treatment in corrected draft | Status |
|---|---|---|
| 1. Inconsistent orphan coordinates | Preserved only as historical, inconsistent values; none selected as correct | Source record required |
| 2. Incorrect calendar date | Corrected to 20 January 2013 under a UTC-MJD interpretation; 12-hour interval stated | Calendar arithmetic fixed; source/time scale unverified |
| 3. Dependent temporal axes | Replaced independent 3-time geometry with the constraint T_Q = r_Q × span | Mathematical framing corrected |
| 4. Hann kernel | Corrected centered taper to normalized 1 + cos(πj/k); identified historical implementation uncertainty | Formula corrected; rerun required |
| 5. Reversed noise interpretation | Derived decreasing dependence on positive residual magnitude | Interpretation corrected |
| 6. Zero-boost ambiguity | Defined a = BOOST_FACTOR − 1; a = 0 is the baseline | Convention corrected; historical run unknown |
| 7. Curvature misidentification | Removed determinant-as-curvature and separated density morphology from metric curvature | Mathematical framing corrected |
| 8. Proper-time identification | Renamed computed duration T_Q and limited claims to a residual-based diagnostic | Unsupported physical inference removed |
| 9. Unit-dependent distances | Required dimensionless features, declared scaling, and sensitivity testing | Distances and clusters await reanalysis |
| 10. Uncomputed stability and fixed points | Removed proof, equilibrium, dynamical, and species claims | Unsupported conclusions removed |
| 11. Singularities and units | Specified positive denominators; offered an explicitly proposed floor; renamed accumulated residual statistic | Implementation choices pending |
| 12. Missing empirical support | Replaced asserted discoveries with reconstruction requirements and explicit evidential status | Data/code/catalog required |
| 13. Removal-test inference | Restricted interpretation to observational subset dependence | Interpretation corrected; controlled tests pending |

## Changes to the presentation

- **Title and abstract** — describe the quantity actually defined, rather than claiming measured physical proper-time dilation.
- **Technical structure** — replaces the repeated mathematical appendices with one consistent specification. Historical numerical outcomes are not silently carried forward as corrected results.
- **Personal material** — the dedication, author's note, and extended acknowledgments are not reproduced in this shortened technical replacement. They remain in the original PDF and can be restored in the author-approved version.
- **References** — all 11 original entries are retained with their wording and annotations, with paragraph wrapping normalized. No reference authenticity or metadata corrections are claimed.
- **Voice** — retains the quiet/listening framing without using metaphor as evidence.

## New proposals are not historical facts

The optional denominator floor, consistent application of that floor to the weight, and explicit feature-scaling and validation requirements are prospective analysis specifications. They have not been implemented or tested against the original data. No window size, floor value, boost value, reference level, or clustering seed was guessed.

The revised draft is shorter because unsupported empirical and geometric claims were removed rather than expanded into new untested theory. It does not demonstrate that the originally reported patterns are false.

## What to supply next

### Minimum for checking the orphan candidate

- **Source identity** — pulsar name and exact NANOGrav/EPTA release.
- **Input records** — the relevant `.tim` and `.par` files, including files referenced by INCLUDE directives, or a residual export with provenance.
- **Selection** — TOA flags, backend/receiver identifiers, original time scale, and the grouping rule that produced the reported interval.
- **Original calculation** — script/notebook, parameter values, units, and the unrounded ratio/duration/span record.

### Minimum for repairing the full empirical paper

- **Analysis code** — the implementation that generated the manuscript's results and its dependency versions.
- **Input manifest** — all selected sources and files, exact releases, and exclusions.
- **Configuration** — clipping, smoothing, gap treatment, quadrature, boost/reference parameters, and zero-value policy.
- **Computed outputs** — observation-level catalog, per-pulsar aggregation, transformed features, cluster settings/assignments/centroids, and anomaly distances.

A residual export can start the numerical checks if raw timing files are not immediately available. It should include `pulsar`, `group_id`, `mjd`, `residual_s`, and `backend`, plus units, time scale, release, and timing-fit provenance. TOA uncertainties and observing-frequency information should be retained when available for subsequent noise and matching analyses.

## Before a submission-ready version

1. Verify the historical implementation and agree the corrected numerical configuration.
2. Recompute the catalog; reject undefined groups and validate the coordinate identity on original records.
3. Re-evaluate backend comparisons and any outlier using declared scaling and controlled null tests.
4. Replace the provisional empirical sections only with generated results and uncertainty/sensitivity information.
5. Check reference metadata and relevance against the cited sources.
6. Obtain author approval of the reframing, restore desired personal material, and generate the final formatted manuscript.

**Not done:** no raw-data analysis, orphan identification, new observational result, bibliography verification, or change to the warp-bubble mini-app.
