# Paper screening summary (263 papers)

| Verdict | Papers |
|---|---:|
| excluded | 248 |
| analyzable | 14 |
| needs_inspection | 1 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| no_full_text | 22 |
| off_topic | 14 |
| no_exercise_contrast | 84 |
| no_own_deposit | 61 |
| data_on_request | 1 |
| non_geo_repository | 4 |
| unsupported_data_type | 52 |
| unsupported_organism | 4 |
| no_processed_matrix | 4 |
| single_group | 1 |
| group_too_small | 1 |

## Why papers need inspection

| Reason | Papers |
|---|---:|
| error | 1 |

2 analyzable papers have their raw counts only inside a _RAW.tar.

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| microarray | 50 |
| rnaseq | 27 |
| ncrna_array | 9 |
| scrnaseq | 9 |
| methylation | 5 |
| chromatin | 5 |
| rnaseq+chromatin | 2 |
| rnaseq+microarray | 2 |
| other | 2 |
| scrnaseq+chromatin | 1 |
| microarray+ncrna_array | 1 |
| ncrna_seq | 1 |
| microarray+methylation+ncrna_array | 1 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| counts | 10 |
| limma | 4 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| sex:all_male | 1 |
| sex:mixed | 3 |
| sex:unknown | 10 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
