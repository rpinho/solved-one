# Linear code over GF(5), length 74 and dimension 12

Find a linear code over GF(5) with length 74 and dimension 12 that has a larger minimum Hamming distance. The minimum distance of a linear code is the minimum weight of its nonzero codewords.

<!-- current:start -->
Current best: **[74,12,43] candidate** · Ricardo Pinho (candidate). [Certificate](best/certificate.json)
<!-- current:end -->

Grassl's 6 November 2026 snapshot gave the interval 42–50. Ricardo Pinho's construction combines two subcodes of a cyclic code with two tails by Alltop's Construction XX. The snapshot and candidate are dated. The job's permitted sources excluded a new fetch from the Grassl host.

Submit a 12-by-74 integer `generator` matrix, an integer `distance` and one nonzero `minimum_message` that attains it. Entries use residues from zero to four. The checker computes rank by GF(5) elimination, then encodes every projective message in integer bit planes and checks the maximum number of zero coordinates. First nonzero coefficient one gives exactly one representative for each nonzero scalar orbit.

[Pinned construction, comparison date and source checker](https://github.com/rpinho/math-certificates/tree/3539b91d83113480f49a4c4705ae0ce43395677d/codetables/q5_n74_k12_d43) · [Grassl table](https://www.codetables.de/BKLC/BKLC.php?q=5&n=74&k=12)
