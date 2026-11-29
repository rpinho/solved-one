# Tao C5b, Sidon density in (4,5)-sets

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c5b-sidon-in-weak-sidon/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c5b-sidon-in-weak-sidon path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a (4,5)-set whose largest Sidon subset has a smaller fraction of its points than the current upper bound. Every four points in a (4,5)-set must determine at least five distinct positive differences.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/5b.md)

<!-- current:start -->
Current best: **C5b ≤ 4/7** · Jie Ma and Quanyu Tang. [Source](https://arxiv.org/abs/2602.23282v1). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The authors publish a 14-point example in Section 5 and Appendix A of Ma–Tang. The prior upper bound 3/5 and the original lower bounds are due to Gyárfás and Lehel. Ma and Tang also improved the lower bound to 9/17. [Ma–Tang, arXiv v1](https://arxiv.org/abs/2602.23282v1)

## Submission

Submit 4 to 42 rational `points`. The checker tests the (4,5) property on every quadruple, then finds a largest subset avoiding all repeated positive differences. A duplicate positive difference is an obstruction on three or four points. The exact ratio must decrease. The branch search is capped at 150,000 visited nodes.
