# Suitability: GSE161750

Verdict: **partially_analyzable**; check: sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 SST-RMA gene-level microarray (log-scale); route: limma; values: normalized_likely |
| Grouping | pass | time: 2 levels; resp: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information); resp: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model) |
| Sample size | partial | 5/5 comparisons have >= 3 per group; planned names not found: time_w10_vs_w0 |
| Sex | pass | Sex inference completed on 36 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_w10_vs_w0_resp-LRE | simple | LRE/w10 (7), LRE/w0 (7) | yes |
| time_w10_vs_w0_resp-RES | simple | RES/w10 (11), RES/w0 (11) | yes |
| resp_RES_vs_LRE_time-w0 | simple | w0/RES (11), w0/LRE (7) | yes |
| resp_RES_vs_LRE_time-w10 | simple | w10/RES (11), w10/LRE (7) | yes |
| time_resp_w10_RES_vs_w0_LRE | interaction | w10/RES (11), w0/RES (11), w10/LRE (7), w0/LRE (7) | yes |
