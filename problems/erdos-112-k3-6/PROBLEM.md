# Erdős #112, k(3,6) lower bound

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/erdos-112-k3-6/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate erdos-112-k3-6 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find a larger oriented graph with neither an independent set of size 3 nor a transitive tournament of size 6. An example on N vertices proves k(3,6) ≥ N+1. The oriented graph has at most one directed edge per unordered pair of vertices. A transitive tournament has a vertex order in which every edge points forward.

<!-- current:start -->
Current best: **k(3,6) ≥ 73** · Daniel Kirtchakov (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Erdős and Rado posed the problem. Larson and Mitchell proved k(n,3) ≤ n². Zach Hunter related the values to undirected multicolour Ramsey numbers. Tyler Satchel Orden published k(3,6) ≥ 71, k(7,3) ≥ 39 and k(8,3) ≥ 47. Daniel Kirtchakov’s reconstruction gives k(3,6) ≥ 73 and reproduces the two Orden graphs up to relabelling. [Orden's versioned record](https://doi.org/10.5281/zenodo.24390891) · [Credits and replay](https://github.com/05oz/certify/tree/3b61218c773c717839bc773bacbe7e66c55cef68/k36)

Submit `vertices` at most 150 and `arcs` as ordered pairs of distinct zero-based vertex indices. The checker searches the non-neighbour relation for a clique and the directed out-neighbour relation for a transitive tournament.

[Problem](https://www.erdosproblems.com/112) · [Pinned certificate](https://github.com/05oz/certify/blob/3b61218c773c717839bc773bacbe7e66c55cef68/k36/certificates/k36_N72.json)

Certificate data licence: [Apache-2.0 (Kirtchakov)](https://github.com/05oz/certify/blob/3b61218c773c717839bc773bacbe7e66c55cef68/LICENSE-CODE).

<!-- left-to-solve:start -->
## Broader question on Left to Solve

This problem is one instance, bound or record of [Erdős Problem 112](https://lefttosolve.com/p/erdos-112).
Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
<!-- left-to-solve:end -->
