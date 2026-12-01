# Suitability: GSE220181_AEX_WT

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | time: 4 levels |
| Covariance | pass | not_required; subject: omit (one sample per subject per factor level set: an identifier, not a block); data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information) |
| Sample size | pass | 12/12 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 24 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| time_d1_vs_d0_muscle-Qd | simple | Qd/d1 (3), Qd/d0 (3) | yes |
| time_d2_vs_d0_muscle-Qd | simple | Qd/d2 (3), Qd/d0 (3) | yes |
| time_d7_vs_d0_muscle-Qd | simple | Qd/d7 (3), Qd/d0 (3) | yes |
| time_d2_vs_d1_muscle-Qd | simple | Qd/d2 (3), Qd/d1 (3) | yes |
| time_d7_vs_d1_muscle-Qd | simple | Qd/d7 (3), Qd/d1 (3) | yes |
| time_d7_vs_d2_muscle-Qd | simple | Qd/d7 (3), Qd/d2 (3) | yes |
| time_d1_vs_d0_muscle-TA | simple | TA/d1 (3), TA/d0 (3) | yes |
| time_d2_vs_d0_muscle-TA | simple | TA/d2 (3), TA/d0 (3) | yes |
| time_d7_vs_d0_muscle-TA | simple | TA/d7 (3), TA/d0 (3) | yes |
| time_d2_vs_d1_muscle-TA | simple | TA/d2 (3), TA/d1 (3) | yes |
| time_d7_vs_d1_muscle-TA | simple | TA/d7 (3), TA/d1 (3) | yes |
| time_d7_vs_d2_muscle-TA | simple | TA/d7 (3), TA/d2 (3) | yes |
