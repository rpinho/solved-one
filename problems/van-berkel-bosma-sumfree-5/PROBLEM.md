# van Berkel–Bosma period formula

Start with integers 0 < f < g and repeatedly adjoin the least larger integer that is not a sum of two distinct earlier terms. Conjecture 5 predicts its minimal period length via L_f(d), where d=g−f. Find a smaller counterexample, ordered by f+g.

<!-- current:start -->
Current best: **(4,11), predicted 9, exact 10** · van Berkel and Bosma (tabulated value); Ricardo Pinho (refutation). [Certificate](best/certificate.json)
<!-- current:end -->

Van Berkel and Bosma introduced the conjectures and tabulated the true period at the first witness. TrureTuring gave the earlier Conjecture 9 counterexample with seeds (251,1005). Ricardo Pinho's packet found the smaller explicit preperiod witness and checked the Conjecture 5 discrepancy. [Earlier Conjecture 9 refutation](https://github.com/the-omega-institute/trureturing/issues/34312#issuecomment-7178554093)

Submit the two finite words for the head and the first repeating block with additive displacement m. Include the period, preperiod, seed and cutoff fields as in the baseline. The checker compares both the greedy prefix up to the five-block cutoff and the exact rational generating-function identity for the tail. It tests minimality and checks the printed formula at the same seeds.

[Paper v1, definitions 3 and 8](https://arxiv.org/abs/2609.18522v1) · [Exact packet](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/conjectures/2609-18522-conj5-9)
