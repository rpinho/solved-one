# Maximum parsimony · TreeBASE M11762

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-parsimony-m11762/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-parsimony-m11762 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Find an unrooted binary tree with minimum equal-weights parsimony length for the fixed [tibetan stream salamander alignment matrix](alignment.tsv). The matrix has 208 taxa and 2468 aligned columns. Assign a state to every internal vertex separately for each column. An edge contributes one step when its endpoints have different states. At the leaves, known states are fixed, and gaps (`-`) and missing characters (`?`) allow any state in the DNA alphabet. IUPAC codes R, K and W allow the state sets {A,G}, {G,T} and {A,T}, respectively. The score is the sum of the minimum number of changes over all columns. All columns have weight one.

<!-- current:start -->
Current best: **3466** · Hoang et al. (all five reported methods). [Certificate](best/certificate.json)
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON string containing one semicolon-terminated Newick tree. Use the aliases in the first column of the alignment, each exactly once. An unrooted binary tree can be written with three children at its top vertex or two children when rooted on an edge. Every other internal vertex must have two children. Bare internal labels and decimal or scientific-notation branch lengths are optional. They have no effect on the score. The checker recomputes the integer Fitch score and accepts only a strictly smaller value.

## Sources and credit

Bin Lu, Yuchi Zheng, Robert W. Murphy and Xiaomao Zeng supplied the alignment. The archived matrix contains 425 rows before identical sequences are removed. [Original study](https://doi.org/10.1111/j.1365-294X.2012.05606.x) · [TreeBASE M11762](https://github.com/TreeBASE/supertreebase/blob/d9efa865257b67ed982fef85a4db0cff5a41d14c/data/treebase/S12425.xml) · [Data attribution](best/ATTRIBUTION.md).

Nguyen, Schmidt, von Haeseler and Minh used TreeBASE matrices after removing identical sequences, keeping one representative of each. From 425 deposited rows, the transcription keeps the first archive row for each of the 208 identical-sequence classes. Hoang, Vinh, Flouri, Stamatakis, von Haeseler and Minh reported 3466 on uniform-cost sheet row 10 of Additional file 2, tied by fast-TNT, MPBoot SPR3, MPBoot SPR6, intensive-TNT and PAUP*. MPBoot's publication reports rescoring output trees with PAUP*. The active topology was independently inferred using MPBoot SPR3 and ties the benchmark. [Nguyen et al. methods](https://doi.org/10.1093/molbev/msu300) · [MPBoot Additional file 2](https://doi.org/10.1186/s12862-018-1131-3).
