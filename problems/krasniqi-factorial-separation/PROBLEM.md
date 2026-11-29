# Krasniqi factorial-separation conjecture

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/krasniqi-factorial-separation/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate krasniqi-factorial-separation path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Valmir Krasniqi pose this in §1, Conjecture 1.1. [Source paper](https://arxiv.org/html/2610.25661v1#S1.Thmtheorem1)

> For every integer $n\geq 8$ and all integers $m,k\geq 2$, (1.1) $|n!-m^{k}|>n.$

<!-- current:start -->
Current best: **No counterexample reported** · Valmir Krasniqi. [Control fixture](best/certificate.json)
<!-- current:end -->

Submit UTF-8 JSON with integer fields `n` and `k`, and a lowercase hexadecimal string
`base_hex` for $m$. Leading zeros and a hexadecimal prefix are excluded. The checker
accepts $8\leq n\leq500{,}000$ and enforces $m,k\geq 2$. It computes the factorial and
the power as integers. It accepts exactly when the distance is at most $n$ within its
input limits, including either sign of the difference and equality at the boundary.

The source proves substantial exponent cases. A later community computation reports
no witnesses through $n=100{,}000$. That finite search has no bearing on certificate
acceptance. The fixture uses $14^4=196^2$ as two representations of the same nonwitness.
[Community computation](https://www.openwitness.net/p/9570)
