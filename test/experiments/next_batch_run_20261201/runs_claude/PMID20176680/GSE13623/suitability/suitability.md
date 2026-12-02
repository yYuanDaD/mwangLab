# Suitability: GSE13623

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 intensities (array); route: limma; values: normalized_likely |
| Grouping | pass | time: 4 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information) |
| Sample size | pass | 12/12 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (sex unknown for every sample) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_24h_vs_1h_state-trained | simple | trained/24h (5), trained/1h (5) | yes |
| time_8h_vs_1h_state-trained | simple | trained/8h (5), trained/1h (5) | yes |
| time_1h_vs_pre_state-trained | simple | trained/1h (5), trained/pre (5) | yes |
| time_8h_vs_24h_state-trained | simple | trained/8h (5), trained/24h (5) | yes |
| time_24h_vs_pre_state-trained | simple | trained/24h (5), trained/pre (5) | yes |
| time_8h_vs_pre_state-trained | simple | trained/8h (5), trained/pre (5) | yes |
| time_24h_vs_1h_state-untrained | simple | untrained/24h (6), untrained/1h (6) | yes |
| time_8h_vs_1h_state-untrained | simple | untrained/8h (6), untrained/1h (6) | yes |
| time_1h_vs_pre_state-untrained | simple | untrained/1h (6), untrained/pre (6) | yes |
| time_8h_vs_24h_state-untrained | simple | untrained/8h (6), untrained/24h (6) | yes |
| time_24h_vs_pre_state-untrained | simple | untrained/24h (6), untrained/pre (6) | yes |
| time_8h_vs_pre_state-untrained | simple | untrained/8h (6), untrained/pre (6) | yes |
