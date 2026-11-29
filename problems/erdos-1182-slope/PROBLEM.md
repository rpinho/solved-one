# Erdős #1182, eventual Ramsey-size threshold

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-1182-slope/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-1182-slope path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Let F(n) be the largest edge count m for which every connected n-vertex graph with at most m edges has R(K3,G)=2n−1. Improve the slope in the upper bound F(n) ≤ floor(c·n)−1 for every integer n ≥ 450,000.

<!-- current:start -->
Current best: **F(n) ≤ floor(4.95n)−1 for n ≥ 450,000** · @rpinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Burr, Erdős, Faudree, Rousseau and Schelp posed the question. Brandt's 84n and Nikiforov–Rousseau's 50n were followed by Kataria's 5.025n candidate. @rpinho's earlier 5n candidate used potential-minimal recolourings. The bidegree configuration proof improves that slope to 4.95.

Submit the rational `degree9_fraction` and three base64/gzip integer proof trees as in the baseline. In the bidegree-9/10 configuration model the number of degree-nine vertices is twice the ceiling of half the specified fraction times n. The checker validates all feasible leaves of the three profile covers against the finite configuration-model inequalities using rational interval endpoints.

[Official statement](https://www.erdosproblems.com/1182) · [Pinned proof and referee checker](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/erdos/1182-495)

## What CI checks

CI checks the finite certificate for the bidegree-9/10 configuration model: every leaf of the three profile covers satisfies the model's inequalities in exact rational arithmetic. It does not check the reduction from Erdős #1182 to that model. That reduction is a premise stated in the pinned proof packet, and no human has refereed it. A submission that exploits a flaw in the model would pass CI without improving the Erdős bound.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 1182 — brandt expects](https://lefttosolve.com/p/Erdos1182.erdos_1182.variants.brandt_expects).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
