# Independent transversals at twice maximum degree

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/buys-kang-ozeki-independent-transversals/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate buys-kang-ozeki-independent-transversals path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Partition the vertices of a finite simple graph of maximum degree Delta into n parts of size 2 Delta. Conjecture 4 says there are at least 2 times Delta to the power n independent transversals. Each such transversal chooses one vertex per part and spans no edges. [arXiv:2611.21966v1](https://arxiv.org/abs/2611.21966v1)

<!-- current:start -->
Current best: **Sharp cyclic construction and no deficit in 1,200 degree-two samples** · Buys, Kang and Ozeki (conjecture), Cames van Batenburg et al. (proof for at most three parts). [Checked fixture](best/certificate.json)
<!-- current:end -->

Buys, Kang and Ozeki posed the conjecture. Cames van Batenburg, Haxell, Kang and Wdowinski prove it for up to three parts, credit Haxell for the existence threshold and give the tight cyclic construction. The earlier @rpinho probe checked all degree-one perfect matchings through six two-element parts and 1,200 degree-two samples. The fixture is their cyclic construction with four parts and degree two.

Submit one UTF-8 JSON file. Give `blocks` partitioning up to 192 vertices, numbered from zero, into at most 24 nonempty parts. Give simple `edges` as vertex pairs. The checker computes the maximum degree, checks the required part sizes, and branches over the independent choices. It accepts only if the exact total is below the bound. A finite work cap applies.
