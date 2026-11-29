# Tao C70, reverse Brunn–Minkowski constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c70-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c70-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the dimension-free lower bound for the reverse Brunn–Minkowski inequality for centrally symmetric convex bodies, after independent volume-preserving relative linear positioning.

<!-- current:start -->
Current best: **C70 ≥ exp(1/(2e)) > 1.20194336847** · @rpinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Milman established finiteness. Patankar found the cube–ball construction and the 1.201927 lower bound. @rpinho optimised a Steiner term to obtain the asymptotic bound. Arhan Canli and Brendan Byrne replayed the arithmetic. [@rpinho's table entry](https://github.com/teorth/optimizationproblems/pull/259)

Submit a finite cube–ball witness with even integers `n` and `k` satisfying 0 < k < n ≤ 10²⁰, rational `normalized_side` and a rational `claim` of kind `finite`. The cube side is divided by the nth root of the ball volume. The retained Steiner term uses the k-dimensional ball factor. Exact log bounds and Robbins's factorial inequalities certify the term. A submission of kind `steiner-sum` with even n ≤ 1024 can instead use the sum of all even terms. Both compare the result it to the symbolic exp(1/(2e)) baseline.

[Definition and history](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/70a.md) · [Cube–ball derivation](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/c70)

## What CI checks

CI verifies the numerical comparisons for the normalized cube–ball Steiner terms. The lower bound for the reverse Brunn–Minkowski constant uses the cited optimal-position lemma for the cube and ball, and the analytic limit argument for the incumbent.
