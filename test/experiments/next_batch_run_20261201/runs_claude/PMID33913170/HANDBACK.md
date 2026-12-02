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
- `tools/case_runner.py` / `tools/native.py:626` (`merge_raw_tar`): a case cannot record any gate, even a refusal at `matrix`, when the series has no matrix file. `raw_tar: true` on a series with only Bismark `.cov.gz` members raises `no_supported_members` and aborts before any gate is written. Workaround: a hand-made evidence matrix via `prep_scripts`.
- The skill's matrix route has no site-level import for Bismark `.cov.gz` files, so RRBS deposits cannot reach the `limma_methylation` route.

## Review follow-up (round 2)
- Applied: stop_reason restated in the spec and `execute` rerun (validator errors: none). It now reads: series is RRBS methylation; the paper endpoint (abstract only) is rDNA region methylation with test, regions and threshold unknown without full text; the subject key would be the title number (pre1/t30m1/t24h1 = subject 1), pairing not tested.
- Not done (optional item): the labelled sensitivity run (post vs pre, subject blocking, limma_methylation on M values). The case is stopped at `matrix`, and the later gates (design, covariance, method, execution) would have to be recorded for a non-paper analysis on an rDNA-contig evidence matrix of 900-1700 CpGs per sample. That matrix is not a validated analysis input. It stays a follow-up once the full text gives regions and test.
- The comparison with the paper still rests on the abstract only.
