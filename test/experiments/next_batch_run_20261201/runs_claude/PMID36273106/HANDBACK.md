# HANDBACK: PMID 36273106 / GSE214544 (run label PMID36273106)

Status: **finished** (case route `declared_deviation`, exploratory). Contract validated by `case.finish()`; 0 blocked external-LLM attempts.

## What ran
- Paper estimand: per-cell-type pre vs 3 h post single sprint bout in 3 people (S2.7.p1, S4.6.p1).
- GEO has only 10x MEX per library, no cell labels. `_RAW.tar` mtx members were extracted by hand into `data/GSE214544/_unpacked`.
- Subject 3's first-run libraries (GSM6611299/300) have every barcode contained in the deep-seq libraries (GSM6611301/302), so the deep-seq runs were used and the first runs dropped.
- QC by the paper's rules (200-3000 genes, mito < 15%, genes in >= 20 cells): 38,041 cells assigned plus ~6,285 unassigned (unassigned = no lineage marker score above threshold/margin).
- **Cell types were assigned by me** (marker-score argmax over 6 lineages), not the paper's clusters (`scripts/build_cells.py`). No Leiden/BBKNN, no DoubletFinder.
- Pseudobulk (sum of raw UMIs per subject x condition x cell type, min 10 cells): 6 cell types x 3 complete pairs.
- DESeq2 `~ subject + cond` (post vs pre), pydeseq2, per cell type. Suitability for the pairing, sample size and sex check: analyzable (sex matches metadata).
- Threshold: paper FDR < 0.05, no fold-change cutoff. Applied as BH padj < 0.05 (`paper_on_deviation_route`).
- Not run: composition change, myogenic subclusters, pseudotime, enrichment (the paper's GO terms).

## DEGs vs the paper (FDR < 0.05)
| cell type | ours (up/down) | paper |
|---|---|---|
| endothelial | 18 (16/2) | 281 |
| mesenchymal | 3 (1/2) | 304 |
| myeloid/monocyte | 0 | 120 |
| myogenic (all) | 15 (6/9) | 111 |
| pericyte | 0 | 49 |
| lymphoid | 0 | 9 |
| total | 36 | 874 (535 unique) |

The gap is expected: the paper used cells as replicates (Wilcoxon), so 3-donor pseudobulk (residual df 2) has far less power.
Named genes in the same direction (nominal p < 0.05): mesenchymal TPM1, RGCC; endothelial TIMP3 (padj 0.04); pericyte TIMP3, TPM1, ACTA2; myogenic MYOD1.
Most other named genes (VIM, UBC, GPX4, ACTB, CALM1, FTH1, HLA-E, ...) not significant. Myogenic top hits NR4A1, NR4A3, PPARGC1A and MT genes are canonical acute-exercise genes.

## Deviations
1. Self-annotated cell types (labels not deposited); ~25% of cells unassigned.
2. Pseudobulk DESeq2 with subject blocking instead of cell-level Wilcoxon; the paper's >50%-of-cells expression filter is not applied.
3. Subject 3 deep-seq libraries only; no doublet removal.
4. Exploratory: n = 3 pairs per cell type, residual df 2.

## Caveats
- Endothelial top hits (S100A8/S100A9/HBB/LCN6) look like ambient or immune/erythroid contamination, plausibly from the post-exercise immune influx. Treat that list with caution.
- Subject 3 contributes > 80% of cells but one pseudobulk per condition, so cell-poor subjects 1-2 have noisy profiles.

## Tool problems
- `tools/suitability.py:361`: with `strata=["celltype"]` and `subject`, the subject is called "an identifier, not a block" (covariance `not_required`), though the same subject spans pre and post. I ran the recorded report on one cell type's table instead (covariance `required`). The stratified report is in `PMID36273106/suitability_strata_extra`. Planned comparison names also need the `_celltype-<x>` suffix or they show as "not found".
- `tools/geo_tar.py:185`, `case_runner inspect`: a `_RAW.tar` of 10x MEX files (`matrix/features/barcodes.tsv.gz`) is skipped as `unsupported_member_type`, and the "merge_raw_tar" note says "possible dropped samples". MEX is not merged or unpacked automatically, so single-cell GEO series need a manual extract.
- `tools/native.py:388`: `align_to_metadata(key_column=...)` rejects the metadata index as a key. The pseudobulk metadata is keyed by index `pb_sample`, so the default (no `key_column`) is needed, but the error message does not say so.
- `scipy.io.mmread` returns spmatrix (DeprecationWarning noise only).
- No scanpy, igraph or leidenalg in `.venv-pdf`, so the paper's clustering could not be reproduced.
