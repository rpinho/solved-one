# Quartic and triangular number with a pentagonal remainder

Every positive integer is $x^4+y(y+1)/2+r$ with integers $x\ge0$, $y>0$, and $r$ an ordinary pentagonal number $z(3z-1)/2$ or twice one, with $z\ge0$. [OEIS A262955, revision #10 Jul 21 2023 04:28:16 UTC](https://oeis.org/history?seq=A262955) · [b-file dated 08 Feb 2018](https://oeis.org/A262955/b262955.txt)

<!-- current:start -->
Current best: **No counterexample below 100,000,001** · Ricardo Pinho (Sun sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Zhi-Wei Sun stated the conjecture and supplied the original sequence data. The prior exact Sun sweep covered the integers from 1 through 100,000,000 using shifted bitsets. I replay the representation at the current endpoint as a fixture. The separate singleton claim has a published table entry of 1 at 4000. [OEIS b-file](https://oeis.org/A262955/b262955.txt)

Submit one UTF-8 JSON file. Use one integer key `n` between 1 and 200,000,000. The checker clears denominators, enumerates every possible value of the bounded summands and tests the residual quadratic with its exact integer discriminant and root conditions. The checker accepts only if the search is exhaustive and no representation exists. The upper input limit bounds the verification work.
