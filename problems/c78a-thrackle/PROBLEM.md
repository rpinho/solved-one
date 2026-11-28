# Tao C78a, Conway’s thrackle constant

In a thrackle, each pair of edges meets precisely once, at a common endpoint or in a proper crossing. Improve the lower bound on the supremum of the edge-to-vertex ratio of thrackles.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/78a.md)

<!-- current:start -->
Current best: **C78a ≥ 1** · Classical odd-cycle construction. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt the five-cycle as a pentagram on rational points in strictly convex position. The pinned Fulek–Pach reference records the cycle lower bound and the table credits Lovász–Pach–Szegedy, Cairns–Nikolayevsky, Fulek–Pach, Goddyn–Xu, Xu, Scott, Simon and Tomar for upper bounds.

## Submission

Submit distinct rational planar `points` (up to 70) and `edges` (up to 100 triples of two zero-based vertex indices and a list of rational bends). Polygonal arcs give the drawing. Use up to 20 bends per edge and 350 segments in total. The checker verifies all edge pairs by exact orientation and compares the edge-to-vertex ratio.
