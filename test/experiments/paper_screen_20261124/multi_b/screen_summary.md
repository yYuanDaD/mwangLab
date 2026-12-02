# Paper screening summary (102 papers)

| Verdict | Papers |
|---|---:|
| excluded | 72 |
| analyzable | 30 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| no_full_text | 5 |
| off_topic | 30 |
| no_exercise_contrast | 25 |
| no_own_deposit | 4 |
| single_group | 6 |
| group_too_small | 2 |

## Verdicts by source

| Source | Papers | analyzable | needs_inspection |
|---|---:|---:|---:|
| geo_all_multi | 76 | 27 | 0 |
| geo_epmc_multi | 26 | 3 | 0 |

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| microarray | 28 |
| ncrna_seq | 4 |
| ncrna_array | 4 |
| methylation | 3 |
| not_public | 1 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| limma_array | 25 |
| limma_methylation | 2 |
| limma_array;limma_methylation | 1 |
| counts | 1 |
| limma;counts | 1 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| female_arms_below_3 | 1 |
| male_arms_below_3 | 1 |
| sex:all_female | 4 |
| sex:all_male | 9 |
| sex:mixed | 3 |
| sex:unknown | 14 |
| small_groups | 1 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
