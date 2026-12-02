# Suitability: GSE43471

Verdict: **partially_analyzable**; check: sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-scale microarray intensity; route: limma on log2 intensities; values: normalized_likely |
| Grouping | pass | grp: 4 levels; time: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information); grp: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model) |
| Sample size | partial | 19/19 comparisons have >= 3 per group; planned names not found: grp_ex_vs_ctrl, grp_diet_vs_ctrl, grp_dex_vs_ctrl |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: protein x sample intensity matrix (LFQ / TMT reporter); sample annotation. fields: sample ID; group / condition; TMT plex / batch; subject ID for repeated samples |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_dex_vs_ctrl_time-post | simple | post/dex (16), post/ctrl (8) | yes |
| grp_diet_vs_ctrl_time-post | simple | post/diet (9), post/ctrl (8) | yes |
| grp_ex_vs_ctrl_time-post | simple | post/ex (14), post/ctrl (8) | yes |
| grp_diet_vs_dex_time-post | simple | post/diet (9), post/dex (16) | yes |
| grp_ex_vs_dex_time-post | simple | post/ex (14), post/dex (16) | yes |
| grp_ex_vs_diet_time-post | simple | post/ex (14), post/diet (9) | yes |
| grp_dex_vs_ctrl_time-pre | simple | pre/dex (16), pre/ctrl (8) | yes |
| grp_diet_vs_ctrl_time-pre | simple | pre/diet (9), pre/ctrl (8) | yes |
| grp_ex_vs_ctrl_time-pre | simple | pre/ex (14), pre/ctrl (8) | yes |
| grp_diet_vs_dex_time-pre | simple | pre/diet (9), pre/dex (16) | yes |
| grp_ex_vs_dex_time-pre | simple | pre/ex (14), pre/dex (16) | yes |
| grp_ex_vs_diet_time-pre | simple | pre/ex (14), pre/diet (9) | yes |
| time_post_vs_pre_grp-ctrl | simple | ctrl/post (8), ctrl/pre (8) | yes |
| time_post_vs_pre_grp-dex | simple | dex/post (16), dex/pre (16) | yes |
| time_post_vs_pre_grp-diet | simple | diet/post (9), diet/pre (9) | yes |
| time_post_vs_pre_grp-ex | simple | ex/post (14), ex/pre (14) | yes |
| grp_time_dex_post_vs_ctrl_pre | interaction | dex/post (16), ctrl/post (8), dex/pre (16), ctrl/pre (8) | yes |
| grp_time_diet_post_vs_ctrl_pre | interaction | diet/post (9), ctrl/post (8), diet/pre (9), ctrl/pre (8) | yes |
| grp_time_ex_post_vs_ctrl_pre | interaction | ex/post (14), ctrl/post (8), ex/pre (14), ctrl/pre (8) | yes |
