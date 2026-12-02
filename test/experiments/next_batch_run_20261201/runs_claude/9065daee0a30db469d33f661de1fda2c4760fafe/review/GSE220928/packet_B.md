# Review packet B (the analysis' decisions): GSE220928

## Mechanical flags

- **unused_subject_like_column**: {"column": "characteristics_ch1.2.participant number", "n_values": 11, "max_repeat": 6, "named_like_subject": true, "note": "repeated per-sample key not in the model; check whether it is the animal/person"}
- **unused_subject_like_column**: {"column": "subject", "n_values": 11, "max_repeat": 6, "named_like_subject": true, "note": "repeated per-sample key not in the model; check whether it is the animal/person"}

## Stop reasons

- design (refused; claim type: other): Estimand mismatch: the request and paper concern mRNA expression of 58 genes (analysed in GSE220899). GSE220928 is a methylation series the paper only inspects descriptively for 4 genes and delegates to Sexton et al. [22]; a genome-wide CpG test would not reproduce or represent the paper's gene-expression estimand and no paper threshold or counts exist to compare.
## Gates

### paper_reconstruction (valid, not_started)

final: {"accessions": ["GSE220899", "GSE220928"], "primary_estimand": "Main effect of time on 58 hypertrophy-related mRNAs (GSE220899 array). GSE220928 is the EPIC DNA methylation series, used only descriptively for CpGs of MSTN/ACVR2B/FST/SKI", "planned_contrasts": ["mRNA time 3h/6h vs PRE (GSE220899)", "CpG M-value changes from PRE for 4 genes (descriptive, Figs 2-3)"], "paper_threshold": {"metric": "pvalue", "cutoff": 0.01, "source_locator": "S2.4.p1"}, "paper_method": "mRNA: TAC 2x2 repeated-measures ANOVA; methylation: defers to Sexton et al. [22], no threshold or count stated"}

reasoning: S2.3.p3 and S3.2.p2 state that the methylation analysis is in the parent paper and was only interrogated manually for 4 genes; the paper's gene-expression estimand lives in GSE220899.

### ownership (valid, not_started)

final: {"matrix_file": "E:\\agent\\mwangLab_pdf\\data\\GSE220928\\GSE220928_NORMALISED_MASTER_Files_matrix_processed_GEO.csv.gz", "owned": true, "accession": "GSE220928", "metadata_file": "E:\\agent\\mwangLab_pdf\\data\\GSE220928\\GSE220928_metadata.csv"}

reasoning: S2.1.p1 names GSE220928 for DNA methylation. Metadata has 64 samples (11 participants, 30/80 FAIL, Baseline/3h/6h) matching the paper; the processed beta matrix contains matching array IDs.

### alignment (valid, not_started)

