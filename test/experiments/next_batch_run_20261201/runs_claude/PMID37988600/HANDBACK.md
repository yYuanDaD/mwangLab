# HANDBACK PMID37988600 (PMC11031218): LRE/RES training, GSE161750 + GSE244359

STATUS: finished (both cases run; decision valid, execution completed; validator 26 records, 0 errors)

## What ran
- Neither series ships a processed matrix (only CEL / IDAT in `_RAW.tar`), but the SOFT sample tables hold values. `prep_matrices.py` built:
  - GSE161750: Clariom S SST-RMA log2 values (21448 clusters). Mapped to symbols from platform RefSeq text, 19388 genes, mean over clusters per symbol.
  - GSE244359: EPIC beta (847460 CpGs x 36).
- Responder labels (RES n=11, LRE n=7) are not in GSE161750; they come from GSE244359 `characteristics_ch1.3.group`, by subject id. The paper's 7 excluded subjects (50,58,61,62,66,67,72) were removed, leaving 18 subjects x w0/w10 = 36 arrays in both series.
- Four limma contrasts per series, each on its own subset:
  - Training effect (w10 vs w0) in RES and in LRE, with subject as blocking term.
  - RES vs LRE at w0 and at w10, between subjects.
- GSE244359: beta -> M-values, then limma.
- Enrichment not run (the request asks for expression effects; the paper's KEGG used DAVID).

## DEG counts vs paper
Paper threshold: raw P <= 0.05, no fold-change cutoff (S2.2.p1, S2.3). Applied the same rule. Audit: BH padj < 0.05.

| Contrast (GSE161750) | ours (up/down) | paper | audit padj<0.05 |
|---|---|---|---|
| RES w10 vs w0 | 1542 (814/728) | ~1600 | 4 |
| LRE w10 vs w0 | 1222 (637/585) | ~1600 | 0 |
| RES vs LRE, w0 | 910 (378/532) | 970 | 0 |
| RES vs LRE, w10 | 946 (460/486) | 1312 | 0 |

- The paper's 248 genes shared by LRE and RES were not computed.
- Named genes (p, ours):
  - CPT2 in RES w10 vs w0: 0.017 (CS 0.63 and SLC25A5 0.69, which the paper calls RES-specific, are not significant here).
  - COL4A1 in RES w10 vs w0: 2e-4 (LRE 0.058).
  - FOXRED1 at w0: 0.016. POLE2 at w0: 0.036. COL1A1 at w10: 0.049.
  - STK40 at w0: 0.35. ZCWPW2 at w0: 0.74. ITGA5, LAMA3 and REEP6 at w10 are not significant.
- GSE244359 (methylation): 0 CpGs with BH padj < 0.05 in all four contrasts. The paper reports no methylation DMP counts or threshold, so the default rule was used and the result is exploratory.

## Deviations and caveats
- The GEO record says muscle biopsies were taken one hour after a 30 min training bout (files B_AC/T_AC). The paper says resting biopsies 60 min after an OGTT (S1.2.p1). Contrasts here are w0 vs w10 in the post-acute-bout state. GSE161749 may hold the resting biopsies and was not in scope.
- Pairing is not stated in the paper. I used subject blocking for training contrasts, so counts can differ from an unpaired t test.
- Matrix was rebuilt from SOFT tables with a symbol collapse (mean) and unmapped clusters dropped, not the TAC gene list.
- Raw P <= 0.05 gives about 1000-1500 DEGs with almost none surviving FDR, so the paper's counts are mostly nominal. The paper's mitochondrial and ECM claims are only partly reproduced.
- n = 7 (LRE) and 11 (RES) per group: sample-size warning in suitability.

## Tool problems
- `tools/limma_tools.py:26,115`: `covariate_columns` is a comma-separated string. A list (the spec's natural form, and what `joint_contrasts` takes) fails with `AttributeError: 'list' object has no attribute 'strip'`. The case-spec doc does not say it is a string for limma. Fixed in the spec by passing `"subject"`.
- `tools.case_runner execute` stdout prints only the first execution error and needed repeated 10+ min runs, because the 847k-CpG methylation fit reruns on every retry.
- `inspect` finds no matrix for series whose values live only in SOFT sample tables (data_row_count in metadata hints at it).
