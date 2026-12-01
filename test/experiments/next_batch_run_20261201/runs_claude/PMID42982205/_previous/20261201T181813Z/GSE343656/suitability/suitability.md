# Suitability: GSE343656

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom; values: raw_counts_likely |
| Grouping | pass | grp: 6 levels |
| Covariance | pass | not_required; data_processing: omit (constant: carries no batch information); library_selection: omit (constant: carries no batch information); library_source: omit (constant: carries no batch information); library_strategy: omit (constant: carries no batch information) |
| Sample size | pass | 45/45 comparisons have >= 3 per group |
| Sex | pass | Sex inference completed on 54 samples.; per-sex analysis: no (one sex only) |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| grp_HA_vs_C_region-cebe | simple | cebe/HA (3), cebe/C (3) | yes |
| grp_HR_vs_C_region-cebe | simple | cebe/HR (3), cebe/C (3) | yes |
| grp_LA_vs_C_region-cebe | simple | cebe/LA (3), cebe/C (3) | yes |
| grp_LR_vs_C_region-cebe | simple | cebe/LR (3), cebe/C (3) | yes |
| grp_C_vs_M_region-cebe | simple | cebe/C (3), cebe/M (3) | yes |
| grp_HR_vs_HA_region-cebe | simple | cebe/HR (3), cebe/HA (3) | yes |
| grp_LA_vs_HA_region-cebe | simple | cebe/LA (3), cebe/HA (3) | yes |
| grp_LR_vs_HA_region-cebe | simple | cebe/LR (3), cebe/HA (3) | yes |
| grp_HA_vs_M_region-cebe | simple | cebe/HA (3), cebe/M (3) | yes |
| grp_LA_vs_HR_region-cebe | simple | cebe/LA (3), cebe/HR (3) | yes |
| grp_LR_vs_HR_region-cebe | simple | cebe/LR (3), cebe/HR (3) | yes |
| grp_HR_vs_M_region-cebe | simple | cebe/HR (3), cebe/M (3) | yes |
| grp_LR_vs_LA_region-cebe | simple | cebe/LR (3), cebe/LA (3) | yes |
| grp_LA_vs_M_region-cebe | simple | cebe/LA (3), cebe/M (3) | yes |
| grp_LR_vs_M_region-cebe | simple | cebe/LR (3), cebe/M (3) | yes |
| grp_HA_vs_C_region-cebr | simple | cebr/HA (3), cebr/C (3) | yes |
| grp_HR_vs_C_region-cebr | simple | cebr/HR (3), cebr/C (3) | yes |
| grp_LA_vs_C_region-cebr | simple | cebr/LA (3), cebr/C (3) | yes |
| grp_LR_vs_C_region-cebr | simple | cebr/LR (3), cebr/C (3) | yes |
| grp_C_vs_M_region-cebr | simple | cebr/C (3), cebr/M (3) | yes |
| grp_HR_vs_HA_region-cebr | simple | cebr/HR (3), cebr/HA (3) | yes |
| grp_LA_vs_HA_region-cebr | simple | cebr/LA (3), cebr/HA (3) | yes |
| grp_LR_vs_HA_region-cebr | simple | cebr/LR (3), cebr/HA (3) | yes |
| grp_HA_vs_M_region-cebr | simple | cebr/HA (3), cebr/M (3) | yes |
| grp_LA_vs_HR_region-cebr | simple | cebr/LA (3), cebr/HR (3) | yes |
| grp_LR_vs_HR_region-cebr | simple | cebr/LR (3), cebr/HR (3) | yes |
| grp_HR_vs_M_region-cebr | simple | cebr/HR (3), cebr/M (3) | yes |
| grp_LR_vs_LA_region-cebr | simple | cebr/LR (3), cebr/LA (3) | yes |
| grp_LA_vs_M_region-cebr | simple | cebr/LA (3), cebr/M (3) | yes |
| grp_LR_vs_M_region-cebr | simple | cebr/LR (3), cebr/M (3) | yes |
| grp_HA_vs_C_region-hipp | simple | hipp/HA (3), hipp/C (3) | yes |
| grp_HR_vs_C_region-hipp | simple | hipp/HR (3), hipp/C (3) | yes |
| grp_LA_vs_C_region-hipp | simple | hipp/LA (3), hipp/C (3) | yes |
| grp_LR_vs_C_region-hipp | simple | hipp/LR (3), hipp/C (3) | yes |
| grp_C_vs_M_region-hipp | simple | hipp/C (3), hipp/M (3) | yes |
| grp_HR_vs_HA_region-hipp | simple | hipp/HR (3), hipp/HA (3) | yes |
| grp_LA_vs_HA_region-hipp | simple | hipp/LA (3), hipp/HA (3) | yes |
| grp_LR_vs_HA_region-hipp | simple | hipp/LR (3), hipp/HA (3) | yes |
| grp_HA_vs_M_region-hipp | simple | hipp/HA (3), hipp/M (3) | yes |
| grp_LA_vs_HR_region-hipp | simple | hipp/LA (3), hipp/HR (3) | yes |
| grp_LR_vs_HR_region-hipp | simple | hipp/LR (3), hipp/HR (3) | yes |
| grp_HR_vs_M_region-hipp | simple | hipp/HR (3), hipp/M (3) | yes |
| grp_LR_vs_LA_region-hipp | simple | hipp/LR (3), hipp/LA (3) | yes |
| grp_LA_vs_M_region-hipp | simple | hipp/LA (3), hipp/M (3) | yes |
| grp_LR_vs_M_region-hipp | simple | hipp/LR (3), hipp/M (3) | yes |
