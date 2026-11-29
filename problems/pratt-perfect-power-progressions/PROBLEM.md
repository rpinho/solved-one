# Pratt perfect powers in signed progressions

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/pratt-perfect-power-progressions/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate pratt-perfect-power-progressions path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Take k at least 4 and ell at least 2. The product of the k consecutive terms of a primitive arithmetic progression with nonzero initial term n and positive difference d can be a nonzero ell-th power only in the following cases. At k=4, ell=3, d=5, the initial term is -9 or -6. At ell=2 and d=2, either k is divisible by four and n=1-k, or k is an odd square and n=2-k. [arXiv:2611.33008v1](https://arxiv.org/abs/2611.33008v1)

<!-- current:start -->
Current best: **Only the stated powers in the 563,730-instance probe** · Kyle Pratt and @rpinho (paper and candidate sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Kyle Pratt states this as Conjecture 1.1 and proves it in a large-k, small-exponent regime. It generalizes a question attributed to Erdős and the theorem of Erdős and Selfridge. Bennett and Siksek treat large prime exponents. The candidate probe used k through 18, d through 64 and absolute starting term through 480. I check a printed cube.

Submit one UTF-8 JSON file. Give integer keys `n`, `d`, `k`, `ell` and nonzero integer `y`. The checker requires coprime n and d, computes the signed product, checks equality with y to the power ell and rejects every allowed family. The limits are k at most 2,000, ell at most 250,000, and absolute n and d at most ten to the thirtieth.
