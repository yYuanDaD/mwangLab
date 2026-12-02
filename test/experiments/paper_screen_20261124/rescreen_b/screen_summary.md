# Paper screening summary (119 papers)

| Verdict | Papers |
|---|---:|
| analyzable | 68 |
| excluded | 33 |
| needs_inspection | 18 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| unsupported_organism | 5 |
| single_group | 17 |
| group_too_small | 11 |

## Why papers need inspection

| Reason | Papers |
|---|---:|
| shared_gse | 17 |
| matrix_decimal_unexplained | 1 |

## Verdicts by source

| Source | Papers | analyzable | needs_inspection |
|---|---:|---:|---:|
| epmc_acc+rescreen | 72 | 41 | 12 |
| geo+rescreen | 13 | 3 | 0 |
| geo_epmc+rescreen | 1 | 1 | 0 |
| pubmed+rescreen | 17 | 11 | 2 |
| semantic_scholar+rescreen | 16 | 12 | 4 |

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| microarray | 90 |
| scrnaseq | 17 |
| methylation | 9 |
| ncrna_array | 9 |
| rnaseq | 5 |
| ncrna_seq | 2 |
| microarray+methylation | 1 |
| chromatin | 1 |
| microarray+chromatin | 1 |
| microarray+ncrna_array | 1 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| limma_array | 58 |
| pseudobulk | 5 |
| limma_methylation | 4 |
| limma_array;limma_methylation | 1 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| female_arms_below_3 | 2 |
| male_arms_below_3 | 2 |
| sex:all_female | 5 |
| sex:all_male | 24 |
| sex:mixed | 12 |
| sex:unknown | 27 |
| small_groups | 4 |
| unlabelled_samples | 6 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
