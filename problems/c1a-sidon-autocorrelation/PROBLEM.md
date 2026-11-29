# Tao C1a, Sidon autocorrelation constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c1a-sidon-autocorrelation/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c1a-sidon-autocorrelation path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Let f be a nonnegative integrable function. For each f, compare the largest convolution value on [−1/2,1/2] to the square of its integral over [−1/4,1/4]. Improve the upper bound on the largest universal lower bound for that ratio.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/1a.md)

<!-- current:start -->
Current best: **C1a ≤ 1.5027434868** · Atris Labs. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I converted the pinned Atris height fractions to common-denominator integer heights. The exact value is about 1.50274348670958337974. The prior upper rows credit Schinzel–Schmidt, Martin–O’Bryant, Matolcsi–Vinuesa, AlphaEvolve, ThetaEvolve, SimpleTES, TTT-Discover, Together AI and AgentDiscover. Open contributions include 65,536-step refinements and a 262,144-step witness in #418. [Atris data at 1fa857a](https://github.com/atrislabs/records/tree/1fa857a021ddbb4064708daf336758b866f75cb4/1a-sidon-autocorrelation) · [Open #418](https://github.com/teorth/optimizationproblems/pull/418)

## Submission

Submit `heights` as 2 to 120,000 nonnegative integers up to 2^60, with positive sum. They give equal cells covering [−1/4,1/4]. The convolution interpolates between grid knots, whose values are cell width times the coefficients of the square of the height polynomial. The checker computes all coefficients, then divides the maximum by the square of the integral.

Certificate data licence: [MIT (Atris Labs)](https://github.com/atrislabs/records/blob/1fa857a021ddbb4064708daf336758b866f75cb4/LICENSE).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Tao's Optimization constant 1a / An autocorrelation constant related to Sidon sets — mem Ico c1a](https://lefttosolve.com/p/Constant1a.mem_Ico_c1a).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
