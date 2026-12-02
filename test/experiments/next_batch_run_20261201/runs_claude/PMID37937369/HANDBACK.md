# HANDBACK PMID37937369 / GSE209885

STATUS: finished (decision valid, execution completed, route paper_aligned with declared matrix deviation)

## What ran
- Paper (PMC10834330): AR97Q male mice, 4-wk forced running (5-9 wk), quadriceps microarray at 9 wk, n=3 Ex vs 3 Sed (S3.4.p1, FIG4 legend). Estimand: exercise vs sedentary within AR97Q (WT not profiled).
- GSE209885 has no deposited matrix; `inspect` found none (RAW.tar = Agilent Feature Extraction files). `prep_matrix.py` rebuilt a matrix from the soft-file sample tables (Agilent Processed Signal, global-scaled, linear), dropped control probes/no-symbol probes, log2-transformed, and averaged probes per gene symbol (47,700 probes -> 27,306 genes).
- Alignment: exact on `geo_accession` (6/6); grp from title (EX 3, SED 3). Suitability: analyzable.
- Method: limma moderated t (`run_limma_analysis`), `~ grp`, no covariates (independent animals, no batch field).
- Threshold: paper FDR < 0.05 and |log2FC| >= 1 (S3.4.p1) -> padj < 0.05, |log2FC| >= 1 (effect inclusive). Audit: padj < 0.05 only.
- Enrichment: GSEA Hallmark completed (top: OXPHOS NES 2.43 FDR 0; Myogenesis NES 1.49 FDR 0.035). ORA failed (only 1 DEG).

## DEGs vs paper
- Ours: 1 DEG (0 up / 1 down) at the paper threshold; audit padj<0.05: 1. Paper: 791 (230 up, 561 down).
- Sensitivity (not the paper rule): raw p<0.05 & |log2FC|>=1 = 882; raw p<0.05 = 7971; padj<0.2 = 10976; min padj 0.048. The paper's count is close to what a raw-p rule would give, so its "FDR" may not be a strict BH on this data; not verifiable (paper does not name the DE tool; iDEP implied).
- Named genes: Chrng log2FC -3.22 (p 0.0074, padj 0.10), down as in paper. Myh3 log2FC -0.87 (p 0.25, padj 0.41), down but weak.
- Direction of enrichment (OXPHOS/mitochondrial up in Ex) agrees with paper S3.5.

## Deviations
- Matrix reconstructed from soft sample tables, gene-averaged (paper likely worked probe-level via iDEP); DE test not named in paper (limma assumed). Probe-to-gene collapse and lack of low-expression filtering may change counts.
- The large count gap is not explained by a data error that I found; spearman among arrays 0.96-0.97, n=3 per group limits power.

## Tool problems
- `tools/case_runner.py:1120` template and `references/case-spec.md` ("limma ... as DESeq2") list `alpha` for limma, but `tools/limma_tools.py:17 run_limma_analysis` has no `alpha` -> TypeError on first run (fixed in spec by removing it).
- `inspect` / merge_raw_tar cannot parse Agilent Feature Extraction `_RAW.tar` members (ParserError, note in inspect_GSE209885.json); no fallback to the soft sample tables, so a prep script was required.
- ORA with 1 DEG reports a `failed` status rather than a not_run for too few genes (acceptable, informational).
