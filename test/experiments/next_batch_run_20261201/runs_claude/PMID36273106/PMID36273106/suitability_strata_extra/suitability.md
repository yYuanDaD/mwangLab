# Suitability: all_celltypes_strata

Verdict: **analyzable**

| Check | Status | Detail |
|---|---|---|
| Data type | pass | raw counts; route: DESeq2 / edgeR / limma-voom |
| Grouping | pass | cond: 2 levels |
| Covariance | pass | not_required; subject: omit (one sample per subject per factor level set: an identifier, not a block) |
| Sample size | pass | 6/6 comparisons have >= 3 per group |
| Required data | - | files: gene x sample raw (or estimated) count matrix; sample metadata table. fields: sample ID matching the matrix columns; group / condition per sample; subject or animal ID when samples are repeated; sex (for the sex check); batch, lane or sequencing run when the paper used it |

## Comparisons

| Comparison | Kind | Cells (n) | Analyzable |
|---|---|---|---|
| cond_post_vs_pre_celltype-endothelial | simple | endothelial/post (3), endothelial/pre (3) | yes |
| cond_post_vs_pre_celltype-lymphoid | simple | lymphoid/post (3), lymphoid/pre (3) | yes |
| cond_post_vs_pre_celltype-mesenchymal | simple | mesenchymal/post (3), mesenchymal/pre (3) | yes |
| cond_post_vs_pre_celltype-myeloid | simple | myeloid/post (3), myeloid/pre (3) | yes |
| cond_post_vs_pre_celltype-myogenic | simple | myogenic/post (3), myogenic/pre (3) | yes |
| cond_post_vs_pre_celltype-pericyte | simple | pericyte/post (3), pericyte/pre (3) | yes |
