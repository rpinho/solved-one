# Tao C1c, Barnard–Steinerberger autocorrelation constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c1c-barnard-steinerberger/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c1c-barnard-steinerberger path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a nonnegative integrable f with positive mass, divide the smallest value of its autocorrelation over shifts in [0,1] by the square of its mass. Improve the lower bound on the supremum of that ratio.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/1c.md)

<!-- current:start -->
Current best: **C1c ≥ 0.410378195722515456620** · @SeanSagait. [Source](https://github.com/SeanSagait/c1c-autocorrelation-certificate/blob/308005a40a6df640b4f2124ef7d812522b792f42/pwcert_p20_dps40_S120.json). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

I rebuilt the piecewise-polynomial witness from the spike and coefficients in the pinned artifact. The scorer checks the source’s stated threshold T minus its rational margin. Earlier lower-bound constructions are credited in the table to Barnard–Steinerberger, rozetyp, Dennis Koshta, Kristian Julsgaard, Arhan Canli and the Esc2026 contributor listed in the pinned table. Canli independently replayed the piecewise-polynomial record. [@SeanSagait data at 308005a](https://github.com/SeanSagait/c1c-autocorrelation-certificate/blob/308005a40a6df640b4f2124ef7d812522b792f42/pwcert_p20_dps40_S120.json)

The threshold uses the first 21 decimal places of the lower bound from the exact source certificate, rounded down at the submission checker’s precision. [Published claim](https://github.com/SeanSagait/c1c-autocorrelation-certificate/blob/308005a40a6df640b4f2124ef7d812522b792f42/README.md#claim)

## Submission

Submit `pieces`, 1 to 16 disjoint ordered intervals as [left, right, coefficients], and a positive rational `minimum`. A coefficient list gives the polynomial in x−left in ascending degree order, with degree at most 20. The function vanishes off the pieces. The checker certifies nonnegativity and checks the autocorrelation threshold on the entire lag mesh by exact integration and Bernstein subdivision, then divides by the square of the mass.