final: {"method": "exact:key", "n_aligned": 64, "n_metadata": 64, "coverage": 1.0, "unmatched_matrix_columns": ["205676800095_R07C01", "205676800095_R08C01", "205772280034_R02C01", "205772280034_R03C01", "205772280034_R04C01", "205772280034_R05C01", "205772280034_R06C01", "205772280034_R07C01", "205772280034_R08C01"], "unmatched_metadata_samples": [], "excluded_samples": {}, "derived_columns": {"source": "test\\experiments\\next_batch_run_20261201\\runs_claude\\9065daee0a30db469d33f661de1fda2c4760fafe\\GSE220928\\aligned\\aligned_metadata.csv", "columns": {"bout_raw": {"alias_of": "characteristics_ch1.0.condition"}, "time_raw": {"alias_of": "characteristics_ch1.1.timepoint"}, "subj_raw": {"alias_of": "characteristics_ch1.2.participant number"}, "bout": {"source": "bout_raw", "regex": "^(\\d+) FAIL$", "recode": {"30": "f30", "80": "f80"}}, "time": {"source": "time_raw", "regex": "^(Baseline|3h|6h)$", "recode": {"Baseline": "PRE", "3h": "h3", "6h": "h6"}}, "subject": {"source": "subj_raw", "regex": "^Trained (\\d+)$"}}, "output": "test\\experiments\\next_batch_run_20261201\\runs_claude\\9065daee0a30db469d33f661de1fda2c4760fafe\\GSE220928\\aligned\\design_metadata.csv", "sha256": "23f5323b0867ec93926bac216f4bbc54e2ca8eea5fc132de5bcc51c536a39f8e", "levels": {"bout_raw": {"80 FAIL": 32, "30 FAIL": 32}, "time_raw": {"Baseline": 22, "3h": 22, "6h": 20}, "subj_raw": {"Trained 14": 6, "Trained 10": 6, "Trained 11": 6, "Trained 4": 6, "Trained 5": 6, "Trained 1": 6, "Trained 2": 6, "Trained 1 ... [241 more characters]

reasoning: Array barcodes in metadata title equal beta-matrix columns; the 'Detection Pval' columns are dropped by the column pattern.

### matrix (valid, not_started)

final: {"matrix_type": "beta", "recommended_method": "limma", "profile": {"path": "test\\experiments\\next_batch_run_20261201\\runs_claude\\9065daee0a30db469d33f661de1fda2c4760fafe\\GSE220928\\aligned\\aligned_matrix.csv", "sha256": "0fcf4312fd824f3c8039f016547d5e37dd89f96b9307d65e148644bd12ce7e30", "n_features": 849690, "n_samples": 64, "annotation_columns_dropped": [], "duplicated_feature_ids": 0, "missing_values": 0, "negative_values": 0, "negative_fraction": 0.0, "min": 0.0, "max": 1.0, "median": 0.628654, "integer_fraction": 0.0, "candidates": ["methylation_beta_or_proportion", "log_scale"], "count_evidence": {"n_complete_features": 849690, "non_integer_fraction": 1.0, "column_sum_min": 431923.9243450882, "column_sum_median": 447863.8406590003, "column_sum_max": 478560.52893172315, "column_sum_cv": 0.020919, "column_sums_equal": false, "column_sums_near_1e6": false, "dispersion": {"window": [0.5, 10.0], "n_genes": 507610, "median_var_to_mean": 0.0022, "pattern": "compressed"}, "verdict": "normalized_likely", "reasons": ["non-integer values on a log scale (log-CPM, log intensities)"]}}}

reasoning: Values in [0,1], CpG probe IDs, GEO processed beta matrix (849,690 CpGs).

### design (refused, not_started)

final: {"analysis_type": "refused", "reason": "DNA methylation is not gene expression; the paper defines no methylation contrast, count or threshold", "suitability": {"verdict": "partially_analyzable", "failed": [], "warnings": ["sample_size"], "report": "test\\experiments\\next_batch_run_20261201\\runs_claude\\9065daee0a30db469d33f661de1fda2c4760fafe\\GSE220928\\suitability\\suitability.md", "n_comparisons": 11, "n_analyzable": 11}}

reasoning: S2.3.p3, S3.2.p1-p3, S2.4.p1. The exercise time contrast itself is estimable (paired, 11 subjects) but is a different, undeclared estimand.

## Suitability report lines (sex, confounding, warnings)

- Verdict: **partially_analyzable**; check: sample_size
- | Check | Status | Detail |
- | Sample size | partial | 11/11 comparisons have >= 3 per group; planned names not found: time_h3_vs_PRE, time_h6_vs_PRE |
- | Sex | no_markers | Sex inference failed: none of the sex-marker genes (Ddx3y, Uty, Eif2s3y, Kdm5d, Rps4y1, Xist) were found in the matrix index. The matrix may use IDs that don't map (check organism='Human') or lack sex chromosomes.; per-sex analysis: no (one sex only) |
- | Required data | - | files: CpG x sample beta (or M-value) matrix; sample annotation. fields: sample ID; group / condition; array batch / slide; sex |

## Recorded paper-data discrepancies

[]

## HANDBACK.md (start)

# HANDBACK: PMC10047349 (PMID 36980239), GSE220899 + GSE220928

Status: **refused** (no differential analysis executed for either series).

## What ran
- `case_runner inspect` on both series; `case_runner execute` on a spec with the GSE220928 case. Its records were validated with 0 errors.
- GSE220928 (EPIC methylation, processed beta matrix, 849,690 CpGs x 64 aligned samples): paper_reconstruction, ownership, alignment (exact on a key derived from `title`, 64/64), matrix (beta) and design were recorded. The case **stopped at `design`, `refused`**. The suitability report found 11 analyzable comparisons, so the data do support a time contrast. I refused because the estimand does not match. The paper's gene-expression question is the mRNA time effect on 58 genes, from the Clariom S array in GSE220899. Methylation is only inspected descriptively for 4 genes (S2.3.p3, S3.2). The methods defer to Sexton et al. [22], and the paper gives no CpG threshold or count to compare. A genome-wide CpG limma run would answer a different question.
- GSE220899 (Clariom S mRNA array, the paper's real expression series): **not executed, manual_review at the matrix/ownership gate**. The series deposits only 64 `.CEL.gz` files in `GSE220899_RAW.tar` and no RMA-normalised expression matrix. The repository has no CEL reader or RMA executor, and a hand-written one is not allowed. It needs an external RMA step (R oligo/affy for Clariom S) or the authors' TAC export. The intended design is a 2x2 (bout x time) repeated-measures design with subject blocking (11 men, 64 arrays). I recorded the intended case in `GSE220899_case_not_executable.json`. It is not in `case_spec.json`, because the runner could not take it (see tool problems).

## DEG counts vs the paper
- Paper threshold: p < 0.01 (raw p, TAC two-way repeated-measures ANOVA, S2.4.p1), on the 58-gene candidate list only.
- Paper counts: 15 up and 17 down at 3 h (32 of 58); 8 up and 9 down at 6 h (17 of 58); no bout x time interaction.
- Ours: none. No table was produced, so there are no counts to compare.

## Deviations
- None executed. The refusal was recorded at `design` (GSE220928). GSE220899 could not run, because the matrix is missing.

## Tool problems
- `tools/case_runner.py` / `tools/native.py:626` (`merge_raw_tar`): a series whose `_RAW.tar` holds only CEL files cannot be recorded as a stop. The input schema demands `matrix` or `raw_tar: true`, and `raw_tar: true` raises `NativeToolError` (no_supported_members) before a ... [351 more characters]
