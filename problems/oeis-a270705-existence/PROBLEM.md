# Pentagonal product and two generalized pentagonal numbers

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a270705-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a270705-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

The $(a,b,c)=(1,1,1)$ case of part (i) asserts that every nonnegative integer is $x^2P(x)+P(y)+P(z)$ with integers $x,y,z$, where $P(t)=t(3t+1)/2$. [OEIS A270705, revision #20 May 30 2026 16:40:45 UTC](https://oeis.org/history?seq=A270705) · [b-file dated 08 Feb 2018](https://oeis.org/A270705/b270705.txt)

<!-- current:start -->
Current best: **No counterexample below 20,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 0 through 20,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture.

Submit one UTF-8 JSON file. Use one integer key `n` between 0 and 100,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A270705](https://lefttosolve.com/p/oeis-a270705).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
