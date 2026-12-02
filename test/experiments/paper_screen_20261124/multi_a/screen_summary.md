# Paper screening summary (102 papers)

| Verdict | Papers |
|---|---:|
| excluded | 73 |
| analyzable | 29 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| no_full_text | 1 |
| off_topic | 35 |
| no_exercise_contrast | 21 |
| no_own_deposit | 3 |
| single_group | 9 |
| group_too_small | 4 |

## Verdicts by source

| Source | Papers | analyzable | needs_inspection |
|---|---:|---:|---:|
| geo_all_multi | 77 | 28 | 0 |
| geo_epmc_multi | 25 | 1 | 0 |

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| microarray | 31 |
| methylation | 6 |
| ncrna_seq | 3 |
| ncrna_array | 2 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| limma_array | 24 |
| limma_methylation | 3 |
| counts | 2 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| sex:all_female | 2 |
| sex:all_male | 14 |
| sex:mixed | 2 |
| sex:unknown | 11 |
| small_groups | 1 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
