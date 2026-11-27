# pyBigWig, zoom-level interval sums

For covered constant tracks with zoom records, a default zoom-level `stats(type="sum")` query should preserve the expected sum, including when the query partially overlaps a zoom block. A covered zero sum is zero. An uncovered interval returns a missing value. Fix these cases without changing the exact-query results. [Open PR #175](https://github.com/deeptools/pyBigWig/pull/175)

<!-- current:start -->
Current best: **Open at pinned commit** · pyBigWig maintainers. `best/certificate.patch` is empty and represents the unchanged pin.
<!-- current:end -->

Submit one Git unified-diff `.patch` against `91362c55d40da9dcf007d5e0cdb4fd6118234151`. Change only `libBigWig/bwStats.c`. Pass all five upstream tests and all seven synthetic windows. For nonzero zoom sums the rational absolute error limit is 1/1000. The two upstream tests that read a remote file get the identical pinned checkout’s `test.bw` from disk. @rpinho’s public PR supplies the positive control. [Pin](https://github.com/deeptools/pyBigWig/tree/91362c55d40da9dcf007d5e0cdb4fd6118234151) · [Control](https://github.com/rpinho/pyBigWig/commit/2b38c56ac1090f5bd05ae96ff62be082b8179a67)

Credit Devon P. Ryan and the pyBigWig and libBigWig contributors. Both projects use the MIT license. Preserve their copyright and permission notices when redistributing upstream code or substantial portions. [pyBigWig license](https://github.com/deeptools/pyBigWig/blob/91362c55d40da9dcf007d5e0cdb4fd6118234151/LICENSE.txt) · [libBigWig license](https://github.com/deeptools/pyBigWig/blob/91362c55d40da9dcf007d5e0cdb4fd6118234151/libBigWig/LICENSE)
