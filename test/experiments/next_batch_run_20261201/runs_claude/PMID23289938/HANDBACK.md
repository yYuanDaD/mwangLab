# HANDBACK - PMID 23289938 / GSE34788

**The comparison with the paper rests on the PubMed abstract only. No full text was available.**

## What ran
- Run label PMID23289938; case spec `case_spec.json`; `python -m tools.case_runner execute` completed, with 0 validator errors.
- The cache held only `GSE34788_RAW.tar` (CEL files); `inspect` found no matrix. I downloaded the GEO `GSE34788_series_matrix.txt.gz` into `data/GSE34788`. It holds log2 values after GCRMA, median polish and quantile normalisation in Partek. It covers 32,968 probe sets (GPL6244, Affymetrix Human Gene 1.0 ST) x 120 arrays. `prep/series_matrix_to_csv.py` converts it to CSV.
- Design: 60 women, each with a before and an after sample (all 60 pairs complete). Responder group is the composite score (the paper's "global fitness index"): 16 high and 44 low. Contrast: limma `paired_change` (after minus before within each subject, then `~ C(grp)`), high vs low responders. The suitability verdict was `partially_analyzable`, with warnings on covariance and sample size.
- Route: `declared_deviation`.

## DEG counts vs paper
- Paper threshold: FDR < 10% and FC > 1.5. I applied padj < 0.1 and |log2FC| > log2(1.5) = 0.5849625.
- Paper: 43 transcripts (39 genes), in pre-menopausal women only.
- Ours: 0 DEGs. Minimum padj is 0.206. For reference, 1,684 probe sets have raw p < 0.05, and 249 have |log2FC| > 0.585.
- The named genes (TIGD7, UQCRH, PSMA6, WDR12, TFB2M, USP15) are not mapped to probe sets, so I did not look them up.

## Deviations
1. The paper restricts to pre-menopausal women. Menopausal status is not in the GEO metadata, so all 60 women were used. This probably explains part of the zero-count difference, because the sample set differs.
2. The paper's exact statistical method is unknown. The GEO `data_processing` text is truncated at "analyzed with the Signific...". I used limma on within-subject differences.
3. Rows are probe-set IDs and were not mapped to gene symbols, so no enrichment ran (`enrichment: []`).
4. I read "FC>1.5" as a group difference of the pre-to-post change on the log2 scale. The abstract does not say how the paper defined it.

## Tool problems
- The `inspect` call alone does not use GEO series matrix files: with only a `_RAW.tar` of CEL files it reports "no_supported_members" and `matrices: []`. A manual download of the series matrix plus a prep script was needed.
- The series-matrix file read with the default encoding (GBK) fails on Windows (`UnicodeDecodeError` on byte 0x9d); I read it with `encoding='utf-8'`.
- The `comparison` block in the `execute` output reports `ours: null` for `grp_resp_vs_ctrl`. The table is named `grp_resp_vs_ctrl/grp_resp_vs_ctrl`, so the lookup by plain name misses it, although the count (0) exists under `executions`.
