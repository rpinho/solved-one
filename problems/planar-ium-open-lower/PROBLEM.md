# Planar open-neighborhood unique-maximum number, lower bound

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/planar-ium-open-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate planar-ium-open-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a connected simple planar graph that needs more colors to give every
open neighborhood a unique maximum. Adjacent vertices may have the same
color. The quantity is the supremum over all isolate-free planar graphs,
since disconnected graphs can be colored componentwise.

<!-- current:start -->
Current best: **6** · vechen (@miu21590) and the Octopus swarm. [Source](https://github.com/octopus-sios/math-killer/tree/60af2c913a682fe0e1480137f186501cf98fdf38/results/unique-maximum-colouring-open-neighbourhood-planar). The incumbent certificate is withheld.
<!-- current:end -->

## Submission

Supply JSON with `rotation` (one cyclic list of zero-based neighbors per
vertex), `k` (the palette size to rule out), and `lrat` (the textual
LRAT proof as a JSON string). The checker verifies that the graph is
connected and the rotation is spherical, then uses RUP steps to verify
unsatisfiability of the coloring CNF. A certificate ruling out `k`
proves a lower bound of `k+1`. The encoding and clause ordering are in
`verify.py`.

## Sources and credit

Fabrici, Lužar, Rindošová and Soták conjectured that five colors suffice.
Sedlar and Škrekovski restated it and gave bounds of five and eight. The
pinned Octopus construction has 394 vertices and proves the lower bound
of six. Octopus gives a separate upper bound of seven.

[Original conjecture](https://arxiv.org/abs/2202.02570) · [November 2026 bounds](https://arxiv.org/abs/2611.23478)
