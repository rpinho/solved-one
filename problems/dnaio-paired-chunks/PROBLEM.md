# dNAIO, paired-read chunk boundaries

Make `read_paired_chunks` handle exact-fit FASTA, short reads and valid final FASTQ records without a newline. Reject mismatched formats, a mate that exceeds the available buffer, and a truncated final mate. Preserve the initial empty chunk pair for nonempty FASTA. The pinned test data are public upstream fixtures and synthetic paired reads. [Upstream issue #159](https://github.com/marcelm/dnaio/issues/159)

<!-- current:start -->
Current best: **Open at pinned commit** · dNAIO maintainers. `best/certificate.patch` is empty and represents the unchanged pin.
<!-- current:end -->

Submit one Git unified-diff `.patch` against `d23e5669f453be169f6a090dd5b4ddc9c5757e39`. Change only `src/dnaio/chunks.py`. Pass the pinned upstream test suite and the seven byte-level regressions. The public branch fix by @rpinho is a positive control. [Pin](https://github.com/marcelm/dnaio/tree/d23e5669f453be169f6a090dd5b4ddc9c5757e39) · [Control](https://github.com/rpinho/dnaio/commit/b7b5c724bcde90706d2799b21b6566ec20124bd5)

Credit Marcel Martin, Ruben Vorderman and the dNAIO contributors. dNAIO is MIT licensed. Keep its copyright and permission notice when redistributing upstream code or substantial portions. [License](https://github.com/marcelm/dnaio/blob/d23e5669f453be169f6a090dd5b4ddc9c5757e39/LICENSE)
