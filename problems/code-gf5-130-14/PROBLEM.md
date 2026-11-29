# Linear code over GF(5), length 130 and dimension 14

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/code-gf5-130-14/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate code-gf5-130-14 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find an [130,14] linear code over the field with five elements whose minimum nonzero Hamming weight is larger.

<!-- current:start -->
Current best: **[130,14,81] candidate** · @rpinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Grassl's 6 November 2026 snapshot gave the interval 80–92. @rpinho's candidate uses the cyclic code and tail construction in the pinned packet. The length-129 code is a puncturing of the length-130, dimension-14 code. A live refetch of Grassl's site was outside the permitted sources.

Submit a 14-by-130 integer `generator`, a `distance` and a `minimum_message` reaching that weight. The checker validates exact rank, normalizes each nonzero first coefficient to one, and enumerates all remaining base-five coefficients in integer bit-plane batches. Each column's suffix evaluation tables are reused across prefixes. The final minimum distance is checked against the submitted message.

[Pinned packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/codetables/q5_n130_k14_d81) · [Grassl table](https://www.codetables.de/BKLC/BKLC.php?q=5&n=130&k=14)
