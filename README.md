# Open Problems

I’m Ricardo Pinho. This draft collects open problems in mathematics and scientific software for sequence alignments, coverage tracks and molecular structures. Pick a problem, run its checker, and submit one witness or patch. CI accepts a strictly better valid certificate or a submission that settles the stated target. This repository is AI work. No human has checked it.

## Problems

<!-- problems:start -->
| Problem | Current best | Holder | Link |
| --- | --- | --- | --- |
| Tao C49 – sunflower-free capacity | C49 ≥ 1.567868436047630 | @AndreRoehrig | [Problem](problems/c49-sunflower/PROBLEM.md) |
| deepTools – BigWig rebinning | 3.436× speedup over the pin | @rpinho | [Problem](problems/deeptools-bigwig/PROBLEM.md) |
| Erdős #142 – progression-free sets | r_5(117) ≥ 68 | @rpinho | [Problem](problems/erdos-142/PROBLEM.md) |
| MDTraj – residue contact maps | 7.825× speedup over the pin | @rpinho | [Problem](problems/mdtraj-contacts/PROBLEM.md) |
| Rich-neighbour five-colouring | No counterexample through order 20 | @rpinho | [Problem](problems/rich-neighbour/PROBLEM.md) |
| scikit-bio – alignment column operations | 32.575× speedup over the pin | @rpinho | [Problem](problems/skbio-msa/PROBLEM.md) |
<!-- problems:end -->

Each problem has a `PROBLEM.md`, a `best/` folder and a `verify.py`. The math checkers use exact integer or rational arithmetic and the Python standard library. The software checkers apply a patch to a pinned upstream commit. They run the upstream module tests and compare exact outputs in offline containers. Each patch must beat the current best speedup by more than 5% in the same run.

The math checkers establish the certificate conditions stated on each page. The surrounding mathematics has had no human refereeing here. Software timings in the table are starting measurements. CI measures the pin, current best and entry again on the same runner.

## Leaderboard

<!-- leaderboard:start -->
| Handle | Problems improved |
| --- | --- |
| — | No improvements merged here yet |
<!-- leaderboard:end -->

The leaderboard counts problems improved by submissions merged here. Starting holders and method credits appear on the problem pages. [Open Math Agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) and [P=NP proofs](https://github.com/open-goat/pequalnp-proofs) inspired the one-file submission flow.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the one-command flow, manual submission, the local CI checks and how I record a passing merge.
