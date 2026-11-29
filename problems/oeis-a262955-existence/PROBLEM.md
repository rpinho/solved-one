# Quartic and triangular number with a pentagonal remainder

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a262955-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a262955-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Every positive integer is $x^4+y(y+1)/2+r$ with integers $x\ge0$, $y>0$, and $r$ an ordinary pentagonal number $z(3z-1)/2$ or twice one, with $z\ge0$. [OEIS A262955, revision #10 Jul 21 2023 04:28:16 UTC](https://oeis.org/history?seq=A262955) · [b-file dated 08 Feb 2018](https://oeis.org/A262955/b262955.txt)

<!-- current:start -->
Current best: **No counterexample below 100,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 1 through 100,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture. The separate singleton claim has a published table entry of 1 at 4000. [OEIS b-file](https://oeis.org/A262955/b262955.txt)

Submit one UTF-8 JSON file. Use one integer key `n` between 1 and 200,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A262955](https://lefttosolve.com/p/oeis-a262955).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
