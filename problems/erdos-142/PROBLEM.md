# Erdős #142, finite progression-free sets

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-142/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-142 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Let `r_k(N)` be the maximum size of a subset of `{1,…,N}` with no arithmetic progression of length `k` and positive step. The featured target is 69 points at `k=5, N=117`. This seed also accepts lower-bound witnesses beyond the frozen OEIS table ends for `k=3,4,5,6`. Every submission supplies a finite lower bound. [Erdős #142](https://www.erdosproblems.com/142)

<!-- current:start -->
Current best: **r_5(117) ≥ 68** · @rpinho, from the earlier finite-frontier packet. [Witness](best/r5-117.json)
<!-- current:end -->

| k | Last frozen OEIS row | Other lower bounds used by the checker |
| --- | --- | --- |
| 3 | [211 → 43](https://oeis.org/A003002/b003002.txt) | 215 → 44 and 227 → 45, Gasarch, Glenn and Kruskal |
| 4 | [142 → 58](https://oeis.org/A003003/b003003.txt) | 150 → 59, earlier @rpinho packet |
| 5 | [115 → 67](https://oeis.org/A003004/b003004.txt) | 116 → 68 and 117 → 68, earlier @rpinho packet |
| 6 | [147 → 95](https://oeis.org/A003005/b003005.txt) | 151 → 96, earlier @rpinho packet |

The table ends credit Fausto A. C. Cariboni. The finite enumeration lineage includes Samuel S. Wagstaff, Jacek Dybizbański, and William Gasarch, James Glenn and Clyde Kruskal. @rpinho’s earlier packet supplied the endpoint-based checker and incumbent witnesses. [Gasarch, Glenn and Kruskal](https://arxiv.org/abs/2501.01634) · [Earlier certificate collection](https://github.com/rpinho/math-certificates)

Submit a UTF-8 JSON file with three keys. Use integer `k`, integer `n` and an array of distinct integer `points`. The verifier checks endpoints and intermediate points. The size must exceed every recorded bound that applies at `n`, including witnesses at smaller intervals, by monotonicity. The format permits up to 5,000 points and `n ≤ 100,000`. An accepted witness says nothing about how large an optimal set is beyond its own size.

## What CI checks

CI verifies the points of a finite progression-free set and compares its size with the frozen lower bounds for that interval. Erdős #142 asks for an asymptotic formula for r_k(N) as N tends to infinity. This page offers finite lower-bound targets, and its certificates establish the reported bounds for their specified intervals.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 142](https://lefttosolve.com/p/Erdos142.erdos_142).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
