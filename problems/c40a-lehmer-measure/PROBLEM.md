# Tao C40a, Lehmer’s Mahler measure constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c40a-lehmer-measure/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c40a-lehmer-measure path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the upper bound on the infimum of Mahler measures strictly above one among nonzero integer polynomials. For a monic polynomial its measure is the product of the moduli of its roots outside the unit disk.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/40a.md)

<!-- current:start -->
Current best: **C40a ≤ 1.176280…** · D. H. Lehmer. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the trace polynomial of Lehmer’s degree-ten example from the pinned page. The identity P(x)=x^5 Q(x+1/x) recovers Lehmer’s polynomial. The table credits Smyth with the nonreciprocal lower bound and records the surviving record in Borwein–Dobrowolski–Mossinghoff (2007).

## Submission

Submit `trace_polynomial`, integer coefficients of a monic Q in ascending order, of degree 1 to 30. A Sturm sequence must give one simple root t>2 and all other roots simple in (−2,2). The integer polynomial x^deg(Q) Q(x+1/x) then has measure equal to the larger root of x²−tx+1. The checker compares the trace roots with rational bisection.
