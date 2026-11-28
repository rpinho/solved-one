# Tao C27b, chromatic number of biplanar graphs

A biplanar graph is a simple graph whose edges can be covered by two planar layers. Improve the lower bound on the maximum chromatic number of such a graph.

[Tao table and full references](https://github.com/teorth/optimizationproblems/blob/83e93c372e2e4889b12e5ada3a7c3422521e7baf/constants/27b.md)

<!-- current:start -->
Current best: **C27b ≥ 9** · Sulanke. [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

I rebuilt a planar-layer decomposition of the join of a six-clique and a five-cycle, the graph credited to Sulanke in Gardner (1980). The table credits Ringel with the preceding lower bound of eight and the upper bound of twelve.

## Submission

Submit two `layers`, each an array of clockwise neighbor lists for the same 1 to 40 vertices. Reciprocal lists define a rotation system. The checker traverses the facial boundary walks and tests Euler characteristic two in each connected component. It computes the chromatic number of the union by exact search.
