# Changelog

## 2026-12-01

- Daniel Gordon confirmed that the La Jolla Covering Repository data is CC BY 4.0. Every covering-design problem now names the repository and links to [ljcr.dmgordon.org](https://ljcr.dmgordon.org).

## 2026-11-30

- Removed `liu-odd-self-orthogonal-mds`. Version 2 of Shu Liu's paper ([arXiv:2611.30048v2](https://arxiv.org/abs/2611.30048v2), 27 Nov 2026) proves the conjecture for prime $q$ and for $q=9$, which covers every field this page accepted ($q\le17$). The case left open, $q=p^m\ge25$ with $m\ge2$, is now Conjecture 1 of that version.

## 2026-11-29

- Perceval submissions reopen. Each sample repeats the timed call 640 times. At 1,280 repetitions the incumbent measured 4.246× and 4.292× over the pin in two local Docker runs and 4.395× on the hosted runner, but one hosted check of the unchanged pin then ran past the 45-minute limit, so samples now repeat half as often. The historical 3.943× record stays as published.
- Added a "Broader question on Left to Solve" link to 605 problem pages. Each of these problems is one instance, bound or record of an open question that Left to Solve lists, and all 605 stay here. The list is in [left-to-solve.json](left-to-solve.json). Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
- Removed 10 problems that Left to Solve already lists, so there is one home for each problem. Credit to Left to Solve (lefttosolve.com, Guillaume Baud).
  - `erdos-137-powerful-product` → [Erdos137.erdos_137](https://lefttosolve.com/p/Erdos137.erdos_137)
  - `erdos-7-odd-cover` → [Erdos7.erdos_7](https://lefttosolve.com/p/Erdos7.erdos_7)
  - `oeis-a262941-existence` → [oeis-a262941](https://lefttosolve.com/p/oeis-a262941)
  - `oeis-a270559-existence` → [oeis-a270559](https://lefttosolve.com/p/oeis-a270559)
  - `oeis-a350012-existence` → [oeis-a350012](https://lefttosolve.com/p/oeis-a350012)
  - `erdos-128-sparse-half` → [Erdos128.erdos_128](https://lefttosolve.com/p/Erdos128.erdos_128)
  - `c25a-mahler-volume` → [wpc-mahler-conjecture](https://lefttosolve.com/p/wpc-mahler-conjecture)
  - `c40a-lehmer-measure` → [LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.variants.best](https://lefttosolve.com/p/LehmerMahlerMeasureProblem.lehmer_mahler_measure_problem.variants.best)
  - `c6a-union-closed` → [Constant6a.c6a_upper_bound_improved](https://lefttosolve.com/p/Constant6a.c6a_upper_bound_improved)
  - `c78a-thrackle` → [wp-conway-s-thrackle-conjecture-that-thrackles-cannot-have-more-edges-than-vertices](https://lefttosolve.com/p/wp-conway-s-thrackle-conjecture-that-thrackles-cannot-have-more-edges-than-vertices)

- Packomania data, free use, per E. Specht by email 2026-11-29. Added 62 coordinate certificates, each passing its problem's checker at the stated record radius. [65 lower-scoring coordinate files](FLAGGED.md) are listed with their checker output.
- Perceval records are paused. On the hosted runner the current best measures about 1.04× against the pin, below the 1.05× margin, because importing Perceval and building the circuit take about 2 s per sample and the timed work about 80 ms. Perceval submissions are refused and its current-best timing control is skipped; its refusal controls still run. The 3.943× record stays as published. It reopens with more repetitions per sample once hosted CI minutes are back.
- Software records reopen. Each sample runs in a fresh offline container with a fresh seed, the host measures the duration from seed release to exit and hashes the output bytes, and a copy of the current best is refused before timing. A submission must beat the current best by more than 5% in at least 10 of 11 paired blocks; in 18 identical-code trials on the hosted runner, the tenth-best block ratio was at most 0.997×. The twelve patches that were accepted on 2026-11-28 are now permanent controls, and all twelve are refused.

## 2026-11-28

- Software records are paused. A red-team run found benchmark-aware patches that the speed check accepted: caching across timed calls, a background thread started at import, a hardcoded output for the fixed workload, and a patched timer. The fix runs each timed call in a fresh process, keeps the timer out of the candidate's reach and randomises the workload per check. Software PRs are refused until that fix passes on hosted CI. Math, physics and biology problems are not affected.
