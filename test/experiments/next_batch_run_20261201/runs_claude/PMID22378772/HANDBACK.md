# HANDBACK - PMID 22378772 / GSE32391

**The comparison with the paper rests on the abstract only (PubMed efetch) plus the GEO series description. No full text was available.**

## What ran
- Gates: paper_reconstruction, ownership, alignment, matrix, design, covariance, method, threshold, execution, enrichment, study. All recorded; validator: 0 errors; status completed.
- Data: GSE32391 deposits only non-normalized Illumina (MouseWG-6 v2, GPL6887) signal with interleaved detection p-values. `prep_gse32391.py` maps 7EX_rp1-6 to GSM801694-99 and 7SED_rp1-6 to GSM801700-05 (same order as sample titles), keeps probes with detection p<0.05 in >=6 arrays (18,783 of 45,281), log2, quantile normalization, collapses to gene symbol by the highest-mean probe (13,608 genes). Output: `GSE32391_gene_log2qn.csv`.
- Design: EX (6) vs SED (6), independent male C57BL/6 animals, no covariates. limma moderated t, `~ grp`, contrast EX vs SED.
- Threshold: the abstract states >=1.3-fold and <=5% FDR. Applied: padj <= 0.05 and |log2FC| >= log2(1.3) = 0.3785116 (source `paper_on_deviation_route`). Audit rule: padj < 0.05 with no effect cutoff.
- Enrichment: ORA and GSEA ran and completed (outputs in the case folder). They are kept separate from the DE result.

## DEG counts vs the paper
- Ours: 11 DEGs (2 up, 9 down) under the paper's rule. The audit rule (padj < 0.05, no fold change) also gives 11.
- Paper: 142 known genes, 92% repressed, 14 induced.
- Direction matches: most DEGs are repressed (9/11 here, 92% in the paper).
- The paper's induced genes (padj, log2FC): Ttn 0.167 (+0.43), Actn2 0.264 (+0.20), Myom2 0.103 (+0.78), Alas1 0.112 (+0.46). All are induced in our data, but none is significant at FDR 5%.
- Our count is far smaller than the paper's. The paper's exact test and normalization are unknown (abstract only).

## Deviations
- log2 + quantile normalization and limma instead of the paper's lumi VST + robust spline normalization (GEO `data_processing`). The test used for the 5% FDR is not stated in the abstract.
- Probe-to-gene collapse by the highest-mean probe, and a detection filter (>=6 arrays at p<0.05) that the paper may not have used.
- Route: `declared_deviation`.
- Ownership and the sample sets rest on design match to the abstract, since the paper text was not read.

## Tool problems
- `tools/limma_tools.py:17`: `run_limma_analysis` has no `alpha` argument. `references/case-spec.md` says limma args are "as DESeq2", which includes `alpha`, and passing it raised `TypeError: unexpected keyword argument 'alpha'`. The spec was fixed by removing it. The doc is misleading.
- The `recode` field in `case-spec.md` is not shown as nested per column (`{"grp": {"exercised": "EX"}}`). I found this out from the spec_error.
- `case_runner inspect` cannot parse the Illumina non-normalized file (`ParserError: Expected 1 fields in line 6, saw 24`). It has `#` comment lines and interleaved "Detection Pval" columns, so a prep script is needed.
- The GEO metadata `data_processing` text is mojibake (`鈥榣umi鈥`). This is harmless.
