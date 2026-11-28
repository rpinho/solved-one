# Speed up MDTraj residue contact maps

Speed up `compute_contacts` with its default arguments. Submit one `.patch` against [MDTraj at 432af8f5d8](https://github.com/mdtraj/mdtraj/tree/432af8f5d89d6cfb4c98226e947f364f7e51ff42). Edit only `mdtraj/geometry/contact.py`.

<!-- current:start -->
Current best: **7.825× speedup over the pin** · @rpinho. [Patch](best/rpinho-2241.patch)
<!-- current:end -->

I submitted the starting patch in [MDTraj #2241](https://github.com/mdtraj/mdtraj/pull/2241). Credit to the MDTraj developers and maintainers, and to the 4BFQ depositors. The patch retains the project's [LGPL 2.1 or later license](LICENSE).

[The workload](benchmark.py) loads `4BFQ.pdb` from the pinned MDTraj test archive. It computes the closest-heavy-atom distance for each eligible residue pair.

CI warms up each version once and times the contact calculation five times. It takes the median. Distances and residue pairs must match the pin in dtype, shape, order and bytes. CI runs upstream's contact tests and the two-frame test for repeated and reordered pairs from the PR. The patch must improve on the current best speedup by more than 5% in the same CI run.

Run `tools/run_ci_local.sh candidate mdtraj-contacts path/to/entry.patch` from the repository root.
