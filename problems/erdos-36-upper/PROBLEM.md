# Erdős #36, minimum overlap upper bound

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-36-upper/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-36-upper path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the upper bound on the asymptotic minimum-overlap constant for a partition of {1,…,2N} into two parts of size N. The overlap at a shift is the number of pairs with one element in each part whose difference is that shift. Use Tao's equivalent continuous step-function formulation.

<!-- current:start -->
Current best: **c ≤ 0.3808556354300093** · J. P. Samar (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Samar continues Will Kirschenman's certificate, following Hallllllll, Grad2026, Arhan Canli, Atris Labs and the CodexProLong construction. Earlier published bounds came from SimpleTES, Together AI, TTT-Discover, AlphaEvolve, Haugland, Moser–Rabinowitz–Shore and Erdős. [Samar comparison](https://github.com/teorth/optimizationproblems/pull/429) · [Kirschenman](https://github.com/teorth/optimizationproblems/pull/419) · [History](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/1b.md)

Submit a common integer `denominator` d and a list `values` of between 2 and 120,000 integer numerators. Dividing by d gives the heights of f on equal subintervals of [0,2]. The checker imposes f in [0,1] and integral one. It computes every endpoint of the piecewise-linear correlation of f with 1−f by exact integer convolution and takes the greatest value.

[Tao definition](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/1b.md) · [Erdős statement](https://www.erdosproblems.com/36) · [Samar's pinned profile](https://github.com/jsamar/erdos-min-overlap-record/tree/3d74740267b1895147cc0fd054e4654cc54977eb/c1b_37632)

Certificate data licence: [MIT (Samar)](https://github.com/jsamar/erdos-min-overlap-record/blob/3d74740267b1895147cc0fd054e4654cc54977eb/LICENSE).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 36 — upper](https://lefttosolve.com/p/Erdos36.erdos_36.variants.upper).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
