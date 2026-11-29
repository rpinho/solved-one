# Max-Cut · Gset G63

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-maxcut-gset-g63/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-maxcut-gset-g63 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Split the 7,000 vertices of the standard Gset G63 graph into two sides. Maximize the total weight of the edges with endpoints on opposite sides. Each of the 41,459 undirected edges has unit weight and is counted once. In zero-field Ising variables `sᵢ ∈ {−1,+1}`, minimizing `Σ Jᵢⱼ sᵢ sⱼ` with unit antiferromagnetic couplings gives the same objective, with `E = 41459 − 2 cut`.

<!-- current:start -->
Current best: **cut ≥ 27052** · Rikito Ota and Masato Okada. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Christoph Helmberg and Franz Rendl generated the Gset instances with Giovanni Rinaldi's `rudy`. Yinyu Ye hosts the [original G63 edge list](https://web.stanford.edu/~yyye/yyye/Gset/G63). The [SuiteSparse Matrix Collection's G63 entry](https://sparse.tamu.edu/Gset/G63) provides the same undirected edge set under [CC BY 4.0](https://sparse.tamu.edu/about#license).

Rikito Ota and Masato Okada published the 27,052-cut vertex assignment. Their section “Solution encoding and cut recomputation” specifies the scoring rule. A cut of 27,052 was also reported by Satoshi Matsubara and collaborators in 2020, as noted in the November 2026 addendum to Nikhat Khan and Nikhil Shukla's 27,047 certificate paper. The displayed cut is a feasible lower bound on the optimum. [Ota and Okada's note](https://doi.org/10.5281/zenodo.19189885) · [Matsubara et al.](https://doi.org/10.1109/ASP-DAC47756.2020.9045100) · [Khan and Shukla's addendum](https://arxiv.org/html/2510.21105v2#S5) · [Attribution](best/ATTRIBUTION.md).

## Submission

Submit a JSON object with `sides`, an array of 7,000 integers equal to 0 or 1 in vertex order 1 through 7,000. The checker counts crossing edges from the included [Matrix Market file](best/G63.mtx). An improvement must cut at least one additional edge.
