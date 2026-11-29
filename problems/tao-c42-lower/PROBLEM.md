# Tao C42, Turán power-sum lower bound

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c42-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c42-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Take n complex numbers with largest absolute value one. Take the largest magnitude of their first n power sums. Minimise this quantity over the n numbers and call the infimum R_n. Improve the uniform lower bound on R_n, and thus the lower bound on its limit superior C42.

<!-- current:start -->
Current best: **C42 ≥ 0.501** · Jinhao Huang (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Atkinson established the early lower bounds, Biró reached one half and then proved a uniform strict gap using Newton identities. @rpinho made Biró's gap explicit as 2^−4096. Huang's covariance estimate gives 0.501 and uses the same first-escape method. [Biró and Atkinson sources](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/42a.md)

Submit rational `q` and `c`, positive integer `t_cells` and `z_cells` and a nonnegative integer `max_depth`. The checker tests Huang's Newton-identity and first-escape preconditions and covers the separation domain by outward-rounded bisection with integer endpoints. The argument from those inequalities to R_n > q is in the paper.

[Table](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/42a.md) · [Huang manuscript](https://doi.org/10.5281/zenodo.24502737) · [Open proposal #393](https://github.com/teorth/optimizationproblems/pull/393) · [Integer replay and credit](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/replays/c42-pr393)

Certificate data licence: [CC-BY-4.0 (Huang)](https://doi.org/10.5281/zenodo.24502737).

## What CI checks

CI verifies the numerical first-escape hypotheses and separation inequalities with rational enclosures. The implication for all R_n uses Huang's argument extending Biró's proof, as cited above.
