# HP lattice protein folding · 3D85

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/biology-hp-lattice-3d85/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate biology-hp-lattice-3d85 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Fold the published 85-bead sequence in [sequence.txt](sequence.txt) into a self-avoiding walk on the infinite simple cubic lattice. The lattice spacing is one. The order of the beads is fixed. A contact is an unordered pair of H beads that are one lattice step apart and are not consecutive along the chain. Each contact contributes −1 to the energy. Every other pair contributes zero. Minimize the total integer energy.

<!-- current:start -->
Current best: **-73** · Ioan Sima, Daniela-Maria Cristea, Laszlo Barna Iantovics and Virginia Niculescu. [Certificate](best/certificate.json)
<!-- current:end -->

Section 3 of the source assigns −1 per H–H contact, and Table 2 uses negative energies. The extra minus sign in Equation (2) is inconsistent with that convention. The stated sequence separation `|i − j| > 2` gives the same contacts here because beads two positions apart have the same lattice parity and cannot be unit neighbours. [Section 3 and Tables 2 and 4](https://doi.org/10.3390/biomimetics10110763).

## Certificate

Submit a UTF-8 JSON array of 85 points, in sequence order, each with 3 integer coordinates. Every point must be distinct and successive points must differ by one in just one coordinate. The checker recomputes the energy from the coordinates. It accepts a candidate only if its energy is strictly lower than the current best.

## Sources and credit

Ken A. Dill introduced the [HP model](https://doi.org/10.1021/bi00327a032). This is the historical 85-bead sequence used by Rainer König and Thomas Dandekar. [Systematic crossover](https://www.sciencedirect.com/science/article/pii/S0303264798000902). Ioan Sima, Daniela-Maria Cristea, Laszlo Barna Iantovics and Virginia Niculescu published the −73 simple-cubic fold in [ACGA Tables 1, 2 and 4](https://doi.org/10.3390/biomimetics10110763). Table 2 reports a separate 2D record and leaves the 3D optimum open. [Data attribution](best/ATTRIBUTION.md).
