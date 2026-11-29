# Tao C89b, Ramsey multiplicity of K5

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c89b-upper/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c89b-upper path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Minimise the limiting fraction of five-vertex cliques that are monochromatic in a red/blue colouring of a complete graph.

<!-- current:start -->
Current best: **C89b ≤ 62996970773869175491/38208246329257435856896** · @cybergenesis621 (candidate). [Source](https://github.com/cybergenesis621/math/tree/a79071215ee6698489da598fcafd4ebf7d978997/proofs/world-records/erdos-c89b-k5-ramsey). The incumbent certificate is withheld.
<!-- current:end -->

@cybergenesis621 lifted @rpinho's round-four Cayley graphon, after Jeetu SK, Parczyk–Pokutta–Spiegel–Szabó and Thomason. The problem starts with Erdős's random-colouring conjecture. [Public comparison](https://github.com/teorth/optimizationproblems/pull/425)

Submit integer group dimension, solid and fractional XOR offsets, denominator, fractional numerator and a balanced lift amplitude. A positive amplitude uses a cut parity and list of pairs of parity masks for the bilinear edge sign. The checker recomputes both monochromatic homomorphism densities from the offsets and the four-cycle correction, including repetitions of graphon parts. Independent sampling within the parts gives the claimed upper bound.

[Definition](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/89b.md) · [Latest certificate](https://github.com/cybergenesis621/math/tree/a79071215ee6698489da598fcafd4ebf7d978997/proofs/world-records/erdos-c89b-k5-ramsey) · [Earlier Cayley counter](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/c89b/round4)
