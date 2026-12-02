# Suitability: GSE34788

Verdict: **partially_analyzable**; check: covariance, sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale expression (log2 normalised microarray); route: limma on log2(x+1); count models are not valid; values: normalized_likely |
| Grouping | pass | grp: 2 levels; time: 2 levels |
| Covariance | partial | required; subject: block (same subject sampled at several levels: repeated measures); characteristics_ch1.7.composite score: check (splits the samples exactly like a design factor: if it is that factor's own column, ignore it; if it is a batch, the comparison cannot be separated from it and the case stops); data_processing: omit (constant: carries no batch information); grp: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model) |
| Sample size | partial | 5/5 comparisons have >= 3 per group; planned names not found: grp_resp_vs_ctrl |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample FPKM/RPKM/TPM matrix; sample metadata table. fields: sample ID; group / condition; subject ID for repeated samples; sex |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_resp_vs_ctrl_time-post | simple | post/resp (16), post/ctrl (44) | yes |
| grp_resp_vs_ctrl_time-pre | simple | pre/resp (16), pre/ctrl (44) | yes |
| time_post_vs_pre_grp-ctrl | simple | ctrl/post (44), ctrl/pre (44) | yes |
| time_post_vs_pre_grp-resp | simple | resp/post (16), resp/pre (16) | yes |
| grp_time_resp_post_vs_ctrl_pre | interaction | resp/post (16), ctrl/post (44), resp/pre (16), ctrl/pre (44) | yes |
