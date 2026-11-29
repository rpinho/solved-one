# Monomial inflation · first zero of deceleration at n=20

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/physics-monomial-inflation-endpoint-n20/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate physics-monomial-inflation-endpoint-n20 path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

Tighten the interval around the first zero-deceleration endpoint on the pure-scalar attractor for a potential proportional to φ^40. Use the variable f of the certificate. If z=r² and v=r f(z), then the endpoint is z=1/2, with H/c^20 = 20^20/(sqrt(2·3^19)·f(1/2)^20) in the source normalization.

<!-- current:start -->
Current best: **endpoint interval width ≤ 0.0000000000000001704439212915110604506984** · @rpinho (AI-assisted). [Certificate](best/certificate.json)
<!-- current:end -->

## Sources and credit

Alho, Hell and Uggla define the attractor and the endpoint in the pure-scalar model. The starting interval comes from my archived O010 rational barriers. The source paper's approximation errors and the referee's further equation-(81) approximation comparisons are separate from the certified interval width for the true endpoint. [Paper v2](https://arxiv.org/abs/1503.06994v2) · [O010 certificate](https://github.com/rpinho/ai-physics/blob/2dba7cf9dc721db61446fcb13fe13833b13fe5db/friends/alho-signorini-and-pade/o010-inflation-pade/certificate_n20.json) · [Independent source audit](https://github.com/rpinho/ai-physics/blob/2dba7cf9dc721db61446fcb13fe13833b13fe5db/friends/alho-signorini-and-pade/o010-inflation-pade/VERDICT.md)

## Submission

Submit a JSON object with `lower` and `upper`, each of the form `{"P": [...], "Q": [...]}`. List the coefficients of the polynomials in ascending order as rational strings, with 2 to 15 coefficients per list and up to 320 decimal digits per numerator or denominator. Both rational functions must start at 1 with coefficient 1/20 for z. The checker certifies Q>0, (P−Q)/z>0 and the appropriate strict sign of the cleared differential residual on 0<z≤1/2 using exact Bernstein coefficients. Its sufficient sign test may reject other valid barriers. The score is the exact width between the two evaluations at z=1/2.

The reduced differential equation has residual (1+z)(f−1)(f+2zf′)−zf((21/20)f−1). This formula follows by setting r=−Σ/sqrt(1−Σ²) and v=(20/3)T̃(1+r²)^(21/40) in the source's pure-scalar equations. For r>0 the equation for v(r) has right-hand side G=r v((21/20)v−r)/((1+r²)(v−r)). The true solution and a valid barrier both have v=r+r³/20+O(r⁵). Near zero, ∂G/∂v=r[(21/20)−r²/(20(v−r)²)]/(1+r²) is negative between them. A wrong-order component near zero would therefore have decreasing positive difference even though its initial difference is zero. At r>0 the usual first-crossing comparison preserves the signs and the barriers keep the solution in the regular v>r region.

## What CI checks

CI verifies the rational barrier inequalities for the reduced equation on [0, 1/2] and compares the resulting intervals for f(1/2). The identification with the first zero-deceleration point and the conversion to H/c²⁰ use the pure-scalar equations and the comparison argument above.
