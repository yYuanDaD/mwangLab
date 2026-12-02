# HANDBACK: GSE126296 (PMC6812755, acute sprint exercise, human vastus lateralis)

Status: finished (decision valid, execution completed, route declared_deviation, validator 0 errors).

## What ran
- GEO has no series matrix and the RAW tar holds only CEL files, so `inspect` found no matrix. `prep_matrix.py` (in this folder) read the per-sample PLIER tables from `GSE126296_family.soft.gz` (33297 probesets x 28 GSM). It mapped probesets to gene symbols using the GPL6244 `gene_assignment` field, kept "main" category probesets only, and kept the highest-mean probeset per symbol (23307 genes). The result is `prep/GSE126296_gene_values.csv`.
- Matrix type: linear PLIER signal (range 6e-5 to 37868, median 139). log2(x+1) was applied at execution.
- Design: 14 individuals, each with a pre and a 240-min post biopsy, pooled over sexes as in the paper. limma moderated t, `~ grp + subject` (paired), contrast post vs pre.
- GSEA Hallmark on the full ranking (exploratory) completed. ORA was not run.

## DEGs vs the paper
- Paper threshold: SAM, FC > 1.2 (log2 0.2630344) and FDR < 10%. The paper reports 879 DEGs (471 up, 408 down).
- Applied threshold: BH padj < 0.10 and |log2FC| > 0.2630344.
- Ours: 943 DEGs (461 up, 482 down), 1.07x the paper's count. Direction split differs (paper 471/408).
- Audit rule, padj < 0.05 with no effect cutoff: 756.
- Paper's named genes were all up as the paper reports, with log2FC (padj): FOS 5.41 (1.8e-7), NR4A3 4.91, MAFF 5.06, EGR1 5.07, JUNB 3.74, PPARGC1A 2.08, WNT9A 1.66, KLHL40 1.74, FZD7 0.73 (0.042). MSTN was down, -1.13 (4.9e-4), which is in the direction the paper reports (-2.0x).
- Fold changes (about 2^5.4 = 42x for FOS vs the paper's 75x) are compressed compared with the paper's; this is probably the log2(x+1) offset and the PLIER scale.

## Deviations
- limma instead of SAM (samr is not a supported executor), with BH padj in place of the SAM q-value. The route is `declared_deviation` and `threshold_source` is `paper_on_deviation_route`.
- Paired blocking on subject, which the paper's description does not state.
- One probeset per gene (highest mean), not the paper's (unstated) summarization.
- Matrix taken from SOFT sample tables, not CEL reprocessing.
- GEO says "240 min after exercise" and the paper says 2 h 20 min after the last sprint. This is a labelling difference only.
- The paper has no non-exercised control, and the run does not claim one.

## Tool problems
1. `tools/limma_tools.py:17-28`: `run_limma_analysis` has no `alpha` parameter. `references/native-execution.md:114` and `case-spec.md` (the limma row) say it does. The runner failed with `TypeError ... unexpected keyword 'alpha'` on the first attempt. I removed `alpha`; the runner applies the threshold anyway.
2. Suitability sex check false positive: it predicted 27 male and 1 unknown for a 14M/14F series and flagged GSM3595769 as a mismatch, with 12 more "uncertain". I checked independently. The Y-gene expression (RPS4Y1, DDX3Y, KDM5D, UTY) separates the sexes perfectly and agrees with the metadata. XIST is absent from the gene-level matrix, so the sex inference appears to depend on XIST or on a log-scale input. The inference ran on the linear matrix (it printed "values: unclear"). I treated the metadata sex labels as correct, so no samples were excluded, and the per-sex analysis was not run.
3. Suitability "Required data" row for this array case lists "protein x sample intensity matrix (LFQ / TMT reporter)" and TMT plex fields, which are proteomics text. This is a template mismatch for microarray (`tools/suitability.py:59-71` region).
4. `inspect` cannot use the SOFT sample tables when no series matrix exists (`merge_raw_tar: no_supported_members`). A prep script was needed.
