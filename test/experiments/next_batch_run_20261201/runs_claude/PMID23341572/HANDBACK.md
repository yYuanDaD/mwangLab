# HANDBACK PMID23341572 (GSE43471, limma_array)

STATUS: finished (route: declared_deviation). Validator: 0 errors.

## What ran
- Paper-defined estimand: within-woman baseline-to-6-month change, each arm vs usual-lifestyle control (S3.2.p1, limma, BH). Exercise-only vs control is the exercise contrast (primary); diet and diet+exercise vs control run as secondary.
- Matrix: GSE43471_non_normalized.txt.gz is linear AVG_Signal (not quantile-normalized, array medians 56-96). Prep script `prep/prep_quantile.py` quantile-normalizes and log2-transforms (paper S2.3.3: bgsub + quantile). Probe level (ILMN IDs), 48,803 probes.
- Alignment: matrix columns are array IDs; key derived from the end of `description` (exact match, 96/96). Technical replicate 2 rows (GSM1063277/78) excluded. 47 participants x pre/post.
- Model: `tools.multigroup_tools:run_multigroup_analysis`, paired_change, `~ C(grp)` on per-subject post-pre, ref = control.
- Enrichment: not run (probe IDs; paper's gene-set analysis was candidate-set GSEA only, not reproducible from probe-level output).

## DEG counts vs paper
Threshold: BH padj < 0.05 (paper S2.3.6.p1, source paper); audit rule: nominal p < 0.05.

| contrast | ours (padj<0.05) | nominal p<0.05 | paper |
|---|---|---|---|
| exercise vs control | 0 | 2275 | 0 (none, even unadjusted) |
| diet vs control | 0 | 3280 | 0 adjusted (9 genes nominal) |
| diet+exercise vs control | 0 | 3870 | 0 adjusted (5 genes nominal) |

Nominal counts are ~4.7-7.9% of 48,803 probes (5% expected by chance), so the nominal count is not a finding. The exercise result agrees with the paper: no detectable change.

## Deviations
- 47 GEO participants vs the paper's 45 (2 high-estradiol women removed; not identifiable in GEO). Control n=8 vs 7, diet n=9 vs 8.
- BH over all probes instead of 82 candidate genes (paper's discovery analysis was by weight-change category, which needs weight data that is not in GEO).
- Technical replicates: kept rep1, dropped rep2 (paper silent).
- Probe level; no collapse to genes.
- Paper gene lookups (HSD17B1, LEP, ESR1...) came back null because the table has ILMN probe IDs, not symbols.

## Tool problems
- case_runner has no quantile normalization transform; needed a prep script (`tools/case_runner.py:52` Transform list).
- `paper_counts` / `paper_genes` keys must be `<execution>/<contrast>` (`paired/ex_vs_ctrl`); first run silently gave `ours: null` with the bare names.
- Gene lookup (`paper_gene_check`) cannot map Illumina probe IDs to symbols; no collapse option in the case-spec route for arrays.
- inspect: GEO matrix file starts with a `# GEOarchive matrix file.` comment line, so inspect parsed the header as 1 column (feature_examples dumped whole rows) and `alignment_keys` was empty; also the series reports 4 columns per sample.
- Execute printed `audit_n` per contrast but 0-DEG studies give no sanity warning about nominal counts near 5%.
