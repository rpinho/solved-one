# HP lattice protein folding · 1BPB

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-hp-lattice-1bpb/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-hp-lattice-1bpb path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Fold the published 248-bead sequence in [sequence.txt](sequence.txt) into a self-avoiding walk on the infinite simple cubic lattice. Consecutive beads are one lattice step apart along a coordinate axis. An unordered pair of nonconsecutive H beads contributes −1 when they are nearest neighbours. All other pairs contribute zero. Minimize the total energy in units of the H–H contact energy magnitude.

<!-- current:start -->
Current best: **-182** · Alfred C. K. Farris and David P. Landau (REWL). [Source](https://doi.org/10.1088/1742-6596/2207/1/012002). The incumbent certificate is withheld.
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON array of 248 points in sequence order, each a list of three integers. Each point must be distinct. The checker recomputes the exact integer contact energy and accepts only a strictly lower value.

## Sources and credit

Ken A. Dill introduced the [HP model](https://doi.org/10.1021/bi00327a032). Chris Thachuk, Alena Shmygelska and Holger H. Hoos published the 1BPB mapping and the simple-cubic REMC benchmark. The consecutive bead and nonbonded H–H contact convention follows their Model section. [Thachuk et al.](https://doi.org/10.1186/1471-2105-8-342) · [Supplementary Table 2](https://static-content.springer.com/esm/art:10.1186%2F1471-2105-8-342/MediaObjects/12859_2007_1714_MOESM1_ESM.pdf).

Alfred C. K. Farris and David P. Landau report the REWL energy -182 in Section 3.1 of their 2022 study. Its Table 1 shows the same H/P sequence and Equation (1) defines its energy. [Farris and Landau 2022](https://doi.org/10.1088/1742-6596/2207/1/012002).

The best energy remains a search result whose optimality is open. [Data attribution](best/ATTRIBUTION.md).
