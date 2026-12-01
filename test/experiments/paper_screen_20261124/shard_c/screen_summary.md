# Paper screening summary (263 papers)

| Verdict | Papers |
|---|---:|
| excluded | 253 |
| analyzable | 10 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| no_full_text | 12 |
| off_topic | 41 |
| no_exercise_contrast | 102 |
| no_own_deposit | 31 |
| data_on_request | 1 |
| unsupported_data_type | 60 |
| unsupported_organism | 3 |
| no_processed_matrix | 2 |
| group_too_small | 1 |

1 analyzable papers have their raw counts only inside a _RAW.tar.

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| microarray | 58 |
| rnaseq | 14 |
| methylation | 5 |
| ncrna_array | 4 |
| chromatin | 2 |
| other | 2 |
| rnaseq+ncrna_seq | 1 |
| ncrna_seq | 1 |
| rnaseq+chromatin | 1 |
| genome_variation | 1 |
| microarray+chromatin | 1 |
| microarray+ncrna_array | 1 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| counts | 8 |
| limma | 2 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| sex:all_male | 4 |
| sex:unknown | 6 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
