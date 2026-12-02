# Suitability: GSE121972

Verdict: **partially_analyzable**; check: sample_size

| Check | Status | Detail |
|---|---|---|
| Data type | pass | log-transformed expression; route: limma; values: normalized_likely |
| Grouping | pass | grp: 4 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information) |
| Sample size | partial | 18/18 comparisons have >= 3 per group; planned names not found: grp_T_vs_C_tissue-EDL, grp_TW_vs_C_tissue-EDL, grp_TW_vs_T_tissue-EDL, grp_CW_vs_C_tissue-EDL, grp_T_vs_C_tissue-SOL, grp_TW_vs_C_tissue-SOL, grp_TW_vs_T_tissue-SOL, grp_CW_vs_C_tissue-SOL, grp_T_vs_C_tissue-HRT, grp_TW_vs_C_tissue-HRT, grp_TW_vs_T_tissue-HRT, grp_CW_vs_C_tissue-HRT |
| Sex | pass | Sex inference completed on 58 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: normalized log-scale intensity matrix (series matrix); platform annotation (probe -> gene). fields: sample ID; group / condition; subject ID for repeated samples; sex; batch |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_CW_vs_C_tis-EDL | simple | EDL/CW (6), EDL/C (6) | yes |
| grp_T_vs_C_tis-EDL | simple | EDL/T (6), EDL/C (6) | yes |
| grp_TW_vs_C_tis-EDL | simple | EDL/TW (5), EDL/C (6) | yes |
| grp_T_vs_CW_tis-EDL | simple | EDL/T (6), EDL/CW (6) | yes |
| grp_TW_vs_CW_tis-EDL | simple | EDL/TW (5), EDL/CW (6) | yes |
| grp_TW_vs_T_tis-EDL | simple | EDL/TW (5), EDL/T (6) | yes |
| grp_CW_vs_C_tis-HRT | simple | HRT/CW (3), HRT/C (3) | yes |
| grp_T_vs_C_tis-HRT | simple | HRT/T (3), HRT/C (3) | yes |
| grp_TW_vs_C_tis-HRT | simple | HRT/TW (3), HRT/C (3) | yes |
| grp_T_vs_CW_tis-HRT | simple | HRT/T (3), HRT/CW (3) | yes |
| grp_TW_vs_CW_tis-HRT | simple | HRT/TW (3), HRT/CW (3) | yes |
| grp_TW_vs_T_tis-HRT | simple | HRT/TW (3), HRT/T (3) | yes |
| grp_CW_vs_C_tis-SOL | simple | SOL/CW (6), SOL/C (6) | yes |
| grp_T_vs_C_tis-SOL | simple | SOL/T (6), SOL/C (6) | yes |
| grp_TW_vs_C_tis-SOL | simple | SOL/TW (5), SOL/C (6) | yes |
| grp_T_vs_CW_tis-SOL | simple | SOL/T (6), SOL/CW (6) | yes |
| grp_TW_vs_CW_tis-SOL | simple | SOL/TW (5), SOL/CW (6) | yes |
| grp_TW_vs_T_tis-SOL | simple | SOL/TW (5), SOL/T (6) | yes |
