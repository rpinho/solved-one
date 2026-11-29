# Tao C75a, metric TSP subtour-LP integrality gap

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c75a-metric-tsp-gap/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c75a-metric-tsp-gap path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a finite symmetric metric, divide the shortest traveling-salesman tour by the optimum of the degree-two subtour linear program. Improve the lower bound on the supremum of this ratio.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/75a.md)

<!-- current:start -->
Current best: **C75a ≥ 4/3** · Classical three-path construction, recorded by Hougardy. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the family of two triangles joined by three long disjoint paths. Give path edges LP weight one and cycle edges one half. A cut splitting both cycles receives at least two from cycle edges. A cut splitting just one receives one from that cycle and at least one from a path. An unsplit pair of cycles either differs, forcing all paths to cross, or matches, so any proper cut crosses some path twice. A tour expanded in the graph metric has even total degree everywhere. An odd number of paths forces at least one even-parity path, which traverses at least all but one of its edges twice. The cost ratio tends to at least 4/3. The pinned table credits Wolsey, Karlin–Klein–Oveis Gharan and Gurvits–Klein–Leake with the upper bounds. [Hougardy, arXiv v3](https://arxiv.org/abs/1402.5904v3)

## Submission

Submit `distances` and `weights` as rational matrices of order 3 to 15. The weights must satisfy the degree and subtour constraints. The checker uses exact subset dynamic programming to compute the tour cost and divides by the certified fractional cost. Alternatively supply `left_cycle` and `right_cycle` on the same odd number of rails (3, 5, 7 or 9) to specify the asymptotic construction.
