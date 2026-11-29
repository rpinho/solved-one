# Two fourth powers and two squares with denominator nine

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/oeis-a349943-existence/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate oeis-a349943-existence path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

The existence part of Conjecture 1 asserts that every nonnegative integer is $a^4+(b^4+c^2+d^2)/9$ with nonnegative integers $a,b,c,d$ and $c\le d$. [OEIS A349943, revision #35 May 30 2026 16:40:49 UTC](https://oeis.org/history?seq=A349943) · [b-file dated 06 Dec 2021](https://oeis.org/A349943/b349943.txt)

<!-- current:start -->
Current best: **No counterexample below 10,000,001** · @rpinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 0 through 10,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture. Sun states the formula in Conjecture 6.24(i). [Sun v7](https://arxiv.org/abs/2010.05775v7)

Submit one UTF-8 JSON file. Use one integer key `n` between 0 and 20,000,000. The checker clears the denominator and exhausts the fourth powers. By Fermat's two-square theorem, a positive residual is a sum of two squares exactly when every prime congruent to 3 modulo 4 has even valuation. The checker uses exact trial division. A square pair can be sorted and zero also qualifies. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.

Sequence data from The On-Line Encyclopedia of Integer Sequences, [CC BY-SA 4.0](https://oeis.org/wiki/The_OEIS_End-User_License_Agreement).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [A349943: Number of ways to write n as a^4 + (b^4 + c^2 + d^2)/9, where a,b,c,d are nonnegative integers with c <= d.](https://lefttosolve.com/p/oeis-a349943).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
