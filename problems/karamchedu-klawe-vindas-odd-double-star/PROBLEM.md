# Odd-linked double-star Ramsey conjecture

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/karamchedu-klawe-vindas-odd-double-star/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate karamchedu-klawe-vindas-odd-double-star path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Chaitanya Karamchedu, Mithra Karamchedu, Maria Klawe, Andrés R. Vindas-Meléndez pose this in §4, Conjecture 2. [Source paper](https://arxiv.org/html/2611.19632v1#Thmconjecture2)

> The Ramsey numbers of odd-linked double stars $S_{2p+1}(n,m)$ are given by $r(S_{2p+1}(n,m))=\max(2n+2m+2p-1,n+m+3p+1)$ for all $n,m,p\geq 2$.

<!-- current:start -->
Current best: **Known lower-bound colouring at the conjectured value minus one** · Karamchedu, Karamchedu, Klawe and Vindas-Meléndez (lower bound). [Control fixture](best/certificate.json)
<!-- current:end -->

In $S_c(n,m)$ the path has exactly $c$ vertices including its two centres. Each centre has its own
distinct leaves outside the path. The two-colour Ramsey number uses subgraphs, so extra edges
within an embedding are allowed.

Submit UTF-8 JSON with integer fields `n`, `m`, `p` and `order`, and a `red_edges` array of
unordered pairs of vertex numbers from zero to `order - 1`. Use $n\geq m\geq2$, $p\geq2$, and set `order` to
the claimed Ramsey number, at most 64. Every pair absent from `red_edges` is blue.

The verifier searches for the stated path in both colours. At each pair of centres, it checks
that their unused neighbourhoods can provide two disjoint leaf sets of the required sizes.
A complete search finding no copy at the conjectured order gives a counterexample to the stated
formula. A search that exceeds one million path states is refused.

The control is the standard two-red-cliques and blue-complete-bipartite construction at one
vertex below the conjectured number. It checks the exclusion logic without claiming a refutation.
