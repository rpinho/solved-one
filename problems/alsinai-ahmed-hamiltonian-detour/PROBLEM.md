# Alsinai–Ahmed Hamiltonian detour bound

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/alsinai-ahmed-hamiltonian-detour/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate alsinai-ahmed-hamiltonian-detour path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

The detour distance between two vertices is the length in edges of a longest simple path between them. A nonempty proper vertex subset is a detour different-distance set if, from each outside vertex, its members have pairwise distinct detour distances. Conjecture 4.1 says every Hamiltonian graph of order n at least 5 has no such set larger than max(2, floor(n/3)). Cycles of order divisible by three attain equality. [arXiv:2611.26653v1](https://arxiv.org/abs/2611.26653v1)

<!-- current:start -->
Current best: **No counterexample through order 10** · @rpinho (round-2 sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Ammar Alsinai and Hanan Ahmed proved the weaker Hamiltonian bound floor(n/2) and cite Hedetniemi et al. for cycle values. The round-2 sweep used Brendan McKay's nauty to enumerate 9,488,836 Hamiltonian isomorphism classes through order 10. I check the equality fixture on the nine-cycle.

Submit one UTF-8 JSON file. Give `n` from 5 to 16, a simple `edges` list, a Hamiltonian `cycle` listing each vertex once, and a proposed `set` of vertices. Vertices start at zero. The checker uses subset dynamic programming to calculate exact longest path lengths and accepts only an admissible set larger than the conjectured bound.
