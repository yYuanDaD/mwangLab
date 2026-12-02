# Suitability: GSE28498

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | linear normalized expression (RMA-processed array intensities on linear scale, not log); route: limma on log2(x+1); count models are not valid; values: normalized_likely |
| Grouping | pass | tcode: 4 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 7/7 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 52 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| tcode_MT_pre_vs_MT_post | simple | MT_pre (7), MT_post (7) | yes |
| tcode_RTE_post_vs_MT_post | simple | RTE_post (19), MT_post (7) | yes |
| tcode_MT_post_vs_RTE_pre | simple | MT_post (7), RTE_pre (19) | yes |
| tcode_RTE_post_vs_MT_pre | simple | RTE_post (19), MT_pre (7) | yes |
| tcode_MT_pre_vs_RTE_pre | simple | MT_pre (7), RTE_pre (19) | yes |
| tcode_RTE_post_vs_RTE_pre | simple | RTE_post (19), RTE_pre (19) | yes |
| tcode_MT_post_vs_MT_pre | simple | MT_post (7), MT_pre (7) | yes |
