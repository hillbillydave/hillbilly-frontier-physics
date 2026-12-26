# Wideband FORMAT 1 metadata: generated report

**Status:** strict supported-format inspection only. No timing residuals, model evaluation or QSTF ratios are computed from .tim files.

- Timing files: 76; active TOAs: 24057; commented TOA-shaped rows: 6336.
- NTOA metadata matches: 76 of 76.
- File variants can overlap. NTOA agreement is not timing-model compatibility or independent-source validation.
- FORMAT 1 and paired flags are supported. INCLUDE, selection/time-changing directives and other unsupported active syntax fail explicitly; they are not silently ignored or executed.
- MJD is preserved as a finite Decimal string. TOA uncertainty and dispersion measure are NOT residuals.
- .par support is selected metadata only, not the full timing-engine grammar. Model-date differences are recorded and not silently certified.
- Actual wideband residual production still requires a validated timing engine, model conventions, ephemerides and clock resources.
- All parser errors identify file and source line. No output directory is published after failure.
