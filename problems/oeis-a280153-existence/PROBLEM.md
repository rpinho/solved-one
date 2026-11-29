# Two weighted squares, cube and power of eight

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a280153-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a280153-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Part (ii) asserts that every positive integer is $x^2+2y^2+z^3+8^k$ with nonnegative integers $x,y,z,k$. [OEIS A280153, revision #31 Nov 05 2025 15:22:36 UTC](https://oeis.org/history?seq=A280153) · [b-file dated 08 Feb 2018](https://oeis.org/A280153/b280153.txt)

<!-- current:start -->
Current best: **No counterexample below 200,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 1 through 200,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 1 and 300,000,000. For each cube and power of eight the checker factors the remainder by exact trial division. A remainder is a norm $x^2+2y^2$ exactly when all primes congruent to 5 or 7 modulo 8 have even valuation, by unique factorization in the norm-Euclidean ring $\mathbb Z[\sqrt{-2}]$. Zero is also a norm. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).
