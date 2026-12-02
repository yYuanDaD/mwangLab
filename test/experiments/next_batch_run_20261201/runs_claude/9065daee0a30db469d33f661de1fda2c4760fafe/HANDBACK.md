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
- `tools/case_runner.py` / `tools/native.py:626` (`merge_raw_tar`): a series whose `_RAW.tar` holds only CEL files cannot be recorded as a stop. The input schema demands `matrix` or `raw_tar: true`, and `raw_tar: true` raises `NativeToolError` (no_supported_members) before any gate is written. The whole case is lost, with no `manual_review` record. A stop at ownership or matrix should be allowed without a matrix.
- `inspect` on GSE220928 took about 8 minutes, parsing two 230–390 MB CSV.gz files. A start-up message would help.
- The `-Raw | ConvertFrom-Json` round-trip of the spec is a shell workaround, not a tool bug.

## Review follow-up (fix round)
- Reworded the GSE220928 stop reason: the primary estimand is mRNA (GSE220899, not executable). The methylation comparison is descriptive for 4 genes (MSTN, ACVR2B, FST, SKI), PRE vs 3 h/6 h per bout, and its threshold is not stated (defers to Sexton et al. [22]).
- Recorded the paper's CpG numbers in `paper_reconstruction.final.paper_results`: MSTN 24 CpGs, none hypermethylated; ACVR2B 14 CpGs, several hypermethylated at 3 h (no count); FST 18 CpGs, 16 (30 Fail) and 17 (80 Fail) unaltered; SKI 160 CpGs, 77 (30 Fail) and 67 (80 Fail) paradoxically methylated at 3 h.
- Optional sensitivity run (limma on M-values, subject blocking, 4-gene CpGs): **not done**. There is no CpG-to-gene annotation (EPIC manifest) in the environment to restrict the CpGs, and the paper gives no threshold to compare against.
- `execute` re-run: validator 0 errors, GSE220928 still `stopped:design`.
