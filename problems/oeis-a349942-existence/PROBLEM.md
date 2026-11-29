# Two fourth powers and two squares with denominator 25

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a349942-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a349942-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

The existence clause asserts that every nonnegative integer is $a^4+b^2+(c^4+d^2)/25$ with nonnegative integers $a,b,c,d$. [OEIS A349942, revision #13 May 30 2026 16:40:49 UTC](https://oeis.org/history?seq=A349942) · [b-file dated 06 Dec 2021](https://oeis.org/A349942/b349942.txt)

<!-- current:start -->
Current best: **No counterexample below 10,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 0 through 10,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture. Sun includes the denominator 25 in Conjecture 6.20. [Sun v7](https://arxiv.org/abs/2010.05775v7)

Submit one UTF-8 JSON file. Use one integer key `n` between 0 and 12,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A349942: Number of ways to write n as a^4 + b^2 + (c^4 + d^2)/25 with a,b,c,d nonnegative integers.](https://lefttosolve.com/p/oeis-a349942).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
