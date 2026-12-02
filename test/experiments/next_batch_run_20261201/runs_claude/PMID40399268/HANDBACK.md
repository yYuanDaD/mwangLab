# HANDBACK PMID40399268 (GSE28422, limma_array)

STATUS: finished (route declared_deviation; decision valid, execution completed, validator 0 errors)

## What ran
- Paper (PMC12095553, S4.1.p1): GEOquery + limma, pre vs post exercise within age groups; threshold p-value < 0.05 and |log2FC| > 1.5 (raw p). No DEG counts reported.
- No expression matrix was cached (RAW.tar holds CEL files). prep/build_matrix.py rebuilt a matrix from the 110 per-sample MAS5 VALUE tables in GSE28422_family.soft.gz (54675 probes), collapsed to 22880 gene symbols (highest mean probe per symbol).
- Tp = T1..T4 from title (T1 untrained pre, T2 untrained 4h post, T3 trained pre, T4 trained 4h post), strata = age. limma on log2(x+1), via tools.joint_contrasts:run_joint_limma, 6 planned contrasts. Suitability: analyzable, 12/12 comparisons.
- Threshold applied = paper (raw p < 0.05, |log2FC| > 1.5); audit = BH padj < 0.05, no effect cutoff.

## DEG counts (paper rule; audit padj<0.05 in brackets)
| contrast | n (up/down) | audit |
|---|---|---|
| Young T2 vs T1 | 131 (69/62) | 2071 |
| Young T3 vs T1 | 25 (18/7) | 5 |
| Young T4 vs T3 | 58 (28/30) | 665 |
| Old T2 vs T1 | 58 (34/24) | 293 |
| Old T3 vs T1 | 49 (38/11) | 82 |
| Old T4 vs T3 | 67 (23/44) | 223 |

Paper counts: none stated, so no count comparison is possible.
CLCF1 (paper: nominal p 0.0278/0.0453/0.0223 across groups, up in old after training): old T4 vs T3 log2FC 0.53 p 0.022 (up, p matches the paper's 0.0223 closely); old T2 vs T1 0.45 p 0.055; old T3 vs T1 0.29 p 0.20; young T2 vs T1 0.71 p 0.0006 and T4 vs T3 0.74 p 0.0004. CLCF1 does not pass |log2FC| > 1.5 in any contrast, so under the stated rule it is not a DEG; the paper's quoted p-values only match without the fold-change cutoff. Not recorded in case caveats beyond the study note.

## Deviations
- Which pre/post pairs make the paper's DEG groups (yBase/y1st/yFinal) is not stated; all 6 within-age exercise contrasts were run, none claimed as the exact paper contrast.
- Unpaired model: pre/post array titles carry different subject IDs, pairing unverifiable; sex not modelled (balanced).
- Matrix rebuilt from SOFT with max-mean probe collapse (paper: GEOquery series matrix pipeline); log2(x+1) instead of plain log2.
- Per-sex exploratory splits and enrichment not run.

## Tool problems
- `inspect` finds no matrix when only SOFT sample tables / CEL tar exist (notes: merge_raw_tar no_supported_members); a series-matrix/SOFT fallback would be needed (I used a prep script).
- Spec `paper_genes` lookups did not produce a `comparison` block (summary "comparison": {} when paper_counts is empty), so gene lookups had to be done by hand from DEG_results_*.csv.
