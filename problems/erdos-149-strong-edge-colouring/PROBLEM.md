# Erdős #149, strong edge colouring

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-149-strong-edge-colouring/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-149-strong-edge-colouring path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Does every finite simple graph of maximum degree $\Delta$ admit a strong edge colouring with at most $\lfloor5\Delta^2/4\rfloor$ colours? Each colour class must be an induced matching. [Erdős #149](https://www.erdosproblems.com/149) · [Edition dated 10 April 2026](https://www.erdosproblems.com/history/149)

<!-- current:start -->
Current best: **20 colours attained at maximum degree 4** · Erdős–Nešetřil five-cycle construction. [Checked fixture](best/certificate.json)
<!-- current:end -->

Erdős and Nešetřil posed the conjecture. Their five-cycle blow-up attains the bound for even maximum degree. The registry credits Molloy and Reed, Bruhn and Joos, Bonamy, Perrett and Postle, and Hurley, de Joannis de Verclos and Kang for successive general upper bounds. The degree-zero case here colours the empty edge set, so zero colours suffice. An Open Math Agents disproof of a formal statement uses a total function on all endpoint pairs instead. [Formal statement mismatch](https://github.com/GuillaumeBAUD-coder/open-math-agents/blob/a2d1865c0b8753235eacb8bd542958534c954ea1/proofs/erdos-149.lean)

Submit one UTF-8 JSON file. Use integer `n` from 1 to 80 and up to 100 simple `edges`, each a pair of distinct vertices numbered from zero to n minus one. The verifier constructs the conflict graph on edges. Two edges conflict if they share an endpoint or some edge joins their endpoints. It uses DSATUR vertex order and first-use colour symmetry to exhaust colourings. It accepts only an uncolourable conflict graph at the conjectured palette size. The search has a fixed work limit.

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Strong edge colouring conjecture](https://lefttosolve.com/p/opg-strong-edge-colouring-conjecture).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
