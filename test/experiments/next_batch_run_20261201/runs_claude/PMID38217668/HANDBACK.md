# HANDBACK: PMID38217668 / GSE234278

**Status: finished.** One valid exercise contrast ran as a declared deviation from the paper's route.

## What ran
- **Paper:** 4 male mice with 4 weeks of voluntary wheel running vs 4 sedentary mice (wheel blocked). Whole-hippocampus 10x snRNA-seq. The paper's DE (S2.5.p1) is Seurat `FindMarkers` with MAST per cell, run per cluster in 19 of 21 clusters (InN2 and ExN12 excluded), with `latent.vars = batch + percent.mt`.
- **Data:** GEO holds only per-sample CellRanger `filtered_feature_bc_matrix` MEX archives (nested tar.gz inside `_RAW.tar`). It has **no cluster or cell-type labels and no batch field**.
- **Nucleus filter:** I applied the paper's nucleus filter (S2.3.p2: ≥200 genes, 500–50,000 UMIs, percent.mt ≤ 0.1). This kept 23,682 nuclei, against the paper's 22,817 after doublet and cluster removal. Scripts: `scripts/01_unpack_qc.py` and `scripts/02_run_case.py`.
- **Pseudobulk:** raw UMIs of all QC-passing nuclei summed per mouse (`aggregate_pseudobulk`, min_cells 10). This gives 8 samples (4 vs 4) and 21,073 genes tested.
- **Model:** DESeq2 `~ condition`, exercise vs control, alpha 0.05. Suitability verdict: analyzable; all mice male, and the sex check agreed.
- **Gates recorded:** all, in `case_01/decisions.json`. The contract validated, and there were 0 external LLM attempts.

## DEG counts vs the paper
- **Applied threshold:** `workflow_default`, BH padj < 0.05 with no effect cutoff. The paper states no significance rule; `logfc.threshold = 0.1` is only a test-inclusion pre-filter.
  - Result: **84 DEGs (8 up, 76 down)**.
  - The audit rule (padj < 0.05 and |log2FC| > 0.1) gives the same 84.
- **Paper's counts:** per-cluster counts appear only as Fig. 4A/B UpSet bars. Supplementary Table 16 was not available, so a numeric comparison is not possible.
- **Named genes, our whole-tissue log2FC:**

  | Gene | Paper | Our result |
  |---|---|---|
  | Prdm16 | down; InN2 lost with exercise | −2.51, padj 0.0036, **agrees** |
  | InN2 markers Ano1, Ano2, Zic4, Ankfn1 | — | all significantly down, consistent with the InN2 loss |
  | Vps13a | up | +0.32, ns |
  | Plxna4 | up | +0.08, ns |
  | Zbtb16 | up | +0.26, ns |
  | Fkbp5 | up | +0.38, ns |
  | Ddx5 | down | −0.15, ns |
  | Tcf4 | down in ExN1/InN1 | +0.06, ns; direction differs (in study caveats) |
  | Bdnf | not significant | ns, agrees |
  | Hes1, Klf8, Nr2f2 | regulons up in ExN6 | small positive changes, ns |

- **What drives the signal:** the top whole-tissue DEGs are mostly *down* in exercise and look like InN2 markers (Prdm16, Zic1/4, Ano1/2) plus meningeal or choroid-plexus genes (Col6a3, Ebf2, Zic2, Clic6). So the whole-tissue signal is mostly a change in cell composition or dissection, not a within-cell-type expression change. This is recorded as a caveat.

## Deviations (declared)
1. **Per-cluster estimand replaced by a whole-hippocampus per-mouse pseudobulk.** No cell labels were deposited, and the route does not re-cluster. Cell-type proportion analysis was not run either.
2. **Paper's MAST per-cell test is blocked (`paper_route`); DESeq2 on pseudobulk ran instead.** Cells are pseudoreplicates, and there is no Seurat/MAST executor.
3. **Covariates dropped.** Batch is not deposited: the A/B title letter maps one-to-one onto condition, and I read it as the group label. percent.mt is a per-cell covariate with no meaning after summing.
4. **DoubletFinder and removal of clusters 22–24 not reproduced.**
5. **36 duplicated gene symbols (72 rows) dropped** before DE (see problem 1).

## Tool problems
1. `tools/scrna_tools.py:61` (`_read_mtx_dir`) keeps only the symbol column of `features.tsv` and drops the Ensembl IDs. Duplicate symbols therefore give the pseudobulk counts a non-unique index, and DESeq2 needs unique gene names. I removed the 72 rows by hand.
2. `tools/scrna_tools.py:112` (`aggregate_pseudobulk`) takes a single matrix path. The common GEO layout, one 10x MEX per sample, needs one call per sample and a manual column merge, which I did in `02_run_case.py`.
3. `tools/geo_tar.py:189`: `inspect` / `merge_raw_tar` reports `no_supported_members` for a `_RAW.tar` of nested per-sample 10x MEX `.tar.gz` archives. There is no unpack path for single-cell deposits; I unpacked them by hand in `01_unpack_qc.py`.
