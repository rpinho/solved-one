# Tao C3e · Unnormalized sum–difference exponent

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c3e-sum-difference/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c3e-sum-difference path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For a finite set of integers A with at least two elements, let A+A be the set of sums of two elements and A−A the set of differences. The constant C3e is the supremum of log(|A−A|)/log(|A+A|) over such sets. Give a finite construction that improves the certified lower bound.

<!-- current:start -->
Current best: **C3e ≥ 1.27255802020997** · mizopl and Gemini. [Source](https://github.com/mizopl/ghr-c3a-odd-base-finite-bound/tree/763fd85126b69b72a8f94fdfceae7b6a36e5b1da/c3e_finite_certificate). The incumbent certificate is withheld.
<!-- current:end -->

## Sources and credit

The published certificate gives the B=160, N=10¹⁵ construction by mizopl and Gemini, which adapts Carson Olafson's budgeted digit simplex. The authors' tighter finite interval replay certifies a lower endpoint of 1.27255802020997507196. The listed threshold rounds that endpoint down to 14 decimal places. The open PR #388 discusses a larger numerical estimate of the limiting ratio. [Pinned Tao table](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/3e.md) · [Pinned certificate parameters and proof](https://github.com/mizopl/ghr-c3a-odd-base-finite-bound/tree/763fd85126b69b72a8f94fdfceae7b6a36e5b1da/c3e_finite_certificate) · [Open correction](https://github.com/teorth/optimizationproblems/pull/388)

## Submission

Submit a JSON object with either:

- `set`, a list of 2 to 1,000 distinct integers with absolute value at most 10¹⁰⁰.
- `alphabet`, distinct digits in [0,512] including 0, `length` between 2 and 10²⁴, `positive_counts` for the differences 1 through max(alphabet), and `sum_tilt` as two positive integers at most 10⁹ representing a rational in (0,1). Each listed count applies to both signs of its difference. Unused positions have difference zero.

For a digit witness, the checker finds the cheapest digit pair realizing each selected difference and computes the common budget L for the two words. The finite set consists of base-(2 max(alphabet)+1) encodings of length-`length` words whose digit sum is at most L. Balanced permutations of the selected differences give a multinomial lower bound for the difference set. A generating function over the sums of digit pairs gives an upper bound for the sumset. The checker evaluates the ratio of logarithms with outward-rounded decimal intervals and rounds the lower bound down to 14 decimal places. [Logarithm rounding contract](https://docs.python.org/3.12/library/decimal.html#decimal.Decimal.ln) · [Robbins' Stirling bounds](https://doi.org/10.2307/2308012)
