# HANDBACK PMID20176680 / GSE13623

**The comparison with the paper rests on the PubMed abstract and the GEO series description only. No full text was available.**

## What ran
- GSE13623 has no matrix file. I built the matrix from the 44 per-sample VALUE tables in `GSE13623_family.soft.gz` (`prep/build_matrix.py`): 231 spots (GPL1935 cDNA filter array, 32P) × 44 samples.
- Then I took log2(VALUE) and median-centred each sample (`prep/log2_median_center.py`) and mapped spots to GENE_NAME (all unique).
- Case spec route: one limma joint model on all 44 samples (`~ 0 + cell + subject`, `tools.joint_contrasts:run_joint_limma`). `cell` is state × time.
- Contrasts: 1 h, 8 h and 24 h vs the same subject's pre-exercise biopsy, within the untrained and the trained state (6 contrasts). Subject is a blocking term. Titles encode subject, time and state; 1 = untrained, 2 = trained.
- The run validated with 0 contract errors. Route: exploratory. The suitability verdict was analyzable.

## DEG counts (padj < 0.05, no fold-change cutoff, workflow_default)
| contrast | DEGs (up/down) |
|---|---|
| untrained 1h vs pre | 0 |
| untrained 8h vs pre | 0 |
| untrained 24h vs pre | 55 (18/37) |
| trained 1h vs pre | 0 |
| trained 8h vs pre | 2 (1/1) |
| trained 24h vs pre | 4 (2/2) |

Paper counts and threshold: the abstract states neither, so no count comparison is possible. The threshold is therefore `workflow_default`.

## Deviations
- The paper's main result is the difference between hypoxia and normoxia. GSE13623 holds only the 4000 m hypoxia arm, so the oxygenation contrast could not be tested (recorded as a discrepancy, not_executable). Only the exercise time course within hypoxia was analysed.
- The paper's method is unknown (abstract only). The normalization is my choice: median centring of log2 intensities, with no background subtraction. VALUE is background-relative signal, and all values were > 0.
- Only 231 genes, so the global FDR is computed over a tiny gene universe. n is 5–6 subjects per state; Ho996 has the untrained state only (4 samples).
- Subject blocking also absorbs the labelling batch: Ho981 and Ho982 were RT-labelled and the others 32P. Ho996 sample 24h-1 (GSM343256) used the RT label.
- I did not run enrichment (a 231-gene array, and the paper gives no pathway rule to reproduce).

## Tool problems
- `case_runner inspect` found no matrix because the series has no supplementary file. It does not read the SOFT sample tables, so a prep script was needed.
- The summary `n_deg` is 0 and `headline_table` is the first contrast (untrained 1h). That is not representative of the other tables. Treat the per-table counts above as the result.
- I did not look up file:line for either problem.
