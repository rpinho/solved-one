# Tao C1d, signed autoconvolution constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c1d-signed-autocorrelation/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c1d-signed-autocorrelation path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Let f be real-valued and supported on [−1/4,1/4] with nonzero integral. Improve the upper bound on the infimum of the maximum of |f∗f| divided by the square of the integral.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/1d.md)

<!-- current:start -->
Current best: **C1d ≤ 1.4513061918499*** · Arhan Canli. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I repacked Canli’s pinned 102,400 heights and recompute the exact score independently. The table marks the row as a candidate. Previous upper rows credit Martin–Vinuesa, the AlphaEvolve authors, the EV-000004 and STEPS contributors, the AER release, SCiEL, S2026, Oz2026, hyh2026, Julsgaard, Swap2026, REV2026 and C. Weill. Canli credits Weill’s values as the starting point. [Canli data at 4f637d4](https://github.com/arhancanli/quantavane-replays/blob/4f637d40bc8d42748db3f00070587aec82d38ffd/improvements/c1d/c1d_upper_n102400_20261121.json) · [Open #421](https://github.com/teorth/optimizationproblems/pull/421)

## Submission

Submit `heights` as 2 to 120,000 signed integers of magnitude at most 2^60. They give equal cells covering [−1/4,1/4]. The convolution is linear between grid knots and the absolute value reaches its maximum at a knot. The checker computes every signed coefficient exactly. Heights must have nonzero sum.

Certificate data licence: [MIT (Canli)](https://github.com/arhancanli/quantavane-replays/blob/4f637d40bc8d42748db3f00070587aec82d38ffd/LICENSE).
