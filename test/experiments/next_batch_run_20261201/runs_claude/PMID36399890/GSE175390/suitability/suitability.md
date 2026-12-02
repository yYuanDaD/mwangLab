# Suitability: GSE175390

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log2 microarray signal (RMA-DABG, TAC 4.0); route: limma; values: normalized_likely |
| Grouping | pass | grp: 2 levels; age: 4 levels |
| Covariance | pass | not_required; no candidates |
| Sample size | pass | 19/19 comparisons have >= 3 per group |
| Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Rat') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_EX_vs_SED_age-m12 | simple | m12/EX (3), m12/SED (3) | yes |
| grp_EX_vs_SED_age-m18 | simple | m18/EX (3), m18/SED (3) | yes |
| grp_EX_vs_SED_age-m24 | simple | m24/EX (3), m24/SED (3) | yes |
| grp_EX_vs_SED_age-m8 | simple | m8/EX (3), m8/SED (3) | yes |
| age_m12_vs_m8_grp-EX | simple | EX/m12 (3), EX/m8 (3) | yes |
| age_m18_vs_m8_grp-EX | simple | EX/m18 (3), EX/m8 (3) | yes |
| age_m24_vs_m8_grp-EX | simple | EX/m24 (3), EX/m8 (3) | yes |
| age_m18_vs_m12_grp-EX | simple | EX/m18 (3), EX/m12 (3) | yes |
| age_m24_vs_m12_grp-EX | simple | EX/m24 (3), EX/m12 (3) | yes |
| age_m24_vs_m18_grp-EX | simple | EX/m24 (3), EX/m18 (3) | yes |
| age_m12_vs_m8_grp-SED | simple | SED/m12 (3), SED/m8 (3) | yes |
| age_m18_vs_m8_grp-SED | simple | SED/m18 (3), SED/m8 (3) | yes |
| age_m24_vs_m8_grp-SED | simple | SED/m24 (3), SED/m8 (3) | yes |
| age_m18_vs_m12_grp-SED | simple | SED/m18 (3), SED/m12 (3) | yes |
| age_m24_vs_m12_grp-SED | simple | SED/m24 (3), SED/m12 (3) | yes |
| age_m24_vs_m18_grp-SED | simple | SED/m24 (3), SED/m18 (3) | yes |
| grp_age_EX_m12_vs_SED_m8 | interaction | EX/m12 (3), SED/m12 (3), EX/m8 (3), SED/m8 (3) | yes |
| grp_age_EX_m18_vs_SED_m8 | interaction | EX/m18 (3), SED/m18 (3), EX/m8 (3), SED/m8 (3) | yes |
| grp_age_EX_m24_vs_SED_m8 | interaction | EX/m24 (3), SED/m24 (3), EX/m8 (3), SED/m8 (3) | yes |
