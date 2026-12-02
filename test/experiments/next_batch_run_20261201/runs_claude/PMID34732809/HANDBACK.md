# HANDBACK PMID34732809 / GSE121972 (WBV in C26 cachexia mice)

STATUS: finished (route paper_aligned; validator errors: none)

## What ran
- Matrix: GEO deposits only CEL files (RAW.tar). The runner's inspect step hung downloading it (RAW.tar.part stayed 0 bytes), so I stopped it and built the matrix from the per-sample RMA VALUE tables in the family SOFT (`prep/build_matrix.py`, 35,556 transcript clusters x 58). `prep/collapse_genes.py` maps clusters to gene symbols via the GPL gene_assignment and averages clusters sharing a symbol, giving 22,349 genes. Matrix type: log2 RMA, so limma as-is.
- Alignment: exact on the GSM index, 58/58 samples. Groups C, CW (C+WBV), T, TW (T+WBV); tissues EDL, SOL, HRT (heart). Heart has 3 per group; EDL and SOL have 5-6.
- Per-tissue pairwise limma (`run_limma_analysis`, subset by tissue), 12 tables: T vs C and T+WBV vs C (the paper's contrasts), plus the direct WBV contrasts T+WBV vs T and C+WBV vs C.
- Threshold: the paper's BH FDR < 0.01 (S2.10.2.p1), with no fold-change rule. The applied rule equals the paper's.
- Enrichment: not run. The paper's GSEA used KEGG, which is not in the repository's Hallmark GSEA route, and the task did not ask for it.

## DEG counts (padj < 0.01)
| tissue | T vs C | T+WBV vs C | T+WBV vs T (WBV in tumour) | C+WBV vs C (WBV in healthy) |
|---|---|---|---|---|
| EDL | 4166 (1973 up / 2193 down) | 1161 | 0 | 0 |
| SOL | 2560 | 629 | 0 | 0 |
| HRT | 759 | 0 | 0 | 0 |

Paper (Fig 7 Venn diagrams, q < 0.01): the counts are not in the text and I could not read the figure. I compared qualitatively and could not compare numerically. The paper says fewer genes change in T+WBV than in T for every tissue. That agrees with our counts (EDL 4166 -> 1161, SOL 2560 -> 629, HRT 759 -> 0).

## Scientific reading
Exercise-like training (passive whole-body vibration) has no significant direct effect on the transcriptome at FDR < 0.01 in any tissue, in either tumour-bearing or healthy mice. The paper's "attenuation" is the difference in significant-gene counts between T vs C and T+WBV vs C. A direct T+WBV vs T test shows nothing at this threshold. A smaller DEG count is not evidence of a training effect, and the paper's own conclusions call the effect "subtle". Because of this I labelled the direct contrasts as the primary contrasts and the paper's as secondary.

## Deviations
- Preprocessing differs from the paper. The paper used AffyPLM RMA with custom CDF v22 (22,135 genes). I used GEO's oligo RMA at transcript-cluster level, averaged to symbols (22,349 genes).
- Pairwise two-arm limma per contrast, not one 4-group fit. Variance is pooled within each pair rather than across all groups. This may shift the DEG counts slightly versus the paper.
- The 5 mice with TW in EDL and SOL contribute one array per tissue. No pairing across tissues is used, because the tissues are analysed separately.

## Tool problems
- `python -m tools.case_runner inspect` hung on GSE121972 for more than 10 minutes. The series has no matrix and no supplementary expression file, so it tried to download a 40 MB+ `_RAW.tar` that never finished (`.part` file at 0 bytes). It does not fall back to SOFT sample tables, although they carry the RMA values. I did not find the file:line.
- The suitability `planned` names (`grp_T_vs_C_tissue-EDL`) were guessed. Names that match nothing raised no error. The run printed 18 analyzable comparisons, but the `planned` list was not cross-checked against them. I did not verify the naming.
- A wrong alias name (`tis_raw` instead of `tis`) silently produced a differently-named factor and a `not_analyzable` verdict. Without the error message listing available columns, the cause took an extra run to find. The `subset` error message ("column 'tissue' not in design metadata") does not list the available columns either.
