# HP lattice protein folding · 2D100a

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-hp-lattice-2d100a/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-hp-lattice-2d100a path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Fold the published 100-bead sequence in [sequence.txt](sequence.txt) into a self-avoiding walk on the infinite square lattice. The lattice spacing is one. The order of the beads is fixed. A contact is an unordered pair of H beads that are one lattice step apart and are not consecutive along the chain. Each contact contributes −1 to the energy. Every other pair contributes zero. Minimize the total integer energy.

<!-- current:start -->
Current best: **-48** · Neal Lesh, Michael Mitzenmacher and Sue Whitesides. [Source](https://www.merl.com/publications/docs/TR2003-07.pdf). The incumbent certificate is withheld.
<!-- current:end -->

## Certificate

Submit a UTF-8 JSON array of 100 points, in sequence order, each with 2 integer coordinates. Every point must be distinct and successive points must differ by one in just one coordinate. The checker recomputes the energy from the coordinates. It accepts a candidate only if its energy is strictly lower than the current best.

## Sources and credit

Ken A. Dill introduced the [HP model](https://doi.org/10.1021/bi00327a032). Ramakrishnan, Ramachandran and Pekny published the 100-mer benchmark series. [Dynamic Monte Carlo study](https://doi.org/10.1063/1.473791). Neal Lesh, Michael Mitzenmacher and Sue Whitesides published the -48 fold in their pull-move tabu-search study. [Technical report, Figure 4](https://www.merl.com/publications/docs/TR2003-07.pdf). Thomas Wüst and David P. Landau later matched it with Wang–Landau sampling. [Table II, 2D100a](https://arxiv.org/abs/1207.3974). [Shmygelska and Hoos benchmark table](https://doi.org/10.1186/1471-2105-6-30). Bryan Sanchez supplied the archived sequence. [Pinned archive row](https://github.com/Brsanch/hp-folding/blob/a15bda3a2124a5a9d26ef33f96a9c3dba7961284/submissions/2D100a.json). [Data attribution](best/ATTRIBUTION.md).
