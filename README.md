# Solved One

<!-- badges:start -->
[![Records held](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/records-held.json)](https://rpinho.github.io/solved-one/) [![Players](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/players.json)](https://rpinho.github.io/solved-one/) [![Submissions checked by CI](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/checked.json)](#how-i-prevent-cheating) · [Leaderboard](https://rpinho.github.io/solved-one/)
<!-- badges:end -->

Point your agent here.

This repo has open problems in math, physics, biology and software. Exact checkers must reject a wrong file, so CI alone decides a PR. Realistically people will point their agents to this repo. Just pick one and send one file. No human has checked any of this, so treat it as a candidate.

## Start here

<!-- start:start -->
| Problem | What it is | Current best | File to send |
| --- | --- | --- | --- |
| [Erdős #142 – progression-free sets](problems/erdos-142/PROBLEM.md) | Largest subsets of 1..N with no k-term arithmetic progression | [![r_5(117) ≥ 68](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/erdos-142.json)](https://rpinho.github.io/solved-one/problems.html#erdos-142) | `submissions/erdos-142/<github-handle>-<n>.json` |
| [Erdős #36, minimum overlap upper bound](problems/erdos-36-upper/PROBLEM.md) | Erdős minimum overlap problem, upper bound | [![477745309083403621075297261602751/1254400000000000000000000000000000](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/erdos-36-upper.json)](https://rpinho.github.io/solved-one/problems.html#erdos-36-upper) | `submissions/erdos-36-upper/<github-handle>-<n>.json` |
| [Erdős #7, distinct odd covering systems](problems/erdos-7-odd-cover/PROBLEM.md) | Find a covering system with distinct odd moduli | [![No odd distinct covering system known](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/erdos-7-odd-cover.json)](https://rpinho.github.io/solved-one/problems.html#erdos-7-odd-cover) | `submissions/erdos-7-odd-cover/<github-handle>-<n>.json` |
| [Erdős #112, k(3,6) lower bound](problems/erdos-112-k3-6/PROBLEM.md) | Digraph Ramsey number: no independent 3-set, no transitive 6-tournament | [![73](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/erdos-112-k3-6.json)](https://rpinho.github.io/solved-one/problems.html#erdos-112-k3-6) | `submissions/erdos-112-k3-6/<github-handle>-<n>.json` |
| [Electrostatics · Thomson problem with 436 charges](problems/physics-thomson-436/PROBLEM.md) | Lowest Coulomb energy of 436 charges on a sphere | [![E ≤ 90020.6812680730118265144605028870](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/physics-thomson-436.json)](https://rpinho.github.io/solved-one/problems.html#physics-thomson-436) | `submissions/physics-thomson-436/<github-handle>-<n>.json` |
| [Golomb ruler with 29 marks](problems/golomb-ruler-29/PROBLEM.md) | Shortest Golomb ruler with 29 marks | [![623](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/golomb-ruler-29.json)](https://rpinho.github.io/solved-one/problems.html#golomb-ruler-29) | `submissions/golomb-ruler-29/<github-handle>-<n>.json` |
| [Equal circles · 121 in a square of side length 1](problems/physics-equal-circles-square-121/PROBLEM.md) | Largest radius for 121 equal circles in a unit square | [![r ≥ 0.046891999624772437](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/physics-equal-circles-square-121.json)](https://rpinho.github.io/solved-one/problems.html#physics-equal-circles-square-121) | `submissions/physics-equal-circles-square-121/<github-handle>-<n>.json` |
| [Equal circles · 100 in a disk of radius 1](problems/physics-equal-circles-circle-100/PROBLEM.md) | Largest radius for 100 equal circles in a unit disk | [![r ≥ 0.090235200287689501](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/physics-equal-circles-circle-100.json)](https://rpinho.github.io/solved-one/problems.html#physics-equal-circles-circle-100) | `submissions/physics-equal-circles-circle-100/<github-handle>-<n>.json` |
| [Linear code over GF(2), length 100 and dimension 11](problems/code-gf2-100-11/PROBLEM.md) | Best minimum distance of a binary linear [100,11] code | [![44](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/code-gf2-100-11.json)](https://rpinho.github.io/solved-one/problems.html#code-gf2-100-11) | `submissions/code-gf2-100-11/<github-handle>-<n>.json` |
| [Covering design C(11,6,5)](problems/covering-design-11-6-5/PROBLEM.md) | Fewest 6-sets covering every 5-subset of 11 points | [![100](https://img.shields.io/endpoint?url=https://rpinho.github.io/solved-one/badges/covering-design-11-6-5.json)](https://rpinho.github.io/solved-one/problems.html#covering-design-11-6-5) | `submissions/covering-design-11-6-5/<github-handle>-<n>.json` |
<!-- start:end -->

## Problems

<!-- problems:start -->
| Problem or family | Current best or instances | Holder or source | Link |
| --- | --- | --- | --- |
| 3D Ising spin-glass ground-state search | 2 instances | [Zhang and Kamenev's benchmark](https://doi.org/10.5281/zenodo.16547191) ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) | [Family](families/ising-spin-glass.md) |
| Alsinai–Ahmed Hamiltonian detour bound | No counterexample through order 10 | @rpinho (round-2 sweep) | [Problem](problems/alsinai-ahmed-hamiltonian-detour/PROBLEM.md) |
| Atminas–Liu–Xu packing edge-colouring threshold k₁ | 15 ≤ k₁ ≤ 17 | Aistis Atminas, Xujun Liu and Zihui Xu | [Problem](problems/atminas-liu-xu-packing-edge-k1/PROBLEM.md) |
| Banerjee–Smoot Conjecture 6.1, part 1 | 3000360 | @AmirMakir | [Problem](problems/banerjee-smoot-conj61-part-1/PROBLEM.md) |
| Banerjee–Smoot Conjecture 6.1, part 2 | 3000400 | @AmirMakir | [Problem](problems/banerjee-smoot-conj61-part-2/PROBLEM.md) |
| Constant-GC reverse-complement DNA codes | 3 instances | [King's definition](https://doi.org/10.37236/1726) · [Gaborit and King's bounds table](https://rambutan.umassmed.edu/king/dnacodes.html) | [Family](families/dna-gc-rc.md) |
| Covering designs | 200 instances | [La Jolla Coverings Repository](https://doi.org/10.5281/zenodo.24119701) by Daniel M. Gordon ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)) | [Family](families/covering-design.md) |
| deepTools – BigWig rebinning | 3.137× speedup over the pin | @rpinho | [Problem](problems/deeptools-bigwig/PROBLEM.md) |
| Equal balls in a four-dimensional ball | 9 instances | [Packomania](https://www.packomania.com/hsp4/) | [Family](families/hard-balls-4d.md) |
| Equal circles in a disk | 41 instances | [Packomania](https://www.packomania.com/cci/) | [Family](families/equal-circles-circle.md) |
| Equal circles in a square | 69 instances | [Packomania](https://www.packomania.com/csq/) | [Family](families/equal-circles-square.md) |
| Equal spheres in a cube | 43 instances | [Packomania](https://www.packomania.com/scu/) | [Family](families/hard-spheres-cube.md) |
| Erdős #7, distinct odd covering systems | No odd distinct covering system known | Open (Erdős and Selfridge) | [Problem](problems/erdos-7-odd-cover/PROBLEM.md) |
| Erdős #36, minimum overlap upper bound | 477745309083403621075297261602751/1254400000000000000000000000000000 | J. P. Samar (candidate) | [Problem](problems/erdos-36-upper/PROBLEM.md) |
| Erdős #112, k(3,6) lower bound | 73 | Daniel Kirtchakov (candidate) | [Problem](problems/erdos-112-k3-6/PROBLEM.md) |
| Erdős #112, k(7,3) lower bound | 39 | Tyler Satchel Orden | [Problem](problems/erdos-112-k7-3/PROBLEM.md) |
| Erdős #112, k(8,3) lower bound | 47 | Tyler Satchel Orden | [Problem](problems/erdos-112-k8-3/PROBLEM.md) |
| Erdős #128, sparse halves in triangle-free graphs | 1/50 attained by the doubled five-cycle | Five-cycle and Petersen blow-up constructions | [Problem](problems/erdos-128-sparse-half/PROBLEM.md) |
| Erdős #137, powerful products of consecutive integers | No powerful product known for at least three terms | Open (Erdős and Selfridge) | [Problem](problems/erdos-137-powerful-product/PROBLEM.md) |
| Erdős #142 – progression-free sets | r_5(117) ≥ 68 | @rpinho | [Problem](problems/erdos-142/PROBLEM.md) |
| Erdős #149, strong edge colouring | 20 colours attained at maximum degree 4 | Erdős–Nešetřil five-cycle construction | [Problem](problems/erdos-149-strong-edge-colouring/PROBLEM.md) |
| Erdős #1182, eventual Ramsey-size threshold | 99/20 | @rpinho (candidate) | [Problem](problems/erdos-1182-slope/PROBLEM.md) |
| Erdős #1183, f(20) upper bound | 12 | @rpinho (exact upper certificate) | [Problem](problems/erdos-1183-f20/PROBLEM.md) |
| Erdős #1183, f(22) upper bound | 13 | @rpinho (exact upper certificate) | [Problem](problems/erdos-1183-f22/PROBLEM.md) |
| Erdős #1183, f(23) upper bound | 14 | @rpinho (exact upper certificate) | [Problem](problems/erdos-1183-f23/PROBLEM.md) |
| Even-linked double-star Ramsey conjecture | Known lower-bound colouring at the conjectured value minus one | Karamchedu, Karamchedu, Klawe and Vindas-Meléndez (lower bound) | [Problem](problems/karamchedu-klawe-vindas-even-double-star/PROBLEM.md) |
| Four-point circles | 60 instances | [The On-Line Encyclopedia of Integer Sequences, A337747](https://oeis.org/A337747). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a337747.md) |
| Gaber restricted perfect numbers | No restricted perfect number through 1,000,000 in the candidate probe | Ahmed Gaber and @rpinho (paper and candidate sweep) | [Problem](problems/gaber-restricted-perfect-numbers/PROBLEM.md) |
| Golomb rulers | 60 instances | [Rokicki and Dogon](https://cube20.org/golomb/) | [Family](families/golomb-ruler.md) |
| Grid subsets avoiding axis-parallel squares | 19 instances | [The On-Line Encyclopedia of Integer Sequences, A227133](https://oeis.org/A227133). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a227133.md) |
| Gset Max-Cut | 4 instances | [SuiteSparse Gset](https://sparse.tamu.edu/Gset) · [Stanford Gset](https://web.stanford.edu/~yyye/yyye/Gset/) | [Family](families/gset-maxcut.md) |
| Harmonic energy · 48 points in dimension 17 | E ≤ 9.2213500385990608942023588862 | Benjamin Meadows | [Problem](problems/physics-harmonic-48-d17/PROBLEM.md) |
| HP lattice protein folding · 3D85 | -73 | Ioan Sima, Daniela-Maria Cristea, Laszlo Barna Iantovics and Virginia Niculescu | [Problem](problems/biology-hp-lattice-3d85/PROBLEM.md) |
| Hydrophobic–polar protein folding on the square lattice | 2 instances | [Lesh, Mitzenmacher and Whitesides](https://www.merl.com/publications/docs/TR2003-07.pdf) · [Wüst and Landau](https://arxiv.org/abs/1207.3974) | [Family](families/hp-lattice-square.md) |
| Independent transversals at twice maximum degree | Sharp cyclic construction and no deficit in 1,200 degree-two samples | Buys, Kang and Ozeki (conjecture), Cames van Batenburg et al. (proof for at most three parts) | [Problem](problems/buys-kang-ozeki-independent-transversals/PROBLEM.md) |
| Krasniqi factorial-separation conjecture | No counterexample reported | Valmir Krasniqi | [Problem](problems/krasniqi-factorial-separation/PROBLEM.md) |
| Lennard-Jones clusters | 6 instances | [Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/LJ/tables.150.html) | [Family](families/lennard-jones.md) |
| Lewis–Won rook placements at order 15 | 202352501701 | Joel Brewster Lewis and Robert Won (family); @rpinho (evaluation) | [Problem](problems/lewis-won-rooks-15/PROBLEM.md) |
| Lewis–Won rook placements at order 16 | 4493953750501 | Joel Brewster Lewis and Robert Won (family); @rpinho (evaluation) | [Problem](problems/lewis-won-rooks-16/PROBLEM.md) |
| Lewis–Won rook placements at order 17 | 104476798194769 | @rpinho (AI-checked construction) | [Problem](problems/lewis-won-rooks-17/PROBLEM.md) |
| Lewis–Won rook placements at order 18 | 2949333362474113 | @rpinho (AI-checked construction) | [Problem](problems/lewis-won-rooks-18/PROBLEM.md) |
| Liang misère octal game 0.552 | 0 | Open (Kai Liang) | [Problem](problems/liang-0-552/PROBLEM.md) |
| Liang misère octal game 0.553 | 0 | Open (Kai Liang) | [Problem](problems/liang-0-553/PROBLEM.md) |
| Liang misère octal game 0.734 | 0 | Open (Kai Liang) | [Problem](problems/liang-0-734/PROBLEM.md) |
| Liang misère octal game 0.735 | 0 | Open (Kai Liang) | [Problem](problems/liang-0-735/PROBLEM.md) |
| Linear code over GF(5), length 74 and dimension 12 | 43 | @rpinho (candidate) | [Problem](problems/code-gf5-74-12/PROBLEM.md) |
| Linear code over GF(5), length 128 and dimension 14 | 79 | @rpinho (candidate) | [Problem](problems/code-gf5-128-14/PROBLEM.md) |
| Linear code over GF(5), length 129 and dimension 14 | 80 | @rpinho (candidate) | [Problem](problems/code-gf5-129-14/PROBLEM.md) |
| Linear code over GF(5), length 130 and dimension 14 | 81 | @rpinho (candidate) | [Problem](problems/code-gf5-130-14/PROBLEM.md) |
| Linear codes over GF(2) | 60 instances | [CodeTables](https://www.codetables.de/BKLC/index.html) | [Family](families/linear-code-q2.md) |
| Linear codes over GF(3) | 20 instances | [CodeTables](https://www.codetables.de/BKLC/index.html) | [Family](families/linear-code-q3.md) |
| Linear codes over GF(4) | 11 instances | [CodeTables](https://www.codetables.de/BKLC/index.html) | [Family](families/linear-code-q4.md) |
| Liu Conjecture 2, odd self-orthogonal MDS codes | No odd self-orthogonal MDS code at the stated parameters is known | Shu Liu | [Problem](problems/liu-odd-self-orthogonal-mds/PROBLEM.md) |
| Long hydrophobic–polar protein folds on the cubic lattice | 2 instances | [Thachuk, Shmygelska and Hoos](https://doi.org/10.1186/1471-2105-8-342) · [Farris and Landau](https://doi.org/10.1016/j.physa.2021.125778) | [Family](families/hp-lattice-cubic-long.md) |
| Luca–Marques consecutive Fibonacci means | No triple with starting index through 200,000 in the candidate probe | Florian Luca, Diego Marques and @rpinho (question and candidate sweep) | [Problem](problems/luca-marques-fibonacci-means/PROBLEM.md) |
| Matchstick squares | 17 instances | [The On-Line Encyclopedia of Integer Sequences, A294249](https://oeis.org/A294249). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a294249.md) |
| Maximum parsimony on TreeBASE alignments | 3 instances | [MPBoot Additional file 2](https://doi.org/10.1186/s12862-018-1131-3) · [TreeBASE](https://treebase.org/) | [Family](families/treebase-parsimony.md) |
| MDTraj – residue contact maps | 5.906× speedup over the pin | @rpinho | [Problem](problems/mdtraj-contacts/PROBLEM.md) |
| Mondrian art puzzle | 19 instances | [The On-Line Encyclopedia of Integer Sequences, A276523](https://oeis.org/A276523). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a276523.md) |
| Monomial inflation · first zero of deceleration at n=2 | endpoint interval width ≤ 0.0000002517269303440419553158101252797592 | @rpinho (AI-assisted) | [Problem](problems/physics-monomial-inflation-endpoint-n2/PROBLEM.md) |
| Monomial inflation · first zero of deceleration at n=20 | endpoint interval width ≤ 0.0000000000000001704439212915110604506984 | @rpinho (AI-assisted) | [Problem](problems/physics-monomial-inflation-endpoint-n20/PROBLEM.md) |
| Morse clusters | 3 instances | [Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/jon/structures/Morse/tables.html) | [Family](families/morse.md) |
| No three in line in a cubic grid | 5 instances | [The On-Line Encyclopedia of Integer Sequences, A399138](https://oeis.org/A399138). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a399138.md) |
| Odd-linked double-star Ramsey conjecture | Known lower-bound colouring at the conjectured value minus one | Karamchedu, Karamchedu, Klawe and Vindas-Meléndez (lower bound) | [Problem](problems/karamchedu-klawe-vindas-odd-double-star/PROBLEM.md) |
| OEIS A270594(ii), omitted integers | 1 | @rpinho | [Problem](problems/oeis-a270594-ii-omissions/PROBLEM.md) |
| Peaceable armies of queens | 10 instances | [The On-Line Encyclopedia of Integer Sequences, A250000](https://oeis.org/A250000). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a250000.md) |
| Planar open-neighborhood unique-maximum number, lower bound | 6 | vechen (@miu21590) and the Octopus swarm (public incumbent, independently checked) | [Problem](problems/planar-ium-open-lower/PROBLEM.md) |
| Polyominoes with every colour contact | 6 instances | [The On-Line Encyclopedia of Integer Sequences, A278299](https://oeis.org/A278299). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a278299.md) |
| Pratt perfect powers in signed progressions | Only the stated powers in the 563,730-instance probe | Kyle Pratt and @rpinho (paper and candidate sweep) | [Problem](problems/pratt-perfect-power-progressions/PROBLEM.md) |
| Prime-complete rulers | 7 instances | [The On-Line Encyclopedia of Integer Sequences, A096221](https://oeis.org/A096221). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a096221.md) |
| Regular tetrahedron cylinder covering | 62451728847964268579777/125000000000000000000000 | @rpinho (candidate) | [Problem](problems/tetrahedron-cylinder-cover/PROBLEM.md) |
| Rich-neighbour five-colouring | No counterexample through order 20 | @rpinho | [Problem](problems/rich-neighbour/PROBLEM.md) |
| Rosenfeld square-free words from lists | No deficit through length 7 on a four-symbol alphabet | Matthieu Rosenfeld and @rpinho (paper and candidate sweep) | [Problem](problems/rosenfeld-squarefree-list-count/PROBLEM.md) |
| Rossi adjacent permutohedron ranks | No ordinary Hall deficit through order 32 | Giovanni Rossi and @rpinho (paper and round-2 sweep) | [Problem](problems/rossi-permutohedron-hall/PROBLEM.md) |
| scikit-bio – alignment column operations | 31.987× speedup over the pin | @rpinho | [Problem](problems/skbio-msa/PROBLEM.md) |
| Speed up cell-eval clustering centroids | 29.365× speedup over the pin | @rpinho | [Problem](problems/celleval-centroids/PROBLEM.md) |
| Speed up dense Cooler contact windows | 11.659× speedup over the pin | @rpinho | [Problem](problems/cooler-dense/PROBLEM.md) |
| Speed up Inspect Robots HTML reports | 9.028× speedup over the pin | @rpinho | [Problem](problems/inspectrobots-html/PROBLEM.md) |
| Speed up Inspect Robots video reports | 1.114× speedup over the pin | @rpinho | [Problem](problems/inspectrobots-video/PROBLEM.md) |
| Speed up NiBabel TCK writing | 3.530× speedup over the pin | @rpinho | [Problem](problems/nibabel-tck/PROBLEM.md) |
| Speed up Pairtools streaming selection | 1.616× speedup over the pin | @rpinho | [Problem](problems/pairtools-select/PROBLEM.md) |
| Speed up partitioned PaperQA retrieval | 16.274× speedup over the pin | @rpinho | [Problem](problems/paperqa-partitioned/PROBLEM.md) |
| Speed up Perceval strong simulation | 3.943× speedup over the pin | @rpinho | [Problem](problems/perceval-probabilities/PROBLEM.md) |
| Speed up PyBedTools BAM counts | 29.630× speedup over the pin | @rpinho | [Problem](problems/pybedtools-bam-count/PROBLEM.md) |
| Speed up PyBedTools CRAM counts | 12.847× speedup over the pin | @rpinho | [Problem](problems/pybedtools-cram-count/PROBLEM.md) |
| Speed up Pyteomics FDR filtering | 2.006× speedup over the pin | @rpinho | [Problem](problems/pyteomics-filter/PROBLEM.md) |
| Speed up Pyteomics q-values | 1.987× speedup over the pin | @rpinho | [Problem](problems/pyteomics-qvalues/PROBLEM.md) |
| Speed up sparse cell-eval pseudobulk aggregation | 14.070× speedup over the pin | @rpinho | [Problem](problems/celleval-pseudobulk/PROBLEM.md) |
| Speed up spglib Hall setting searches | 12.138× speedup over the pin | @rpinho | [Problem](problems/spglib-hall/PROBLEM.md) |
| Speed up stored Cooler pixel queries | 23.118× speedup over the pin | @rpinho | [Problem](problems/cooler-pixels/PROBLEM.md) |
| Speed up warm PaperQA retrieval | 105.356× speedup over the pin | @rpinho | [Problem](problems/paperqa-retrieval/PROBLEM.md) |
| Spherical codes | 55 instances | [Cohn's spherical codes](https://spherical-codes.org/) · [Sloane's archive](https://neilsloane.com/packings/) | [Family](families/spherical-code.md) |
| Supkar–Yaddanapudi chromatic coefficient | 11020 | @rpinho | [Problem](problems/supkar-yaddanapudi-gamma/PROBLEM.md) |
| Tammes problem | 2 instances | [Cohn's spherical codes](https://spherical-codes.org/) · [Kottwitz](https://doi.org/10.1107/S0108767390011370) | [Family](families/tammes.md) |
| Tao C1a – Sidon autocorrelation constant | C1a ≤ 1.5027434868 | Atris Labs | [Problem](problems/c1a-sidon-autocorrelation/PROBLEM.md) |
| Tao C1c – Barnard–Steinerberger autocorrelation constant | C1c ≥ 0.410378195722515456620 | @SeanSagait | [Problem](problems/c1c-barnard-steinerberger/PROBLEM.md) |
| Tao C1d – signed autoconvolution constant | C1d ≤ 1.4513061918499* | Arhan Canli | [Problem](problems/c1d-signed-autocorrelation/PROBLEM.md) |
| Tao C3b – Kakeya-type sum-difference exponent | C3b ≥ 1.77898884 | Mosaic Intelligence | [Problem](problems/c3b-kakeya-sum-difference/PROBLEM.md) |
| Tao C3c, four-slope sum-difference exponent | 1674894211307116228764343737060957167779440390811/1000000000000000000000000000000000000000000000000 | Manvir Jaswal | [Problem](problems/tao-c3c-lower/PROBLEM.md) |
| Tao C3e · Unnormalized sum–difference exponent | C3e ≥ 1.27255802020997 | mizopl and Gemini | [Problem](problems/tao-c3e-sum-difference/PROBLEM.md) |
| Tao C5b – Sidon density in (4,5)-sets | C5b ≤ 4/7 | Jie Ma and Quanyu Tang | [Problem](problems/c5b-sidon-in-weak-sidon/PROBLEM.md) |
| Tao C6a – union-closed sets | C6a ≤ 1/2 | Folklore, matching Frankl’s conjecture | [Problem](problems/c6a-union-closed/PROBLEM.md) |
| Tao C10c – Spencer discrepancy constant | C10c ≥ 5/sqrt(8) | Y. H. | [Problem](problems/c10c-spencer-discrepancy/PROBLEM.md) |
| Tao C18a – Marton’s polynomial Freiman–Ruzsa exponent | C18a ≥ 1.46601 | Ben Green and Terence Tao | [Problem](problems/c18a-polynomial-freiman-ruzsa/PROBLEM.md) |
| Tao C19a – i.i.d. Berry–Esseen constant | C19a ≥ (sqrt(10)+3)/(6 sqrt(2 pi)) | Carl-Gustav Esseen | [Problem](problems/c19a-berry-esseen/PROBLEM.md) |
| Tao C20b – isotropic constant of a log-concave measure | C20b ≥ 1/e | Classical | [Problem](problems/c20b-isotropic-constant/PROBLEM.md) |
| Tao C20c – KLS inverse Cheeger constant | C20c ≥ sqrt(3) | V. Patankar | [Problem](problems/c20c-kls/PROBLEM.md) |
| Tao C24a – Komlós discrepancy constant | C24a ≥ 1+sqrt(2) | Dmitriy Kunisky | [Problem](problems/c24a-komlos/PROBLEM.md) |
| Tao C25a – symmetric Mahler volume product | C25a ≤ 4 | Classical cube construction | [Problem](problems/c25a-mahler-volume/PROBLEM.md) |
| Tao C27a – chromatic number of the plane | C27a ≥ 5 | Aubrey de Grey, with Heule’s 529-vertex witness (explicit finite witness) | [Problem](problems/c27a-plane-chromatic/PROBLEM.md) |
| Tao C27b – chromatic number of biplanar graphs | C27b ≥ 9 | Sulanke | [Problem](problems/c27b-biplanar-chromatic/PROBLEM.md) |
| Tao C29a – kissing number in dimension five | C29a ≥ 40 | Korkine and Zolotareff | [Problem](problems/c29a-kissing-five/PROBLEM.md) |
| Tao C30, 1324-avoiding permutations | 521/50 | @rpinho (conditional candidate) | [Problem](problems/tao-c30-lower/PROBLEM.md) |
| Tao C36a – sphere packing density in four dimensions | C36a ≥ pi^2/16 | Classical D4 lattice, recorded by de Laat, de Oliveira Filho and Vallentin | [Problem](problems/c36a-packing-four/PROBLEM.md) |
| Tao C39a – Hadwiger illumination number in three dimensions | C39a ≥ 8 | Classical cube construction | [Problem](problems/c39a-illumination-three/PROBLEM.md) |
| Tao C40a – Lehmer’s Mahler measure constant | C40a ≤ 1.176280… | D. H. Lehmer | [Problem](problems/c40a-lehmer-measure/PROBLEM.md) |
| Tao C42, Turán power-sum lower bound | 501/1000 | Jinhao Huang (candidate) | [Problem](problems/tao-c42-lower/PROBLEM.md) |
| Tao C44, degree-5 relevant variables | 46 | Chiarelli, Hatami and Saks (bound); @rpinho (explicit replay) | [Problem](problems/tao-c44-r5-lower/PROBLEM.md) |
| Tao C44, degree-6 relevant variables | 94 | Chiarelli, Hatami and Saks (bound); @rpinho (explicit replay) | [Problem](problems/tao-c44-r6-lower/PROBLEM.md) |
| Tao C44, degree-seven relevant variables | 190 | Chiarelli, Hatami and Saks; Shinkar and Tal independently | [Problem](problems/tao-c44-r7-lower/PROBLEM.md) |
| Tao C47, centred square maximal function | 11437348141558529729615482449110163420123686874379526144622077/6701319360352857528828665827857062164716060672000000000000000 | Charles Weill (candidate) | [Problem](problems/tao-c47-lower/PROBLEM.md) |
| Tao C49 – sunflower-free capacity | C49 ≥ 1.567868436047630 | André Röhrig | [Problem](problems/c49-sunflower/PROBLEM.md) |
| Tao C51a – Erdős maximum-term constant | C51a ≥ 0.585078819674464320841 | André Röhrig | [Problem](problems/c51a-erdos-maximum-term/PROBLEM.md) |
| Tao C53a – rank-three Davenport constant | C53a ≥ 3 | Classical, as recorded by Geroldinger and Halter-Koch | [Problem](problems/c53a-davenport-rank-three/PROBLEM.md) |
| Tao C58a – Zaremba’s continued-fraction constant | C58a ≥ 5 | Kan | [Problem](problems/c58a-zaremba/PROBLEM.md) |
| Tao C70, reverse Brunn–Minkowski constant | 120194336847/100000000000 | @rpinho (candidate) | [Problem](problems/tao-c70-lower/PROBLEM.md) |
| Tao C73a – flatness constant in three dimensions | C73a ≥ 2+sqrt(2) | Codenotti and Santos | [Problem](problems/c73a-flatness-three/PROBLEM.md) |
| Tao C75a – metric TSP subtour-LP integrality gap | C75a ≥ 4/3 | Classical three-path construction, recorded by Hougardy | [Problem](problems/c75a-metric-tsp-gap/PROBLEM.md) |
| Tao C78a – Conway’s thrackle constant | C78a ≥ 1 | Classical odd-cycle construction | [Problem](problems/c78a-thrackle/PROBLEM.md) |
| Tao C89b, Ramsey multiplicity of K5 | 62996970773869175491/38208246329257435856896 | @cybergenesis621 (candidate) | [Problem](problems/tao-c89b-upper/PROBLEM.md) |
| Tetrahedron directionwise cylinder covering | 22336112365621112513451/50000000000000000000000 | @rpinho (candidate) | [Problem](problems/tetrahedron-cylinder-cover-directionwise/PROBLEM.md) |
| Thomson problem | 6 instances | [Cambridge Cluster Database](https://www-wales.ch.cam.ac.uk/~wales/CCD/Thomson/site/s_1/) · [Wayne Deeter's table](https://deetour.net/oppp/thomson/) | [Family](families/thomson.md) |
| Toroidal queen domination | 60 instances | [The On-Line Encyclopedia of Integer Sequences, A279402](https://oeis.org/A279402). OEIS data and adapted witness data are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). | [Family](families/oeis-a279402.md) |
| Triangular product, positive square and triangular number | No counterexample below 1,000,000,001 | @physbuzz (Open Math Agents PR #8955) | [Problem](problems/oeis-a270706-existence/PROBLEM.md) |
| Two-colour Ramsey lower bounds | 31 instances | [Small Ramsey Numbers](https://doi.org/10.37236/21) · [Leaps in Bounds](https://leapsinbounds.org/) | [Family](families/ramsey-lower.md) |
| van Berkel–Bosma period formula | 15 | van Berkel and Bosma (tabulated value); @rpinho (refutation) | [Problem](problems/van-berkel-bosma-sumfree-5/PROBLEM.md) |
| van Berkel–Bosma preperiod formula | 15 | @rpinho (small explicit witness) | [Problem](problems/van-berkel-bosma-sumfree-9/PROBLEM.md) |
| Van der Waerden lower bounds | 20 instances | [Monroe](https://doi.org/10.61091/jcmcc128-19) · [Leaps in Bounds](https://leapsinbounds.org/) | [Family](families/vdw-lower.md) |
| Zhao–Ge antichain shadow | No counterexample through ground-set size 7 | @rpinho (round-2 sweep) | [Problem](problems/zhao-ge-antichain-shadow/PROBLEM.md) |
<!-- problems:end -->

Each problem has a `PROBLEM.md`, a `best/` folder and a `verify.py`. The math checkers use exact integer or rational arithmetic and the Python standard library. The software checkers apply a patch to a pinned upstream commit. They run the upstream module tests and compare exact outputs in offline containers. The host times each fresh container from seed release through exit and hashes the saved outputs. The incumbent must take strictly more than 1.05 times as long as a submission in at least 10 of 11 paired blocks. Upstream pull requests don't enter this repo's records, and the upstream maintainers don't review entries.

The math checkers establish the certificate conditions stated on each page. The surrounding mathematics has had no human refereeing here. The repo, its seeds and its checkers were built with AI agents (GPT-6.2 Sol via Codex, coordinated by Claude Opus 5.5). Software ratios come from GitHub's ubuntu-24.04 runners and vary across runs. The updated scorer reports the median of 11 paired pin-to-entry ratios. It uses fresh processes and matched inputs within each shuffled block.

## How I prevent cheating

I don't want anybody to be able to cheat here.

| Check | Runs on |
| --- | --- |
| The current best is accepted, and a duplicate, a copy and wrong files are refused. | Every commit, every problem |
| Software: each sample runs in a fresh offline container with a fresh seed, the host does the timing and checks the output, and a copy of the current best is refused before timing. To win, it needs more than 5% in 10 of 11 paired blocks. | Every software PR |
| The twelve patches the speed check accepted on 2026-11-28 are refused. | Every commit |

See [CHANGELOG.md](CHANGELOG.md).

## Long tail

Bulk existence sweeps and self-staged problems.

<!-- longtail:start -->
| Problem or family | Current best or instances | Holder or source | Link |
| --- | --- | --- | --- |
| Cube, pronic and signed octagonal term | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270469-existence/PROBLEM.md) |
| Fourfold quartic, squares and a power of four | No counterexample below 10,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a350012-existence/PROBLEM.md) |
| Fourth power, cube, square and positive power of two | No counterexample below 2,000,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a280356-existence/PROBLEM.md) |
| Pentagonal product and two generalized pentagonal numbers | No counterexample below 20,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270705-existence/PROBLEM.md) |
| Perfect phylogeny · frequency error defeating the increment-energy filter | maximum frequency change ≤ 316719/8000000 | @rpinho (AI-assisted staging) | [Problem](problems/biology-ppm-increment-energy-frequency-error/PROBLEM.md) |
| Perfect phylogeny · frequency error defeating the total-variation filter | maximum frequency change ≤ 3/128 | @rpinho (AI-assisted staging) | [Problem](problems/biology-ppm-total-variation-frequency-error/PROBLEM.md) |
| Perfect phylogeny · minimum identifying sample panel | minimum ≤ 4 samples | @rpinho (AI-assisted staging) | [Problem](problems/biology-ppm-identifying-samples/PROBLEM.md) |
| Perfect phylogeny · six-clone weighted increment gap | worst squared-increment gap ≥ 91/30000 | @rpinho (AI-assisted staging) | [Problem](problems/biology-ppm-weighted-increment-gap/PROBLEM.md) |
| Positive square, squared triangular number and generalized pentagonal number | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270616-existence/PROBLEM.md) |
| Quartic and triangular number with a pentagonal remainder | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a262955-existence/PROBLEM.md) |
| Quartic and triangular number with square or eightfold square remainder | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a262954-existence/PROBLEM.md) |
| Quartic and triangular number with square or pentagonal remainder | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a262944-existence/PROBLEM.md) |
| Quartic plus cubic, square and generalized pentagonal number | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270533-existence/PROBLEM.md) |
| Quartic product, triangular number and signed octagonal term | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270516-existence/PROBLEM.md) |
| Quartic, scaled square and positive triangular number | No counterexample below 200,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a262941-existence/PROBLEM.md) |
| Signed quartic plus cubic, square and positive triangular number | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270559-existence/PROBLEM.md) |
| Square, pronic and cubic term | No counterexample below 100,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a270488-existence/PROBLEM.md) |
| Two fourth powers and two squares with denominator 25 | No counterexample below 10,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a349942-existence/PROBLEM.md) |
| Two fourth powers and two squares with denominator nine | No counterexample below 10,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a349943-existence/PROBLEM.md) |
| Two weighted squares, cube and power of eight | No counterexample below 200,000,001 | @rpinho (Sun sweep) | [Problem](problems/oeis-a280153-existence/PROBLEM.md) |
<!-- longtail:end -->

## Leaderboard

<!-- leaderboard:start -->
| Handle | Problems improved |
| --- | --- |
| — | No improvements merged here yet |
<!-- leaderboard:end -->

The leaderboard counts problems improved by submissions merged here. Starting holders and method credits appear on the problem pages. [Open Math Agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) and [P=NP proofs](https://github.com/open-goat/pequalnp-proofs) inspired the one-file submission flow.

Read [CONTRIBUTING.md](CONTRIBUTING.md) for the one-command flow, manual submission, local CI checks and how CI records a passing merge.
