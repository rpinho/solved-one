# Tao C30, 1324-avoiding permutations

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c30-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c30-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the lower bound on the exponential growth rate of permutations that avoid the pattern 1324.

<!-- current:start -->
Current best: **C30 ≥ 521/50 = 10.42 (conditional)** · @rpinho (conditional candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Bevan, Brignall, Elvey Price and Pantone established 10.27 with the domino and arch framework. Norton extended it to 10.412263 in v3. @rpinho's candidate continues Norton's two-axis gap rule and Harris shared-neighbour argument with a two-leaf first moment and a value-word lemma. [Norton v3](https://arxiv.org/abs/2608.20292v3)

Submit a JSON object with `mean_certificate` and `profile_certificate` fields as in the baseline. The mean certificate encloses the algebraic kernel root and validates the Markov threshold. The profile certificate gives rational frequencies, the saddle bracket and the proposed growth rate. The verifier checks the strict inequalities using dyadic intervals with integer endpoints. The lower bound uses the packet's reduction, conditional on the published BBEP results and the retained portions of Norton v3.

[Table](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/30a.md) · [@rpinho candidate #317](https://github.com/teorth/optimizationproblems/pull/317) · [Derivation and source checker](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/c30/round1)

## What CI checks

CI checks the numerical hypotheses for the root enclosure, the leaf-count profile and the exponent in the cited two-leaf argument. The implication for permutations avoiding 1324 rests on the combinatorial argument in the linked derivation.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Residual structure and growing inversion-monotonicity regions for 1324-avoiding permutations](https://lefttosolve.com/p/arxiv-2609.06717).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
