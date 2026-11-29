# Supkar–Yaddanapudi chromatic coefficient

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/supkar-yaddanapudi-gamma/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate supkar-yaddanapudi-gamma path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a finite simple graph G on n vertices, let gamma(G) equal ½(−1)^(n−1) times the derivative of the chromatic polynomial at 2. How small can a 3-connected non-bipartite graph with gamma(G)<0 be? Compare the number of vertices first, then the number of edges.

<!-- current:start -->
Current best: **11 vertices and 20 edges, gamma = −1** · @rpinho. [Certificate](best/certificate.json)
<!-- current:end -->

Supkar and Yaddanapudi proposed non-negativity. @rpinho's AI agents gave the 11-vertex witness, consisting of two copies of K₃,₃ joined at a vertex and supplemented by two edges.

Submit an integer `n`, the unordered edge list with zero-based endpoints, and the integer `gamma`. The checker removes every vertex pair to test 3-connectivity, rejects bipartite graphs and recomputes the derivative via independent-set partitions of the graph. The order cap is 12.

[Supkar and Yaddanapudi v1, Section 5](https://arxiv.org/abs/2611.32684v1) · [Packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/conjectures/2611-32684-gamma)
