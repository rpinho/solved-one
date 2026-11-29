# Erdős #128, sparse halves in triangle-free graphs

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-128-sparse-half/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-128-sparse-half path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Does every triangle-free graph on $n$ vertices have a set of at least $\lfloor n/2\rfloor$ vertices that spans at most $n^2/50$ edges? [Erdős #128](https://www.erdosproblems.com/128) · [Edition dated 31 October 2025](https://www.erdosproblems.com/history/128)

<!-- current:start -->
Current best: **1/50 attained by the doubled five-cycle** · Five-cycle and Petersen blow-up constructions. [Checked fixture](best/certificate.json)
<!-- current:end -->

Erdős and Rousseau posed the question. Five-cycle and Petersen blow-ups give the lower bound. The registry credits Erdős, Faudree, Rousseau and Schelp, Krivelevich, Keevash and Sudakov, Norin and Yepremyan, and Razborov for upper bounds or partial cases. Amir Sarid reports a partial upper-bound improvement to 0.0262, and Open Math Agents has degree-band reductions. [Partial upper bound](https://www.erdosproblems.com/forum/thread/128/proof-claims) · [Degree-band work](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7080)

Submit one UTF-8 JSON file. Use integer `n` from 2 to 24 and `edges` with distinct unordered pairs of vertices numbered from zero to n minus one. The checker verifies triangle-freeness and computes the minimum induced edge count over sets of exactly floor(n/2) vertices. Larger sets contain sets of that size. It accepts if 50 times the minimum count exceeds n squared.
