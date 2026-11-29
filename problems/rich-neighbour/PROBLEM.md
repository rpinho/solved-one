# Rich-neighbour five-colouring

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/rich-neighbour/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate rich-neighbour path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a counterexample to Conjecture 1 of Kashima, Petruševski, Sedlar and Škrekovski. It asserts that every connected finite loopless subcubic multigraph other than `K4` has a rich-neighbour five-edge-colouring. Degrees count parallel edges separately. In a proper edge-colouring, an edge is rich when all of its adjacent edges have pairwise distinct colours. Every edge that has a neighbour must be adjacent to at least one rich edge. [Paper v1](https://arxiv.org/abs/2611.24297v1)

<!-- current:start -->
Current best: **No counterexample through order 20** · the earlier @rpinho search. The `best/` example demonstrates the colouring check on a known graph. [Example](best/example.json)
<!-- current:end -->

The earlier search recorded 8,095,067,690 admissible multigraphs through order 20. Its nauty enumeration used Brendan McKay’s `geng` and `multig`. The paper proves the conjecture for claw-free and 2-connected outerplanar subcubic multigraphs and credits Petruševski and Škrekovski for the conjecture and the seven-colour bound. [Paper and references](https://arxiv.org/abs/2611.24297v1) · [nauty and Traces](https://pallini.di.uniroma1.it/)

Submit JSON with integer `n` and `edges`, a list of integer endpoint pairs. Vertices are numbered from zero to `n-1`. List parallel edges separately. The checker accepts a connected graph with maximum degree three and no loops only if an exhaustive search rules out every proper rich-neighbour five-colouring. It introduces colours in first-use order and prunes branches when some edge has no neighbour that can still become rich. Files can specify up to 128 vertices. The local and CI verifier budgets are 60 seconds.
