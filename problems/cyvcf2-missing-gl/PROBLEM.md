# cyvcf2, missing genotype likelihoods

For VCF records with GL and no PL, the three `gt_phred_ll_*` accessors should match a corresponding PL-only record. A missing or padded likelihood has the 32-bit signed sentinel `2147483647`. Preserve the values and integer types for present likelihoods. [Open PR #342](https://github.com/brentp/cyvcf2/pull/342)

<!-- current:start -->
Current best: **Open at pinned commit** · cyvcf2 maintainers. `best/certificate.patch` is empty and represents the unchanged pin.
<!-- current:end -->

Submit one Git unified-diff `.patch` against `65a193c3611b9f5c87f1c28c79ff9787f6f6deab`. Change only `cyvcf2/cyvcf2.pyx`. Pass the pinned upstream suite and three focused integer checks on a synthetic VCF. The offline build uses pinned htslib and htscodecs and disables optional curl and libdeflate features. @rpinho’s public PR supplies the positive control. [Pin](https://github.com/brentp/cyvcf2/tree/65a193c3611b9f5c87f1c28c79ff9787f6f6deab) · [Control](https://github.com/rpinho/cyvcf2/commit/5d153486df4103fab94f5e8bd3dba6df938b4e40)

Credit Brent Pedersen and the cyvcf2 and HTSlib contributors. cyvcf2 uses MIT, as does its pinned HTSlib. Preserve applicable notices when redistributing upstream code or substantial portions. [cyvcf2 license](https://github.com/brentp/cyvcf2/blob/65a193c3611b9f5c87f1c28c79ff9787f6f6deab/LICENSE) · [HTSlib license](https://github.com/samtools/htslib/blob/8f7231035d0409d525767c66d9f49f1f967ee1df/LICENSE)
