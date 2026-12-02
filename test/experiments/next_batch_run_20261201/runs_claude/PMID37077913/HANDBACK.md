# HANDBACK PMID37077913 / GSE212740

**STATUS: refused** (at `alignment`, after `paper_reconstruction` and `ownership`; `matrix`/`design` not reached)

## What ran
- `case_runner inspect GSE212740`: no matrix candidates; metadata has 8 samples (Pre x3, 80% VO2max x3, 1 h recovery x2); donors 2001-2003 (from file names).
- Opened the `_RAW.tar` read-only: each sample is a nested `.tar.gz` holding an **unfiltered 10x** `features.tsv.gz` (36,601 genes), `barcodes.tsv.gz` (72k-95k barcodes per sample) and `matrix.mtx.gz`. There are no cell calls and no cell-type labels.
- `case_runner execute` with a refused alignment gate could not produce records (see tool problems). No DE, no enrichment, no counts were produced.

## Why refused
- The paper's estimand (S3.1.p2, Fig 1D/E) is within-cell-type rest vs exercise DGE across Azimuth PBMC clusters (Seurat FindMarkers, Padj<0.05; GSEA FDR<0.25, S2.4.p1/S2.6.p1). The authors derived the cell calling (emptyDrops) and the Azimuth labels. Neither is deposited.
- The skill's single-cell route uses supplied cell types and does not re-cluster. Without a cell type per cell, per-cell-type donor pseudobulk cannot be built.
- Whole-sample PBMC pseudobulk is a different estimand. Exercise changes composition strongly (NK-cells about 3.4x, monocytes about 1.9x, Table 1), so it would mostly measure composition and not transcriptional change.
- Our own clustering and annotation would be a new analysis, not the paper's. It would also need cell calling from about 85k-barcode raw matrices.
- Exercise contrast itself is valid: paired donors, pre vs during exercise, n=3. The 1 h recovery arm (2 donors) is not in the paper's contrast.

## DEG counts vs paper
None produced. Paper threshold: Padj < 0.05 per cell cluster (no fold-change cutoff, log2FC cutoff 0); 64 DEGs overall across 26 subsets (S4.p3); per-cell-type counts only in Fig 1D and Table S2, which are not in the text.

## Deviations
None executed.

## Tool problems
- `tools/case_runner.py` spec validation (spec_error "give exactly one of inputs.matrix or inputs.raw_tar") forbids a case with no matrix, so a refusal at `alignment` for a study with no deposited count matrix cannot be recorded. `raw_tar: true` then raises `NativeToolError` at `tools/native.py:626` (`merge_raw_tar`, no_supported_members) because the RAW.tar members are nested `.tar.gz` of 10x mtx. Result: `records: 0`; `case_spec.json` and `case_runner.log` hold the decision, with no decision-contract record.
- `inspect` reports `matrices: []` for 10x mtx archives without saying so.
