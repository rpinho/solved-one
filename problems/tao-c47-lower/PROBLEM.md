# Tao C47, centred square maximal function

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/tao-c47-lower/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate tao-c47-lower path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Improve the lower bound on the optimal weak (1,1) constant of the centred Hardy–Littlewood maximal function over axis-parallel squares in the plane.

<!-- current:start -->
Current best: **C47 ≥ 1.70673079830003748825 (rounded down)** · Charles Weill (candidate). [Source](https://github.com/cweill/c47-lower-bound/tree/0c1d3482cce7e397c0fb98ff74a14f7526c6f986). The incumbent certificate is withheld.
<!-- current:end -->

Weill's candidate improves André Röhrig, @rpinho, Doldrums/SCiEL, Tejasvi Singh Tomar and Yongxi Lin. The table credits Aldaz's dimensional lower bound and Melas's one-dimensional result. The witness construction continues Lin's periodic measures, Tomar's truncation and smoothing, and the atom moves used in the preceding candidates. [Open comparison](https://github.com/teorth/optimizationproblems/pull/405)

Submit one JSON file with a rational `claim`, positive `tiles` and `geometry` containing base64/zlib JSON. The geometry gives integer scales `[period_x, period_y, coordinate_denominator, mass_denominator]`, a rational `level`, atoms `[x,y,mass]` and witnesses `[a,b,c,d,r,x0,x1,y0,y1]`. The checker measures the exact union of centre rectangles. Each witness square of radius r contains the indicated box and has strict mass slack throughout its rectangle. The finite tiling and smearing argument of the packet then certifies the lower bound. The score is the exact periodic ratio, obtained as the limit of the finite bounds.

[Definition](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/47a.md) · [Weill certificate](https://github.com/cweill/c47-lower-bound/tree/0c1d3482cce7e397c0fb98ff74a14f7526c6f986) · [@rpinho round 9 proof and checker](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/c47/round9)

## What CI checks

CI verifies the mass witnesses, rectangle union and finite tiling margin for the periodic atomic measure. The implication for the weak (1,1) constant uses the finite tiling, smearing and limiting argument in the linked packet.
