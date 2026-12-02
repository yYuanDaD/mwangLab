# Paper screening summary (120 papers)

| Verdict | Papers |
|---|---:|
| analyzable | 75 |
| excluded | 36 |
| needs_inspection | 9 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| off_topic | 1 |
| unsupported_organism | 9 |
| single_group | 12 |
| group_too_small | 14 |

## Why papers need inspection

| Reason | Papers |
|---|---:|
| shared_gse | 9 |

## Verdicts by source

| Source | Papers | analyzable | needs_inspection |
|---|---:|---:|---:|
| epmc_acc+rescreen | 71 | 46 | 5 |
| geo+rescreen | 15 | 8 | 0 |
| geo_epmc+rescreen | 1 | 0 | 0 |
| pubmed+rescreen | 16 | 11 | 1 |
| semantic_scholar+rescreen | 17 | 10 | 3 |

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| microarray | 75 |
| scrnaseq | 23 |
| methylation | 13 |
| ncrna_array | 9 |
| ncrna_seq | 8 |
| rnaseq | 5 |
| microarray+ncrna_array | 2 |
| methylation+ncrna_seq | 1 |
| microarray+methylation+ncrna_array | 1 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| limma_array | 49 |
| pseudobulk | 10 |
| limma_methylation | 7 |
| limma_array;limma_methylation | 2 |
| limma_array;counts | 2 |
| counts | 2 |
| limma_array;pseudobulk | 1 |
| limma | 1 |
| limma_methylation;counts | 1 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| female_arms_below_3 | 4 |
| male_arms_below_3 | 1 |
| sex:all_female | 8 |
| sex:all_male | 22 |
| sex:mixed | 13 |
| sex:unknown | 32 |
| small_groups | 7 |
| unlabelled_samples | 2 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
