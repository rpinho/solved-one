# Erdős #1182, eventual Ramsey-size threshold

Let F(n) be the largest edge count m for which every connected n-vertex graph with at most m edges has R(K3,G)=2n−1. Improve the slope in the upper bound F(n) ≤ floor(c·n)−1 for every integer n ≥ 450,000.

<!-- current:start -->
Current best: **F(n) ≤ floor(4.95n)−1 for n ≥ 450,000** · Ricardo Pinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Burr, Erdős, Faudree, Rousseau and Schelp posed the question. Brandt's 84n and Nikiforov–Rousseau's 50n were followed by Kataria's 5.025n candidate. Pinho's earlier 5n candidate used potential-minimal recolourings. The bidegree configuration proof improves that slope to 4.95.

Submit the rational `degree9_fraction` and three base64/gzip integer proof trees as in the baseline. In the bidegree-9/10 configuration model the number of degree-nine vertices is twice the ceiling of half the specified fraction times n. The checker validates all feasible leaves of the three profile covers against the finite configuration-model inequalities using rational interval endpoints.

[Official statement](https://www.erdosproblems.com/1182) · [Pinned proof and referee checker](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/erdos/1182-495)
