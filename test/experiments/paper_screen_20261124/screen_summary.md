# Paper screening summary (263 papers)

| Verdict | Papers |
|---|---:|
| excluded | 224 |
| analyzable | 33 |
| needs_inspection | 6 |

## Why papers were excluded (first failing layer)

| Reason | Papers |
|---|---:|
| no_full_text | 14 |
| off_topic | 27 |
| no_exercise_contrast | 37 |
| no_own_deposit | 95 |
| non_geo_repository | 3 |
| unsupported_data_type | 41 |
| unsupported_organism | 1 |
| no_processed_matrix | 1 |
| single_group | 4 |
| group_too_small | 1 |

## Why papers need inspection

| Reason | Papers |
|---|---:|
| shared_gse | 4 |
| matrix_raw_tar | 1 |
| matrix_unlabelled_matrix | 1 |

3 analyzable papers have their raw counts only inside a _RAW.tar.

## Verdicts by source

| Source | Papers | analyzable | needs_inspection |
|---|---:|---:|---:|
| epmc_acc | 194 | 10 | 3 |
| geo_all | 16 | 9 | 0 |
| geo_epmc | 53 | 14 | 3 |

## Data types of the papers' own GEO series

| Data type | Papers |
|---|---:|
| rnaseq | 64 |
| microarray | 52 |
| scrnaseq | 17 |
| methylation | 7 |
| ncrna_seq | 5 |
| ncrna_array | 4 |
| other | 3 |
| chromatin | 3 |
| proteomics | 1 |
| scrnaseq+chromatin | 1 |
| rnaseq+ncrna_seq | 1 |
| methylation+ncrna_seq | 1 |
| microarray+ncrna_array | 1 |

## Analysable papers by route

| Route | Papers |
|---|---:|
| counts | 25 |
| limma | 8 |

## Checks for the analysable papers

| Flag | Papers |
|---|---:|
| female_arms_below_3 | 2 |
| sex:all_male | 2 |
| sex:mixed | 8 |
| sex:unknown | 23 |
| small_groups | 2 |

## What each data type needs

| Data type | Needed |
|---|---|
| bulk RNA-seq, counts (DESeq2/edgeR/limma-voom) | genes x samples raw count matrix, or one count table per sample (featureCounts/HTSeq/STAR, RSEM expected_count, salmon NumReads); sample groups; sex per sample or X/Y genes in the matrix |
| bulk RNA-seq, TPM/FPKM/log (limma) | genes x samples TPM/FPKM/CPM or log matrix; sample groups; sex per sample or X/Y genes in the matrix |
| microarray (not routed) | normalised log expression matrix (series matrix or CEL files) with the platform annotation; sample groups; sex |
| single-cell (not routed) | raw UMI counts per cell with a cell-to-sample map, for pseudobulk; sample groups; sex |
| methylation (not routed) | beta or M values per CpG; sample groups; sex |
