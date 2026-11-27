# healpy, downgrade masked sky maps

When `ud_grade` lowers a HEALPix map from NSIDE 2 to NSIDE 1, exclude non-finite or UNSEEN children from the parent average in optimistic mode. Mark the parent UNSEEN when every child is invalid. In pessimistic mode, mark it UNSEEN if any child is invalid. Preserve RING and NESTED ordering and the documented power scaling. [Open PR #1154](https://github.com/healpy/healpy/pull/1154)

<!-- current:start -->
Current best: **Open at pinned commit** · healpy maintainers. `best/certificate.patch` is empty and represents the unchanged pin.
<!-- current:end -->

Submit one Git unified-diff `.patch` against `aad0318075c9e7c8016f9b38ea1cce29d8652158`. Change only `lib/healpy/pixelfunc.py`. Pass the 395 pinned upstream tests, 47 doctests and all 24 focused synthetic-map cases. The runner stages 15 public healpy-data FITS fixtures by commit and SHA-256. @rpinho’s public PR supplies the positive control. [Pin](https://github.com/healpy/healpy/tree/aad0318075c9e7c8016f9b38ea1cce29d8652158) · [Public FITS fixture source](https://github.com/healpy/healpy-data/tree/9ae7af095679c424dc0b085ccd0620c53f0f2928) · [Control](https://github.com/rpinho/healpy/commit/281329d19ea7512ca28080a76d8d51dacd8311e5)

Credit C. Rosset, A. Zonca, the healpy contributors and the HEALPix project. The pinned project declares GPL-2.0-only. Keep its copyright notices and use compatible terms for derivative code that you distribute. [License](https://github.com/healpy/healpy/blob/aad0318075c9e7c8016f9b38ea1cce29d8652158/COPYING)
