# HANDBACK — PMID 39935788 / GSE270280

## What ran
- `inspect GSE270280` (cached data), then one case spec (`case_spec.json`) executed with `python -m tools.case_runner execute`. Status: completed; contract validator 12 records, 0 errors.
- Design: 6 male C57BL/6J hind-leg muscle samples, Con (sedentary, n=3) vs EX (6 wk moderate treadmill, n=3), independent animals, no blocking (S2.1.p1).
- Matrix: `read_count_*` columns of `GSE270280_fpkm.txt.gz` (file also holds fpkm/tpm/average columns). Counts are 95.7% integer → treated as estimated counts, rounded (documented). Alignment exact on key derived from metadata `description` (`fpkm_C_43` → `C_43`) matched to `read_count_<key>`; 6/6.
- Method: DESeq2 (pydeseq2 Wald), `~ grp`, EX vs Con — reproduces the paper's DESeq route (S2.3.p1). Screen route (limma on FPKM) not used because counts are deposited.
- Enrichment: ORA (Enrichr GO/KEGG) and GSEA Hallmark completed (paper reports GO/KEGG; kept separate from DE).

## DEG counts vs paper
Paper threshold (S3.3.p1 read with S3.4.p1): adjusted p < 0.05, no fold-change cutoff ("Log2 FC > 0 or < 0").

| Contrast | Ours (padj<0.05) | Paper | Audit (raw p<0.05) |
|---|---|---|---|
| EX vs Con | 1204 (642 up / 562 down) | 1091 (594 up / 497 down) | 2492 |

Named genes: Tpm1 up (padj 8.7e-6) and Mybph up (log2FC 1.25) — match paper; Aco2 and Myh1 down at transcript level (padj 0.009, 0.043) — match S3.4.p3. RT-qPCR genes (S3.7.p1): Atp5po (annotated `Atp5o` in the GRCm38 matrix) up, padj 0.0014 — consistent; Atp5mg (`Atp5l`) up but NS (padj 0.31); mt-Atp8 not present in the matrix (no mitochondrial genes in the deposited file).

## Deviations
- Counts rounded to integers before DESeq2 (4.3% of values fractional); pydeseq2 instead of the provider's DESeq version.
- Paper threshold wording ambiguous ("p value < 0.05 after verification"); interpreted as FDR. GEO data_processing states p<0.05 & |log2FC|>1, conflicting with the paper text (recorded as discrepancy). Raw-p audit given.
- Paper says GRCm39; GEO says grcm38.p6 (matrix symbols are GRCm38-era).

## Tool problems
- `tools/case_runner.py:1024` paper gene lookup is exact-symbol only: `Atp5mg`/`Atp5po` returned null although present under old symbols `Atp5l`/`Atp5o`. No alias resolution; checked manually.
- `inspect` reports `alignment_keys` only for the fpkm_ columns (6 of 24 matrix columns); it does not flag that the same file also holds read counts, so the candidate type "linear_normalized or estimated_counts" could steer to FPKM/limma (the screen route did). Minor.
