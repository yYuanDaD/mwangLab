# Suitability: GSE17620

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 MAS5 (AGCC global-scaled) signal; route: limma; values: normalized_likely |
| Grouping | pass | stim: 2 levels; geno: 2 levels |
| Covariance | pass | required; subject: block (same subject sampled at several levels: repeated measures); data_processing: omit (constant: carries no batch information); geno: between_subjects (constant within each subject: fit within-subject differences (paired_change) or a mixed model; not subject + factor in one fixed model) |
| Sample size | pass | 5/5 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Mouse') or lack sex chromosomes.; per-sex analysis: no (sex unknown for every sample) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| stim_stim_vs_ctrl_geno-KO | simple | KO/stim (4), KO/ctrl (4) | yes |
| stim_stim_vs_ctrl_geno-WT | simple | WT/stim (3), WT/ctrl (3) | yes |
| geno_KO_vs_WT_stim-ctrl | simple | ctrl/KO (4), ctrl/WT (3) | yes |
| geno_KO_vs_WT_stim-stim | simple | stim/KO (4), stim/WT (3) | yes |
| stim_geno_stim_KO_vs_ctrl_WT | interaction | stim/KO (4), ctrl/KO (4), stim/WT (3), ctrl/WT (3) | yes |
