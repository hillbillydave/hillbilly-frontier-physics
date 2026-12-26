# Candidate C-1 verification: what reproduces and what must change

**Author and Framework Developer:** David E. Blackwell  
**Computational input timestamp:** **20 November 2026, 05:00:34 UTC**  
**Base manuscript:** v4.8.1, preserved unchanged  
**Status:** Verified computational results and corrected proposed specification; not a completed physical construction, public registration or author-adopted amendment.

## Main result

**The static calculations reproduce. The pasted dynamical table does not.** All **51 compared static numerical entries**—selected homogeneous scores, the supplied three-sector score/retention table, uniform Gram spectrum/determinant and smearing ranges—match their quoted precision. All **10 compared overdamped-table entries** differ from direct calculation under the stated inputs.

The implementation passes **185 deterministic checks**, including exact quadratic-compression controls, covariance/projection identities, rank/degeneracy tests and analytic-versus-independent-ODE comparisons. These are separate from the monograph’s 218 existing checks; they are not pooled into a physical-validation count. A check can verify that a proposed cancellation is *not* a cancellation.

The unambiguous matrices, coefficient cases, profiles, numerical rank rules and ODE inputs were fixed before the first scoring run. The input hash is `c63ba2f049b69406214d11edfeea24bb8ed758ead0c8abf9502eb58a38b2c4ca`. The UTC record is a local computational chronology, not an externally certified preregistration. No settings were fitted to recover the supplied result table.

## 1. Correct the cancellation sign and preserve undefined scores

For the homogeneous fixture,

$$
M_D=(c_E-c_T)H+(3c_T+c_S)P.
$$

Therefore:

| Coefficients | Actual source | Raw alignment | Projected alignment | Retention |
|---|---|---|---|---|
| (1,1,−3) | 0 | Undefined | Undefined | Undefined |
| (1,1,0) | 3P | 0 | Undefined | 0 |
| (1,1,3) | 6P | 0 | Undefined | 0 |

The draft’s later parenthetical correction is right; its original Case 4 row is not. All three variants were recorded before evaluation so no conflicting case was quietly dropped.

The trace and mixed raw scores reproduce as **0.111009811740** and **0.288045761213**. Their projected scores equal one while approximately **88.8990%** and **71.1954%** of raw variance are discarded. This confirms the intended projection-bias witness, not physical source selection. In particular, the trace’s signed coefficient is −1 even though its squared projected score is one.

For a homogeneous unit-frequency canonical massive mode, the specification also needs **field mass one**, no normal-ordering subtraction, and the explicit pressure interpretation of S. The supplied three-state matrices follow under those assumptions. Forming quadratic operators before compression matters: squaring truncated q/p changes the top-level energy.

## 2. The supplied three-sector matrices are not yet a two-mode field construction

Their uniform covariance Gram eigenvalues reproduce:

$$
(0.125712293123,\;0.407646277852,\;1.189475703512),
\qquad \det G=0.060956048387.
$$

The centered raw channel Gram has rank three. The fixed centered polynomial projection space has rank two. There is no contradiction: projection can discard an independent raw direction.

For the mixed case the finite-set ranges reproduce as

$$
R_w^{\rm raw}=0.323667426162,\qquad
R_w^{\rm projected}=0.299857365662.
$$

However, the construction alternates among a tensor-product four-state space, a four-dimensional direct sum and a three-state sector model. Those are not interchangeable physical truncations. It also does not specify the field expansion and compression that produce the final matrices. A full-rank Gram matrix cannot supply that missing derivation.

The corrected proposal therefore preserves and verifies the matrices under the provisional label **FIXTURE-C1-2M-SYN**, explicitly synthetic. A genuine two-mode replacement still requires the actual oscillator content, vacuum/excitation subspace, frequencies, spatial mode functions, stress definition and compression map. In an x-only field, the proposed $\partial_x\psi\partial_y\psi$ channel vanishes; $T_{11}-T_{22}$ can instead be nonzero in a declared 3+1-dimensional construction. This is a specification issue, not evidence that every inhomogeneous candidate must fail.

