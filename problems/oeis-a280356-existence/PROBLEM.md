# Fourth power, cube, square and positive power of two

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a280356-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a280356-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

The existence clause of part (i) asserts that every integer $n\ge2$ is $x^4+y^3+z^2+2^k$ with nonnegative integers $x,y,z$ and positive integer $k$. [OEIS A280356, revision #26 Feb 20 2018 04:35:56 UTC](https://oeis.org/history?seq=A280356) · [b-file dated 08 Feb 2018](https://oeis.org/A280356/b280356.txt)

<!-- current:start -->
Current best: **No counterexample below 2,000,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 2 through 2,000,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 2 and 2,200,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A280356: Number of ways to write n as x^4 + y^3 + z^2 + 2^k, where x,y,z are nonnegative integers and k is a positive integer.](https://lefttosolve.com/p/oeis-a280356).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
