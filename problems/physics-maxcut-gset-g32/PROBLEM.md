# Max-Cut · Gset G32

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-maxcut-gset-g32/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-maxcut-gset-g32 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Split the 2,000 vertices of the standard Gset G32 graph into two sides.
Maximize the total weight of edges joining opposite sides. Count each of the 4,000
undirected edges once, using its signed weight, either −1 or +1. The fixed matrix
includes the torus wraparound edges. In the zero-field Ising convention
`E = Σᵢ<ⱼ wᵢⱼ sᵢ sⱼ` with `sᵢ ∈ {−1,+1}`, the same objective is
`E = Σᵢ<ⱼ wᵢⱼ − 2 cut`.

<!-- current:start -->
Current best: **cut ≥ 1410** · Mark Glass and Meir Feder (reproduced the published best). [Source](https://arxiv.org/html/2606.28478v1#S7.T1). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The [original Gset G32 edge list](https://web.stanford.edu/~yyye/yyye/Gset/G32)
is hosted by Yinyu Ye. Christoph Helmberg and Franz Rendl generated the Gset
instances using Giovanni Rinaldi's rudy. The [SuiteSparse matrix](https://sparse.tamu.edu/Gset/G32)
has the same signed graph. [Attribution](best/ATTRIBUTION.md).

Mark Glass and Meir Feder's [Table 1](https://arxiv.org/html/2606.28478v1#S7.T1) gives the best-known feasible
cut of **1410** and the upper bound **1414**. Their
[published assignments](https://github.com/mrkgs/MaxCutPlanarAndToroidal/blob/4c31b20432abf799bcbee721012d3dd1dc27745e/sols/gset_32_maxcut_groups_hex.txt) reproduce the
feasible cut. The assignment redistribution licence is unconfirmed.
[Geng, Su and Cavallaro, Appendix B](https://arxiv.org/html/2610.40515v1#A2)
also report the same feasible value. Glass and Feder cite [Keisuke Fukada's
benchmark table](https://github.com/0816keisuke/max-cut-problem-benchmark),
which credits Toshiba's benchmark compilation for these reference values.

## Submission

Submit a JSON object with `sides`, an array of 2,000 integers equal to 0
or 1 in vertex order 1 through 2,000. The checker sums the signed
weights of crossing edges from the included [Matrix Market file](best/G32.mtx).
A submission improves the record only if its integer cut value is strictly larger.
