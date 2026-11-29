# Maximum parsimony · TreeBASE M9973

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-parsimony-m9973/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-parsimony-m9973 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find an unrooted binary tree with minimum equal-weights parsimony length for the fixed [phosphoribulokinase matrix](alignment.tsv). The matrix has 60 taxa and 327 aligned columns. Assign a state to every internal vertex separately for each column. An edge contributes one step when its endpoints have different states. At the leaves, known states are fixed, and gaps (`-`) and missing characters (`?`) allow any state in the protein alphabet. The score is the sum of the minimum number of changes over all columns. All columns have weight one.

<!-- current:start -->
Current best: **2374** · Hoang et al. (MPBoot SPR3, MPBoot SPR6 and intensive-TNT). [Certificate](best/certificate.json)
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON string containing one semicolon-terminated Newick tree. Use the aliases in the first column of the alignment, each exactly once. An unrooted binary tree can be written with three children at its top vertex or two children when rooted on an edge. Every other internal vertex must have two children. Bare internal labels and decimal or scientific-notation branch lengths are optional. They have no effect on the score. The checker recomputes the integer Fitch score and accepts only a strictly smaller value.

## Sources and credit

Yi Yang, Shinichiro Maruyama, Hiroyuki Sekimoto, Hidetoshi Sakayama and Hisayoshi Nozaki supplied the alignment. The authors published the same 60-OTU, 327-column matrix in Additional file 4. [Original study](https://doi.org/10.1186/1756-0500-4-330) · [TreeBASE M9973](https://github.com/TreeBASE/supertreebase/blob/d9efa865257b67ed982fef85a4db0cff5a41d14c/data/treebase/S11802.xml) · [Data attribution](best/ATTRIBUTION.md).

Nguyen, Schmidt, von Haeseler and Minh used TreeBASE matrices after removing identical sequences, keeping one representative of each. Every row of this matrix is distinct. Hoang, Vinh, Flouri, Stamatakis, von Haeseler and Minh reported 2374 on uniform-cost sheet row 116 of Additional file 2, tied by MPBoot SPR3, MPBoot SPR6 and intensive-TNT. MPBoot's publication reports rescoring output trees with PAUP*. The active certificate independently ties the published score. [Nguyen et al. methods](https://doi.org/10.1093/molbev/msu300) · [MPBoot Additional file 2](https://doi.org/10.1186/s12862-018-1131-3).
