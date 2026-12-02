# Review packet B (the analysis' decisions): GSE162392

## Mechanical flags

- none

## Stop reasons

- matrix (refused; claim type: other): The estimand (exercise effect on gene expression) is not identifiable from this series: it is RRBS DNA methylation with no expression data and no gene annotation, and the paper's own endpoint is rDNA CpG methylation on a custom rDNA contig, not gene-level DE. Only per-CpG coverage files exist; building a site-by-sample beta matrix and mapping CpGs to genes would be a new, unvalidated analysis that is not the paper's, and the paper's rDNA test/threshold are unknown without full text.
## Gates

### paper_reconstruction (valid, not_started)

final: {"accessions": ["GSE162392"], "primary_estimand": "Effect of acute resistance exercise (vs no-exercise control biopsies) on rDNA CpG methylation (RRBS, rDNA enhancer/IGS/MYC-associated regions) in human vastus lateralis; paper also measures rDNA transcription and dosage by qPCR/WGS. Not a gene-expression DE analysis. ABSTRACT ONLY - no full text available.", "planned_contrasts": ["post-exercise (30 min, 24 h) vs pre-exercise rDNA CpG methylation in resistance-exercise participants, with non-exercise controls (abstract; contrast definition not verified)"], "paper_threshold": {"metric": "unknown", "cutoff": null, "note": "not stated in abstract"}, "paper_method": "RRBS on a custom genome with rDNA repeat added (GEO data_processing); methylation tests not described in abstract"}

reasoning: Reconstructed from PubMed abstract (PMID 33913170) and GEO series summary only; no full text, so threshold, test and counts are unknown.

### ownership (valid, not_started)

final: {"matrix_file": "E:\\agent\\mwangLab_pdf\\test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID33913170\\prep\\GSE162392_rDNA_contig_methylation_pct.csv", "owned": true, "accession": "GSE162392", "metadata_file": "E:\\agent\\mwangLab_pdf\\data\\GSE162392\\GSE162392_metadata.csv"}

reasoning: GEO series GSE162392 lists Series_pubmed_id 33913170; title matches the paper.

### alignment (valid, not_started)

final: {"method": "exact:_norm_key", "n_aligned": 33, "n_metadata": 33, "coverage": 1.0, "unmatched_matrix_columns": [], "unmatched_metadata_samples": [], "excluded_samples": {}, "derived_columns": {"source": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID33913170\\GSE162392\\aligned\\aligned_metadata.csv", "columns": {}, "output": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID33913170\\GSE162392\\aligned\\design_metadata.csv", "sha256": "3e1ff39f5957cda9e7f3ca088054cbdb64c214bda660ddc17b41cb3b3ccd2a37", "levels": {}}}

reasoning: Deposited files are 33 per-sample Bismark .cov.gz (GSM-prefixed names, 10.9M CpGs each, GenBank contig names incl. U13369.1 rDNA, 1.9 GB tar). No joint matrix is deposited; for evidence only, prep script extracted the rDNA contig (U13369.1) CpG methylation % per sample (columns = GSM ids, exact match to metadata index); this is NOT a genome-wide beta matrix. Metadata: 33 samples = 11 subjects x Pre/30m/24h; conditions Exercise 24 (8 subj) / Sedentary 9 (3 subj).

### matrix (refused, not_started)

final: {"matrix_type": "per-CpG Bismark coverage files (methylated %, counts); no beta matrix", "recommended_method": "none", "profile": {"path": "test\\experiments\\next_batch_run_20261201\\runs_claude\\PMID33913170\\GSE162392\\aligned\\aligned_matrix.csv", "sha256": "5ac620c9eb1bb028cc9e8c77e5a35d1312df5734aa5a1cf31e64032c98f537c3", "n_features": 3176, "n_samples": 33, "annotation_columns_dropped": [], "duplicated_feature_ids": 0, "missing_values": 62146, "negative_values": 0, "negative_fraction": 0.0, "min": 0.0, "max": 100.0, "median": 25.0, "integer_fraction": 0.6425, "candidates": ["linear_normalized (FPKM/TPM/RPKM/intensity) or estimated_counts"], "count_evidence": {"n_complete_features": 386, "non_integer_fraction": 0.3575, "column_sum_min": 9961.202354565174, "column_sum_median": 13515.146090238582, "column_sum_max": 16002.84177930997, "column_sum_cv": 0.116221, "column_sums_equal": false, "column_sums_near_1e6": false, "dispersion": {"window": [0.5, 10.0], "n_genes": 44, "median_var_to_mean": null, "pattern": "not_measured"}, "verdict": "unclear", "reasons": ["non-integer values with count-like spread: estimated counts or normalised values; check provenance"]}}}

reasoning: limma_methylation route needs a beta/M matrix with a stated filter and CpG-to-gene rule; neither is deposited or defined by the paper (abstract only).


## Recorded paper-data discrepancies

[]

## HANDBACK.md (start)

# HANDBACK - PMID 33913170 / GSE162392

**Status: refused at the `matrix` gate** (gates recorded: paper_reconstruction, ownership, alignment, matrix). Route: stopped.

**The comparison with the paper rests on the PubMed abstract and the GEO series description only. No full text was available.** The paper's threshold, test, and DEG/DMR counts are unknown, so there is nothing numeric to compare against.

## What ran
- `inspect` of GSE162392: no expression or beta matrix. The deposit is `GSE162392_RAW.tar` (1.9 GB), 33 per-sample Bismark `.bismark.cov.gz` files (RRBS, about 10.9M CpGs each, GenBank contig names).
- Metadata: 33 samples, 11 subjects x Pre/30m/24h. Conditions: Exercise 24 (8 subjects), Sedentary 9 (3 subjects). Human vastus lateralis, resistance exercise.
- One prep script (`prep/extract_rdna_cpg.py`) extracted the rDNA contig (U13369.1) CpG methylation % per sample into `prep/GSE162392_rDNA_contig_methylation_pct.csv`, about 900-1700 covered CpGs per sample. It is evidence only, not an analysis matrix. It exists because the runner needs a matrix file to record any gate.
- Alignment of that file's columns to metadata: exact, 33/33.

## Why refused
- The requested question is how exercise affects gene expression. This series has no expression data; it is DNA methylation only.
- The paper's own endpoint (abstract) is rDNA CpG methylation on a custom genome with the rDNA repeat added (enhancer, IGS, MYC-associated regions), plus qPCR/WGS for rDNA transcription and dosage. It is not gene-level DE.
- A genome-wide site-by-sample beta matrix with CpG-to-gene mapping would be a new analysis the paper did not do. Its filter and threshold are unknowable from the abstract.
- Not run: `limma_methylation`, any DE, enrichment.
- A rDNA-region methylation contrast (post vs pre, with subject blocking, 8 exercise and 3 sedentary subjects) could be a possible follow-up. It needs the full text for the regions, test and threshold.

## DEG counts vs paper
None computed. Paper threshold: not stated in the abstract.

## Deviations
None executed. The design looks like repeated measures (subject x time, exercise vs sedentary) and was not tested.

## Tool problems
- `tools/case_runner.py` / `tools/native.py:626` (`merge_raw_tar`): a case cannot record any gate, even a refusal at `matrix`, when the series has no matrix file. `raw_tar: true` on a series with only Bismark `.cov.gz` members raises `no_supported_members` and aborts before any gate is written. Workaround: a  ... [188 more characters]
