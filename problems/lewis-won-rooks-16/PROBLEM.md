# Lewis–Won rook placements at order 16

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/lewis-won-rooks-16/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate lewis-won-rooks-16 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

On a 16 by 16 board, shade one cell in every row and every column. Put one rook in each uninterrupted horizontal and vertical run of unshaded cells. The shaded cells block their lines of attack. Maximise the number of such placements over the permutation specifying the shaded cells.

<!-- current:start -->
Current best: **4493953750501** · Joel Brewster Lewis and Robert Won (family); @rpinho (evaluation). [Certificate](best/certificate.json)
<!-- current:end -->

Lewis and Won stated the layered extremum conjecture and counted its single-shell family. Xiaojian Zeng computed the order-nine maximum. @rpinho's packet certifies order 15 and 16 within the tested families and gives larger constructions than the conjectured values at orders 17 and 18. [Zeng's manuscript](https://raw.githubusercontent.com/ArtificialZeng/AI-Has-Taste/f3ae144b74f238f22c2b84b5283cb14ce912fd33/reproducible_source_code/BigWIN2/BW2-B41-P04/source/manuscript/main.tex)

Submit a one-based `permutation` and integer `rook_placements`. The checker constructs the row-run and column-run bipartite graph and counts its perfect matchings in both orientations by exact integer dynamic programming.

[Lewis–Won v1, Conjecture 3.14 and Proposition 3.15](https://arxiv.org/abs/2609.03081v1) · [Exact witnesses and census caveats](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/conjectures/2609-03081-conj314)
