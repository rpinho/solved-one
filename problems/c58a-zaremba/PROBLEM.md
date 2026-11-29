# Tao C58a, Zaremba’s continued-fraction constant

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/c58a-zaremba/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate c58a-zaremba path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a denominator whose reduced numerators force a larger partial quotient than the current lower bound. C58a is the least universal upper bound on the partial quotients needed to realize every denominator.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/58a.md)

<!-- current:start -->
Current best: **C58a ≥ 5** · Kan. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt Kan’s denominator-54 witness. Kan also gives denominator 150. Zaremba posed the conjecture. The pinned table credits Bourgain–Kontorovich and Huang for density-one results, which address a different quantifier.

## Submission

Submit a JSON object containing only `denominator`, an integer from 2 to 500,000. The checker tries each coprime numerator and uses Euclid’s algorithm. It accounts for both finite continued-fraction expansions by splitting the last digit q into q−1 and 1.
