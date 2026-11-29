# Fourfold quartic, squares and a power of four

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a350012-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a350012-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Every positive integer is $4x^4+y^2+(z^2+4^w)/2$ with nonnegative integers $x,y,z,w$. [OEIS A350012, revision #17 May 30 2026 16:40:49 UTC](https://oeis.org/history?seq=A350012) · [b-file dated 09 Dec 2021](https://oeis.org/A350012/b350012.txt)

<!-- current:start -->
Current best: **No counterexample below 10,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 1 through 10,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 1 and 30,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).
