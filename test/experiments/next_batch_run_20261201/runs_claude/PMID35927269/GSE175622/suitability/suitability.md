# Suitability: GSE175622

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 intensity (Agilent gProcessedSignal, detected-probe filtered, quantile-normalized, gene-level); route: limma on log2(x+1); count models are not valid; values: normalized_likely |
| Grouping | pass | grp: 6 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 3/3 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 23 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_YHIIT_vs_YCON_slide-S46 | simple | S46/YHIIT (4), S46/YCON (4) | yes |
| grp_YMICT_vs_OCON_slide-S47 | simple | S47/YMICT (3), S47/OCON (4) | yes |
| grp_OMICT_vs_OHIIT_slide-S48 | simple | S48/OMICT (4), S48/OHIIT (4) | yes |
