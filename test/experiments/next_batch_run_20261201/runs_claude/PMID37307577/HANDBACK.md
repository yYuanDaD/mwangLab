# HANDBACK: PMID 37307577 / GSE208205 (YUMMER melanoma, exercise vs sedentary)

STATUS: finished (declared deviation + exploratory strata); validator: 14 records, 0 errors; external LLM attempts 0.

## What ran
- Paper (PMC10527747): 3 sedentary vs 3 exercised YUMMER1.7 whole tumors, 10x scRNA-seq. DE was Seurat Wilcoxon on cells within clusters; GSEA used fgsea Hallmark (S2.16.p1, S3.4.p3, S3.6.p4).
- Deposit: GSE208205_RAW.tar holds 6 10x triples. There is no count matrix and no cell-type annotation. The paper's clusters are not deposited.
- `scripts/make_pseudobulk.py` applies the paper's cell QC (UMI>200, features>500, mito<10%) and sums raw UMIs per sample. Cells kept: 21,967 sedentary and 24,583 exercise, against the paper's 21,329 and 24,308 (about 3% apart).
- It builds three strata: all cells, Ptprc+Bmp2- ("immune"), and Bmp2+Ptprc- ("tumor"). Ambiguous cells are left out of the two marker strata. I used these markers because the paper uses Ptprc and Bmp2 to identify immune and tumor cells (S3.4.p2). It did not re-cluster.
- `case_spec.json` ran DESeq2 (`~ grp`, 3 vs 3) per stratum through `tools.case_runner execute`. The whole-tumor contrast is primary; tumor and immune are exploratory. GSEA Hallmark ran on the whole-tumor and tumor tables.
- Threshold: the paper states no DE cutoff, so the workflow default (BH padj < 0.05, no effect cutoff) was applied.

## DEG counts vs paper
The paper states no DEG count and no threshold, so there is no count to compare.

| Table | DEGs (padj < 0.05) | Up | Down |
|---|---|---|---|
| ex_vs_sed_all | 19 | 6 | 13 |
| ex_vs_sed_tumor | 36 | 14 | 22 |
| ex_vs_sed_immune | 3 | 0 | 3 |

## Direction vs the paper
- Tumor-cell GSEA (paper Fig 4E): hypoxia down, OXPHOS up, glycolysis down. Our tumor stratum agrees on all three:

| Hallmark | NES | FDR q |
|---|---|---|
| Hypoxia | -2.49 | 0 |
| OXPHOS | +2.17 | 0 |
| Glycolysis | -1.49 | 0.045 |

  Whole-tumor GSEA gives the same signs.
- Myeloid genes (paper Fig 6I), looked up in the immune stratum:
  - H2-Aa, H2-Eb1 and H2-Ab1 are up (log2FC about +0.37 to +0.40).
  - mt-Nd1, mt-Nd3 and mt-Nd4 are up (mt-Nd1 +0.09, mt-Nd3 +0.21, mt-Nd4 not checked).
  - All eight glycolysis genes are down (log2FC -0.27 to -0.59).
  - None passes padj < 0.05 (padj = 1.0, nominal p 0.01 to 0.64). With n = 3 and a marker-defined stratum, these are directional agreement only.

## Deviations
- Pseudobulk DESeq2 instead of cell-level Wilcoxon: cells are not replicates, and the paper's cluster labels are not deposited.
- Marker-defined strata instead of paper clusters (tumor clusters, TAMs, myeloid subsets). The whole-tumor contrast mixes in the composition shifts the paper reports (S3.4.p2).
- The paper's ERK5 S496A knock-in experiments and the flow/IF results are not in this GEO series and were not analysed.
- n = 3 per arm. The strata are exploratory.

## Tool problems
- pydeseq2 prints many "overflow encountered in exp" RuntimeWarnings (`pydeseq2/utils.py:1088`) on low-count pseudobulk genes. They do not stop the fit, and the tool output does not summarize them.
- `case_runner inspect` merges a `_RAW.tar` only for count files. For a 10x-MTX tar it reports `no_count_members` and no matrix, so single-cell GEO series always need a hand-written prep script.
- `tools.scrna_tools.aggregate_pseudobulk` cannot be used without a cell-annotation CSV, and it accepts a single MTX directory, not one per sample. I used `_read_mtx_dir` (a private function, `tools/scrna_tools.py:41`) from my own script.
- `suitability`'s `levels` report (9 SED / 9 EX) counts samples across all strata, which reads as n = 9 per arm. Each DE fit used 3 vs 3.
- A paper that states no threshold has no clean `paper_threshold` form: I used `{"metric": "not stated"}`, and the validator accepted it.