The supplied profile vectors sum to three, not one. They can be treated as mean-one cell amplitudes with probabilities amplitude/3. The corrected specification gives a consistent optional three-cell *synthetic operator-kernel* interpretation. Directly substituting the normalized probabilities into the same linear matrix formulas rescales all channels, preserving normalized scores but changing Gram eigenvalues and determinant. The reported Gram values retain the original amplitude convention.

The computed $R_w$ is the maximum over the **three supplied profiles**, not a uniform bound over Gaussian windows, positions or any unspecified continuum class. Neither a retention threshold nor a smearing acceptance tolerance was selected.

## 3. Replace the overdamped norm and numerical table

**The monograph’s §14.3 is already correct:** its error constant is $\sup|\ddot u|$. The pasted specification instead defines a first-derivative norm. They differ:

$$
\sup_{[0,10]}|\dot u|=0.167874688402,\qquad
\sup_{[0,10]}|\ddot u|=0.14.
$$

The second value has an analytic envelope proof, supplied in the corrected specification. It is not merely the maximum of sampled values.

With $\tau=0.05$, $a=0.5$, $b(t)=0.2\sin(0.7t)$ and matched initial positions:

| Quantity | A: velocity mismatch 0 | B: velocity mismatch 0.5 |
|---|---:|---:|
| Correct T5-OD position bound | 0.014000000 | 0.040352314 |
| Computed maximum position error | 0.006873845 | 0.022384529 |
| Derivative bound at t=0 | 0.014757296 | 0.568155886 |
| Nondecaying term in derivative bound | 0.014757296 | 0.041109610 |
| Computed maximum derivative error | 0.006074185 | **0.500000000** |
| Time of maximum derivative error | 0.155861586 | **0** |

The B initial mismatch is exactly 0.5; a claimed supremum of 0.475793 cannot include t=0. No input was changed to make that earlier number fit. The nondecaying bound term is not an observed asymptotic floor.

The results use closed-form sinusoidal/transient solutions, stationary-point root finding checked under grid refinement, and independent DOP853 integration. The analytic solutions’ ODE residuals and initial conditions are checked. The computed extrema are numerical—not interval-arithmetic certificates—while the quoted all-time bounds follow from the existing theorem and the analytically justified acceleration constant.

## 4. What this work does not lock or establish

- It does not provide the missing physical embedding for the three-sector extension, choose a bath/GKSL generator or identify the scalar ODE coordinate with a quantum informational trajectory.
- It does not turn symmetrized-covariance contamination into a noncommuting steady-state entropy ratio. No new entropy/dynamics derivation was performed.
- It fixes one reference in each model, not a physical reference-selection law. No admissible K-neighborhood or reference-sensitivity constant was supplied for §12.15 / T4F-L4.
- It does not close continuum/truncation, state-reconstruction, T5 action/noise, T6 coupling, T7 gravity or T8 empirical obligations.
- It does not sign investigator declarations, access reserved measurement bodies, register a protocol or issue pulsar forecasts.
- It does not validate the unresolved `[cite: 550]`-style markers as references. The proposed text uses stable internal section citations instead.
- It does not overwrite or silently insert new results into the frozen v4.8.1 manuscript. Its title already explicitly uses UTC.

## Delivery and next decision

`corrected_specification.md` is a proposed replacement for the conflicting draft, not a silently adopted scientific lock. Detailed CSV outputs preserve defined/undefined distinctions; raw floating-point roundoff is not hidden. The reproducibility ZIP contains fixed inputs, UTC lock, scripts, expected results, comparison records and execution instructions. It was tested after fresh extraction using the installed dependencies, not in a clean installation or by an independent analyst.

**Author decision:** retain the verified three-sector matrices as an explicitly synthetic benchmark, or replace them with a fully specified genuine two-mode scalar-field compression before calling them a physical two-mode realization. The single-mode and corrected ODE results need not wait for that separate construction.
