# HANDBACK — PMC4436215 (PMID 25984722), GSE43219 + GSE66334

Status: **finished** (both cases completed, validator errors = 0). Route for both: `declared_deviation`.

## What ran
Estimand (paper S2.2.3/S2.2.6, S3.4.1): within-subject change in vastus lateralis expression 30 min after one cycling bout vs the resting biopsy. The insulin-sensitivity correlation is a secondary analysis and was not run as a contrast.

| Case | Data | Samples | Method | Threshold applied |
|---|---|---|---|---|
| GSE43219 (Agilent 4x44K) | log2(gProcessedSignal) matrix I built from the 28 FE files in `_RAW.tar` (`prep/build_gse43219_matrix.py`; 41,000 non-control probes, replicate probes averaged; no extra normalisation) | 14 subjects x rest/post, paired | limma, `~ subject + grp` | paper: Bonferroni P < 1.15e-6, applied as raw p, no fold-change cut (`paper_on_deviation_route`); audit BH padj < 0.05 |
| GSE66334 (miRNA-seq) | raw miRDeep2 counts, IDs made unique as `mature|precursor` (`prep/build_gse66334_matrix.py`; 306 repeated mature IDs; counts untouched) | 6 subjects x rest/post, paired | DESeq2 `~ subject + grp` (primary); limma on log2(CPM+1) with subject block (sensitivity) | paper Table 2 footnote P < 0.0004 applied as raw p; audit BH padj < 0.05 |

Enrichment: not run (microarray feature IDs are probes; the paper's DAVID analysis was not reproduced).

## DEG counts vs paper
| Table | Ours | Paper |
|---|---|---|
| GSE43219 post vs pre (p < 1.15e-6) | **277 probes** (222 up / 55 down; 241 genes); audit padj<0.05: 1,799 | **215 probes** (~198 up / 17 down; 130 genes) |
| GSE66334 DESeq2 (p < 0.0004) | **5** (0 up / 5 down; audit padj<0.05: 5) | **13** rows (all up) |
| GSE66334 limma log2(CPM+1) sensitivity | 2 (0 up / 2 down) | 13 |

Named genes, GSE43219 (log2FC, p): EGR1 3.79 (7e-10; about 14-fold vs paper 11.4-fold), FOS 4.14, MYC 1.68, ATF3 2.97/3.06, CTGF 2.61, CYR61 3.7-3.9, ADAMTS4 4.07, GADD45B 1.96, SLC25A25 1.95, VEGFA 0.67 (p 3.9e-6, significant), JUN 0.78 (p 1.1e-4, not significant at 1.15e-6), GIMAP8 -1.11 (down, as in paper). SLC2A4 and PPARGC1B were not significant, as in paper.

GSE66334 paper miRNAs (miR-378a-3p/5p, 378f, 30a-5p, 30d-5p, 22-3p, 128, 532-5p): all positive log2FC (0.28-0.87), matching the paper's direction, but none reaches p < 0.0004 (p 0.012-0.45). The 5 significant DESeq2 hits are decreases (miR-144-3p/5p, miR-142-5p, miR-15b-3p/5p). The paper reports miR-144 as decreased but not significant.

## Deviations
- GSE43219: GEO has no expression matrix; I rebuilt one from the Agilent FE files. The paper's normalisation is not described, so mine (FE gProcessedSignal, log2, floor at 1) probably differs. Test: limma moderated paired t instead of the plain paired t-test. The count excess (277 vs 215) and the larger down set (55 vs 17) are likely due to these.
- GSE66334: the paper does not name its test. Paper normalised to total reads; DESeq2 median-of-ratios on sparse miRNA counts normalises differently, and the signal direction of the significant hits differs from the paper. The limma log2(CPM+1) sensitivity also fails to reproduce the 13. Only 6 pairs. Feature rows are precursor-level, as in the paper's Table 2 (multi-mapped duplicates are not independent).
- Raw-p thresholds: the paper calls them Bonferroni-corrected P; I applied the stated number to the raw p-value. For GSE66334 the exact Bonferroni rule is ambiguous (footnote says P < 0.0004).

## Tool problems
- `tools/case_runner.py:674-683` (`native.confounding_report`, `native.py:560`) raises a bare `KeyError` when a `confounding_candidates` name is a raw metadata column that was not aliased. The error is swallowed, the case stops at the covariance gate, and `native.py:1205` then reports the misleading "design is paired/repeated but covariance is not 'required'". The real cause only shows when the function is called by hand. Fix: report the missing candidate column in the error.
- `inspect` / `merge_raw_tar` (`tools/native.py`, `no_count_members`): cannot merge Agilent Feature Extraction files (all 29 skipped, `count_column_none`); inspect then lists no matrix, and the user needs a prep script.
- `alignment.normalize_keys` with `key_column: null` normalises the GSM index, not the title; the error ("no matrix column matched the metadata exactly") does not tell the user to set `key_column: "title"` (inspect's `alignment_keys` suggested only `normalize_keys true`). Observed on GSE66334 (`native.py:397`).
- `paper_genes` lookup is by feature ID only (probe names on arrays), so gene-symbol lists give null for all 12 genes on GSE43219; I looked them up by hand from the FE `GeneName` column.
- Spec schema: `paper_route`, `deviations` and `caveats` must sit inside `final`; the template and case-spec.md table do not show this, and the first run returned `spec_error`.
