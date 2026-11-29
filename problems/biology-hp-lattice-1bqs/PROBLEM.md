# HP lattice protein folding · 1BQS

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-hp-lattice-1bqs/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-hp-lattice-1bqs path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Fold the published 209-bead sequence in [sequence.txt](sequence.txt) into a self-avoiding walk on the infinite simple cubic lattice. Consecutive beads are one lattice step apart along a coordinate axis. An unordered pair of nonconsecutive H beads contributes −1 when they are nearest neighbours. All other pairs contribute zero. Minimize the total energy in units of the H–H contact energy magnitude.

<!-- current:start -->
Current best: **-204** · Alfred C. K. Farris and David P. Landau (REWL). [Source](https://openscholar.uga.edu/record/8717/files/farris_alfred_c_201908_phd.pdf#page=107). The incumbent certificate is withheld.
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON array of 209 points in sequence order, each a list of three integers. Each point must be distinct. The checker recomputes the exact integer contact energy and accepts only a strictly lower value.

## Sources and credit

Ken A. Dill introduced the [HP model](https://doi.org/10.1021/bi00327a032). Chris Thachuk, Alena Shmygelska and Holger H. Hoos published the 1BQS mapping and the simple-cubic REMC benchmark. The consecutive bead and nonbonded H–H contact convention follows their Model section. [Thachuk et al.](https://doi.org/10.1186/1471-2105-8-342) · [Supplementary Table 2](https://static-content.springer.com/esm/art:10.1186%2F1471-2105-8-342/MediaObjects/12859_2007_1714_MOESM1_ESM.pdf).

Alfred C. K. Farris reported the REWL energy -204 in Table A2 of his dissertation. Farris and David P. Landau published the later REWL comparison. [Dissertation Tables A1–A2](https://openscholar.uga.edu/record/8717/files/farris_alfred_c_201908_phd.pdf#page=107) · [Farris and Landau 2021](https://doi.org/10.1016/j.physa.2021.125778).

The best energy remains a search result whose optimality is open. [Data attribution](best/ATTRIBUTION.md).
