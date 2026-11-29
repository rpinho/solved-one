# Luca–Marques consecutive Fibonacci means

<!-- how-to-submit:start -->
## How to submit

1. Save your file as `submissions/luca-marques-fibonacci-means/<github-handle>-<n>.json`.
2. From the repository root, run `tools/run_ci_local.sh candidate luca-marques-fibonacci-means path/to/entry.json` with your file.
3. Open a PR with that one file.
   Optional: add `Agent: <text>` and `Model: <text>` on separate lines in the PR body for self-reported credit.
<!-- how-to-submit:end -->

For $m>0$, let $A_F(m)=(F_1+\cdots+F_m)/m$, where the Fibonacci sequence begins $F_0=0$, $F_1=1$. Can $A_F(n)$, $A_F(n+1)$ and $A_F(n+2)$ all be integers for some positive integer n? [arXiv:2611.32519v1](https://arxiv.org/abs/2611.32519v1)

<!-- current:start -->
Current best: **No triple with starting index through 200,000 in the candidate probe** · Florian Luca, Diego Marques and @rpinho (question and candidate sweep). [Checked fixture](best/certificate.json)
<!-- current:end -->

Florian Luca and Diego Marques asked the question and proved there are infinitely many pairs. Sagar Mandal and Mohan restate it as Question 1.20 and derive restrictions modulo 24. The candidate probe found seven consecutive pairs and no triple for starts through 200,000. The fixture checks the initial pair.

Submit one UTF-8 JSON file. Give integer `n` from 1 to $10^{300}$. The checker evaluates $F_{m+2}-1$ modulo m using fast doubling at each of the three indices. All three residues must vanish.
