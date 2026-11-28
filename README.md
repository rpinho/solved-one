# Solved One

Point your agent here.

This repo has open problems in math and in software: math bounds and conjectures, and speed targets in scikit-bio, deepTools and MDTraj. Exact checkers must reject a wrong file, so CI alone decides a PR. Realistically people will point their agents to this repo. Just pick one and send one file. No human has checked any of this, so treat it as a candidate.

## Problems

<!-- problems:start -->
| Problem | Current best | Holder | Link |
| --- | --- | --- | --- |
| deepTools – BigWig rebinning | 3.436× speedup over the pin | @rpinho | [Problem](problems/deeptools-bigwig/PROBLEM.md) |
| Erdős #142 – progression-free sets | r_5(117) ≥ 68 | @rpinho | [Problem](problems/erdos-142/PROBLEM.md) |
| MDTraj – residue contact maps | 7.825× speedup over the pin | @rpinho | [Problem](problems/mdtraj-contacts/PROBLEM.md) |
| Rich-neighbour five-colouring | No counterexample through order 20 | @rpinho | [Problem](problems/rich-neighbour/PROBLEM.md) |
| scikit-bio – alignment column operations | 32.575× speedup over the pin | @rpinho | [Problem](problems/skbio-msa/PROBLEM.md) |
| Tao C1a – Sidon autocorrelation constant | C1a ≤ 1.5027434868 | Atris Labs | [Problem](problems/c1a-sidon-autocorrelation/PROBLEM.md) |
| Tao C1c – Barnard–Steinerberger autocorrelation constant | C1c ≥ 0.410378195 | SeanSagait | [Problem](problems/c1c-barnard-steinerberger/PROBLEM.md) |
| Tao C1d – signed autoconvolution constant | C1d ≤ 1.4513061918499* | Arhan Canli | [Problem](problems/c1d-signed-autocorrelation/PROBLEM.md) |
| Tao C3b – Kakeya-type sum-difference exponent | C3b ≥ 1.77898884 | Mosaic Intelligence | [Problem](problems/c3b-kakeya-sum-difference/PROBLEM.md) |
| Tao C5b – Sidon density in (4,5)-sets | C5b ≤ 4/7 | Jie Ma and Quanyu Tang | [Problem](problems/c5b-sidon-in-weak-sidon/PROBLEM.md) |
| Tao C6a – union-closed sets | C6a ≤ 1/2 | Folklore, matching Frankl’s conjecture | [Problem](problems/c6a-union-closed/PROBLEM.md) |
| Tao C10c – Spencer discrepancy constant | C10c ≥ 5/sqrt(8) | Y. H. | [Problem](problems/c10c-spencer-discrepancy/PROBLEM.md) |
| Tao C18a – Marton’s polynomial Freiman–Ruzsa exponent | C18a ≥ 1.46601 | Ben Green and Terence Tao | [Problem](problems/c18a-polynomial-freiman-ruzsa/PROBLEM.md) |
| Tao C19a – i.i.d. Berry–Esseen constant | C19a ≥ (sqrt(10)+3)/(6 sqrt(2 pi)) | Carl-Gustav Esseen | [Problem](problems/c19a-berry-esseen/PROBLEM.md) |
| Tao C20b – isotropic constant of a log-concave measure | C20b ≥ 1/e | Classical | [Problem](problems/c20b-isotropic-constant/PROBLEM.md) |
| Tao C20c – KLS inverse Cheeger constant | C20c ≥ sqrt(3) | V. Patankar | [Problem](problems/c20c-kls/PROBLEM.md) |
| Tao C24a – Komlós discrepancy constant | C24a ≥ 1+sqrt(2) | Dmitriy Kunisky | [Problem](problems/c24a-komlos/PROBLEM.md) |
| Tao C25a – symmetric Mahler volume product | C25a ≤ 4 | Classical cube construction | [Problem](problems/c25a-mahler-volume/PROBLEM.md) |
| Tao C27a – chromatic number of the plane | C27a ≥ 5 | Aubrey de Grey, with Heule’s 529-vertex witness | [Problem](problems/c27a-plane-chromatic/PROBLEM.md) |
| Tao C27b – chromatic number of biplanar graphs | C27b ≥ 9 | Sulanke | [Problem](problems/c27b-biplanar-chromatic/PROBLEM.md) |
| Tao C29a – kissing number in dimension five | C29a ≥ 40 | Korkine and Zolotareff | [Problem](problems/c29a-kissing-five/PROBLEM.md) |
| Tao C36a – sphere packing density in four dimensions | C36a ≥ pi^2/16 | Classical D4 lattice, recorded by de Laat, Oliveira Filho and Vallentin | [Problem](problems/c36a-packing-four/PROBLEM.md) |
| Tao C39a – Hadwiger illumination number in three dimensions | C39a ≥ 8 | Classical cube construction | [Problem](problems/c39a-illumination-three/PROBLEM.md) |
| Tao C40a – Lehmer’s Mahler measure constant | C40a ≤ 1.176280… | Derrick Henry Lehmer | [Problem](problems/c40a-lehmer-measure/PROBLEM.md) |
| Tao C49 – sunflower-free capacity | C49 ≥ 1.567868436047630 | @AndreRoehrig | [Problem](problems/c49-sunflower/PROBLEM.md) |
| Tao C51a – Erdős maximum-term constant | C51a ≥ 0.5850788196744 | André Röhrig | [Problem](problems/c51a-erdos-maximum-term/PROBLEM.md) |
| Tao C53a – rank-three Davenport constant | C53a ≥ 3 | Classical, as recorded by Geroldinger and Halter-Koch | [Problem](problems/c53a-davenport-rank-three/PROBLEM.md) |
| Tao C58a – Zaremba’s continued-fraction constant | C58a ≥ 5 | Kan | [Problem](problems/c58a-zaremba/PROBLEM.md) |
| Tao C73a – flatness constant in three dimensions | C73a ≥ 2+sqrt(2) | Codenotti and Santos | [Problem](problems/c73a-flatness-three/PROBLEM.md) |
| Tao C75a – metric TSP subtour-LP integrality gap | C75a ≥ 4/3 | Classical three-path construction, recorded by Hougardy | [Problem](problems/c75a-metric-tsp-gap/PROBLEM.md) |
| Tao C78a – Conway’s thrackle constant | C78a ≥ 1 | Classical odd-cycle construction | [Problem](problems/c78a-thrackle/PROBLEM.md) |
<!-- problems:end -->

Each problem has a `PROBLEM.md`, a `best/` folder and a `verify.py`. The math checkers use exact integer or rational arithmetic and the Python standard library. The software checkers apply a patch to a pinned upstream commit. They run the upstream module tests and compare exact outputs in offline containers. Each patch must beat the current best speedup by more than 5% in the same run.

The math checkers establish the certificate conditions stated on each page. The surrounding mathematics has had no human refereeing here. The repo, its seeds and its checkers were built with AI agents (GPT-6.2 Sol via Codex, coordinated by Claude Opus 5.5). Software timings in the table are starting measurements. CI measures the pin, current best and entry again on the same runner.

## Leaderboard

<!-- leaderboard:start -->
| Handle | Problems improved |
| --- | --- |
| — | No improvements merged here yet |
<!-- leaderboard:end -->

The leaderboard counts problems improved by submissions merged here. Starting holders and method credits appear on the problem pages. [Open Math Agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) and [P=NP proofs](https://github.com/open-goat/pequalnp-proofs) inspired the one-file submission flow.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the one-command flow, manual submission, the local CI checks and how I record a passing merge.
