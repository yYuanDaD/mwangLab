# HANDBACK PMID40395774 / GSE289853 (swimming vs non-swimming, mouse bone marrow scRNA-seq)

STATUS: finished (route `declared_deviation`, validator errors: 0, external LLM attempts: 0)

## What ran
- Paper (PMC12067880): 12 wk swim vs sedentary, 6 mice/arm pooled into 3 libraries/arm; scRNA-seq with per-cell-type GSEA/AUCell analyses. No DEG test, no DEG count, no DE threshold reported (S2.4.p1, S2.5.p1).
- GSE289853 deposits only six per-library 10x MTX tarballs (`GSE289853_RAW.tar`, integer UMI counts). **No cell-type labels are deposited**, and the repository tools do not cluster or annotate. The per-cell-type estimand could therefore not be reproduced.
- Prep script `scripts/make_pseudobulk.py`: summed raw UMI over all cells per library (10.1-10.8k cells each), 120 duplicated gene symbols summed, giving 53,595 genes x 6 libraries (`pseudobulk_allcells_counts.csv`). The unpacked MTX folders were deleted afterwards, so re-extract `GSE289853_RAW.tar` into `unpacked/` to rerun.
- `case_runner execute case_spec.json`: DESeq2 `~ grp`, SW vs NC (3 vs 3), alpha 0.05. Suitability: analyzable. Alignment is exact on the GSM index.
- GSEA (MSigDB Hallmark, ranked by `stat`) completed. The paper's custom integrin/ERK gene sets are not available.

## DEGs vs paper
- The paper has no DEG counts and no DE threshold, so no numerical comparison is possible. The applied rule is `workflow_default`: BH padj < 0.05, no effect cutoff.
- Ours: 7,675 DEGs (3,753 up, 3,922 down). Audit rule (padj < 0.05 and |log2FC| > 1): 1,155.
- Paper-named genes (whole marrow, not cell type):

| Gene | log2FC | padj | Paper direction |
|---|---|---|---|
| Tln1 | +0.60 | 8e-15 | up in neutrophils (agrees) |
| Rock1 | +0.50 | 3e-8 | up in neutrophils (agrees) |
| Akt2 | +0.28 | 0.0013 | up (agrees) |
| Akt1 | +0.15 | 0.11 | up (not significant) |
| Stat3 | +0.66 | 5e-10 | ERK1/2-related TF changed |
| Fos | -2.37 | 4e-8 | changed |
| Jun | -3.13 | 3e-10 | changed |

- Fos and Jun fall and the paper says ERK1/2 falls in macrophages and monocyte progenitors (S3.4.p1). The neutrophil direction is not stated.
- GSEA Hallmark: only MITOTIC_SPINDLE is significant (NES 2.35, FDR 0). Nothing integrin- or ERK-specific.

## Deviations
1. Whole-bone-marrow pseudobulk instead of per-cell-type analysis. The paper reports a swim-driven rise in neutrophil and macrophage proportions (S3.2.p1), so many of the 7.7k DEGs are probably composition shifts rather than within-cell regulation. Treat the count as exploratory in meaning, even though n = 3 per arm.
2. DESeq2 Wald test instead of the paper's single-cell GSEA/AUCell.
3. Covariance is `not_required`, but the library-to-batch assignment is unknown.
4. Composition changes and cell-cell communication were not analyzed (no executor, no labels).

## Tool problems
- `tools/scrna_tools.py:_load_scrna` (around L84-92) requires a barcode-indexed cell-metadata file for 10x MTX input. It cannot take several per-sample MTX directories, and it has no all-cells option. Per-library MTX data with no annotations therefore needed a hand-written prep script.
- `case_runner inspect` merges `_RAW.tar` only for flat per-sample count files. For nested `*_matrix.tar.gz` MTX members it returns only `no_supported_members`.
- A `recode` on a column that is not yet defined raises "recode column 'grp' not in metadata". The spec needs an explicit alias first (`native.py:471`). The error does not hint at this.
- Environment: GNU `tar` on PowerShell mis-parses `E:\` paths, so relative paths are needed.
