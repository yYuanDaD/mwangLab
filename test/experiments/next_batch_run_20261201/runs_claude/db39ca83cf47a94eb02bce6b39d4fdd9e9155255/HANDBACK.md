# HANDBACK — GSE109657 / PMID 30429512 (PMC6235852)

**Status: finished**, route `declared_deviation`. Contract validator: 13 records, 0 errors.

## What ran
- **Paper:** 11 untrained young men; vastus lateralis biopsies before and after 6 weeks of supramaximal HIIT, run on Affymetrix Human Gene 2.0 ST (GPL16686). No control group. Paired Student's t-test per probe set, FDR-adjusted, FC > 1.2 or < 0.8 and FDR < 0.05 (S4.13.p2). Result: 79 up and 73 down (Tables 2–3).
- **Matrix:** GEO has no processed matrix file, and `_RAW.tar` holds CEL files. `inspect` found no matrix. `prep_soft_matrix.py` (listed in `prep_scripts`) extracts the 22 SOFT sample tables.
  - The VALUEs are log2(RMA / per-probe median): the median of every probe across the 22 samples is 0. This is the paper's own transform.
  - GPL16686 in GEO has no gene-symbol column and no `.annot` file. Transcript clusters were mapped through `GB_ACC` (RefSeq) to symbols with MyGene.info: 16,929 of 53,617 clusters. One cluster per symbol (the one with the highest variance) gives 15,628 genes.
- **Alignment:** exact match on GSM IDs. `time` and `subject` come from the title (`Muscle_pre_N` / `Muscle_post_N`).
  - The data support pairing by N: on the 3,000 most variable genes, same-N pre/post Spearman r = 0.21 vs −0.08 for other pairs.
- **Design / covariance:** paired post vs pre, with subject as a blocking term. Suitability verdict: analyzable.
- **Method:** limma `~ subject + time` (`tools.limma_tools:run_limma_analysis`).
- **Threshold:** the paper's rule on the deviation route: padj < 0.05 and log2FC > 0.2630344 (FC 1.2) or < −0.3219281 (FC 0.8). Audit rule: padj < 0.05 with no FC cutoff.

## DEG counts vs paper (paper threshold FDR < 0.05, FC > 1.2 / < 0.8)
| Contrast | Ours (up/down) | Paper (up/down) | Audit (padj < 0.05 only) |
|---|---|---|---|
| post vs pre HIIT (paired) | **86 (31/55)** | **152 (79/73)** | 127 |

Named paper genes, checked under the applied rule:
- 14 of the 18 named genes are in our gene universe, and all 14 change in the paper's direction.
- 13 of those 14 pass the rule.
  - Up: NMRK2 (log2FC 2.19), CA14, CARNS1, FGF6, SGK1, KDR.
  - Down: MSTN, ASB15, NRAP, ALDH2, MYLK2, SMTNL1, LGR5.
- PGK1 misses by a hair: log2FC 0.2625 vs the 0.2630 cutoff (padj 0.039).
- Absent from the universe because their clusters have no RefSeq `GB_ACC`: MYLK4, PPP1R3C, PKM, COL4A1. PPARGC1A and MYH1 are absent for the same reason.

Enrichment (kept separate from the DE result):
- **Hallmark GSEA:** oxidative phosphorylation is up (NES 2.29, FDR ≈ 0), consistent with the paper's mitochondrial and aerobic adaptation. Protein secretion is down (NES −2.31) and TGF-β is down (FDR 0.047).
- **ORA up:** KEGG beta-Alanine metabolism (adj p 0.029), which contains CARNS1. PI3K-Akt was among the top terms but not significant (adj p 0.12). No GO BP term reached adj p < 0.05.
  - So we do not reproduce the paper's significant categories "glucose metabolism / ECM / angiogenesis". The small up list (31 genes) and the missing PKM, PPP1R3C and COL4A1 limit this.
- **ORA down:** GO negative regulation of translational initiation (adj p 0.012).

## Deviations (declared in the spec)
1. limma moderated paired t (subject fixed effect) instead of an ordinary paired Student's t-test. The runner has no paired-t executor.
2. No negative-control low-expression filter. The deposited values are median-centred, so absolute levels are lost; re-processing the CEL files would need oligo + pd.hugene.2.0.st, which are not installed. The gene universe differs, so the FDR denominator differs.
3. Analysis is at gene level (RefSeq-mapped symbols, 15,628 genes), not at the paper's probe-set level.
   - The paper's tables include many snoRNA, miRNA and LOC clusters (e.g. the SNORD115 family, MIR378I, LOC100131174). These have no RefSeq accession and are not in our universe. This explains much of the up-count gap (31 vs 79).
4. Caveat recorded in the study gate: there is no non-training control, so post vs pre includes any time or biopsy effect (paper S3.2.p9).

## Tool problems
- **`case-spec.md` executor table vs `tools/limma_tools.py:17`.** `references/case-spec.md:63` says limma takes args "as DESeq2" (incl. `alpha`, list-style `covariate_columns`). `run_limma_analysis` accepts no `alpha` and takes `covariate_columns` as a string. The first `execute` failed with `TypeError: unexpected keyword argument 'alpha'`. The fix was dropping `alpha` and passing `"subject"`. The previous attempt is in `_previous/`.
- **`case_runner inspect` cannot build a matrix for array series that have only SOFT sample tables plus a CEL `_RAW.tar`** (`no_supported_members`). There is no fallback to the SOFT/series-matrix VALUE columns, and there is no platform-annotation (symbol) mapping for GPL16686. This needed a hand-written prep script plus a MyGene RefSeq mapping that covers only about 32% of clusters.
- Environment: the GEO FTP has no `GPL16686.annot.gz` (it returns an HTML 404 page), and R lacks `hugene20sttranscriptcluster.db`, `oligo` and `pd.hugene.2.0.st`.
