# Gaber restricted perfect numbers

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/gaber-restricted-perfect-numbers/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate gaber-restricted-perfect-numbers path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For an integer ell at least two, take the divisors of n in which every positive prime exponent is at least ell. Include 1 in the sum. Conjecture 3.5 says this restricted divisor sum never equals twice n. [arXiv:2611.32068v1](https://arxiv.org/abs/2611.32068v1)

<!-- current:start -->
Current best: **No restricted perfect number through 1,000,000 in the candidate probe** · Ahmed Gaber and @rpinho (paper and candidate sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Ahmed Gaber proved obstructions for prime powers and for certain exponent parities. The earlier probe tested 705,194 nontrivial (n, ell) pairs. I check the restricted sum for $n=72$, ell=2.

Submit one UTF-8 JSON file. Give integer `ell` from 2 to 500 and `factors`, the distinct `[prime,exponent]` pairs of n. The checker tests each prime by trial division, reconstructs n and multiplies the exact local divisor sums. Use at most 80 primes, each at most one billion, with exponents from 1 to 500 and at most 12,000 bits of total factorization weight.
