# Suitability: GSE244359

Verdict: **partially_analyzable**; check: sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | methylation beta values (EPIC); route: limma on M-values; values: normalized_likely |
| Grouping | pass | time: 2 levels; resp: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information); resp: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model) |
| Sample size | partial | 5/5 comparisons have >= 3 per group; planned names not found: time_w10_vs_w0 |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: yes |
| Required data | - | files: CpG x sample beta (or M-value) matrix; sample annotation. fields: sample ID; group / condition; array batch / slide; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_w10_vs_w0_resp-LRE | simple | LRE/w10 (7), LRE/w0 (7) | yes |
| time_w10_vs_w0_resp-RES | simple | RES/w10 (11), RES/w0 (11) | yes |
| resp_RES_vs_LRE_time-w0 | simple | w0/RES (11), w0/LRE (7) | yes |
| resp_RES_vs_LRE_time-w10 | simple | w10/RES (11), w10/LRE (7) | yes |
| time_resp_w10_RES_vs_w0_LRE | interaction | w10/RES (11), w0/RES (11), w10/LRE (7), w0/LRE (7) | yes |
