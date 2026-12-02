# Suitability: GSE220928

Verdict: **partially_analyzable**; check: sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | beta; route: limma on M-values; values: normalized_likely |
| Grouping | pass | time: 3 levels; bout: 2 levels |
| Covariance | pass | not_required; subject: omit (one sample per subject per factor level set: an identifier, not a block); data_processing: omit (constant: carries no batch information) |
| Sample size | partial | 11/11 comparisons have >= 3 per group; planned names not found: time_h3_vs_PRE, time_h6_vs_PRE |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: CpG x sample beta (or M-value) matrix; sample annotation. fields: sample ID; group / condition; array batch / slide; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_h3_vs_PRE_bout-f30 | simple | f30/h3 (11), f30/PRE (11) | yes |
| time_h6_vs_PRE_bout-f30 | simple | f30/h6 (10), f30/PRE (11) | yes |
| time_h6_vs_h3_bout-f30 | simple | f30/h6 (10), f30/h3 (11) | yes |
| time_h3_vs_PRE_bout-f80 | simple | f80/h3 (11), f80/PRE (11) | yes |
| time_h6_vs_PRE_bout-f80 | simple | f80/h6 (10), f80/PRE (11) | yes |
| time_h6_vs_h3_bout-f80 | simple | f80/h6 (10), f80/h3 (11) | yes |
| bout_f80_vs_f30_time-PRE | simple | PRE/f80 (11), PRE/f30 (11) | yes |
| bout_f80_vs_f30_time-h3 | simple | h3/f80 (11), h3/f30 (11) | yes |
| bout_f80_vs_f30_time-h6 | simple | h6/f80 (10), h6/f30 (10) | yes |
| time_bout_h3_f80_vs_PRE_f30 | interaction | h3/f80 (11), PRE/f80 (11), h3/f30 (11), PRE/f30 (11) | yes |
| time_bout_h6_f80_vs_PRE_f30 | interaction | h6/f80 (10), PRE/f80 (11), h6/f30 (10), PRE/f30 (11) | yes |
