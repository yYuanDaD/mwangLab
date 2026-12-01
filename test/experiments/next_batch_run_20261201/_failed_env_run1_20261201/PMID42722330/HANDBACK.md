# HANDBACK: PMID42722330 / GSE319401

**Status: failed. Nothing ran.** No data were analyzed and no DEGs were computed.

## What happened
- Following the instructions, I skipped the preflight and went straight to `python -m tools.case_runner inspect GSE319401 --data-root E:/agent/mwangLab_pdf/data`.
- The session's permission settings denied every Python call. I tried four forms and all were refused with "requires approval": `.venv-pdf\Scripts\python.exe ...`, `& "<abs path>\python.exe" ...`, `cmd /c "set PYTHONIOENCODING=utf-8&& ..."`, and plain `python -m tools.case_runner --help`. Setting `$env:PYTHONIOENCODING` and `New-Item` were also refused. Only `git status` was allowed.
- GSE319401 is not in `E:\agent\mwangLab_pdf\data`, so I couldn't read the metadata or the matrix files directly either.
- Without `inspect`, I could only finalize the `paper_reconstruction` gate. The ownership, alignment, matrix, design, covariance, method, threshold and execution gates were not decided. I did not guess them without seeing the data.

## Paper reconstruction (final; see `case_spec.draft.json`)
- **Assay:** whole-heart bulk RNA-seq from OVX female mice 3 weeks after MI. HTSeq counts and Cufflinks FPKM were produced, and DE was run with **DESeq** (v1) (S2.12.p1).
- **Groups (S3.6.p1):** a 2×2 of AAV9-Empty / AAV9-OE miR-21 × sedentary Control / Swim, all with MI.
- **Exercise estimand (primary):** AAV9-Empty+Swim+MI vs AAV9-Empty+Control+MI.
- **Secondary (not exercise):** AAV9-OE miR-21+Swim vs AAV9-Empty+Swim.
- **Paper threshold:** raw p < 0.05 and |log2FC| > 0.5 (S2.12.p1). This is the paper's exact rule, not FDR.
- **Paper results:** the paper gives no DEG count for either contrast. It names 16 genes that go up with swim and down with miR-21 OE: Sox7, Tspan2, Ccna2, Top2a, Mest, Vash1, Cav1, Nrp2, Icam2, Bcl6b, Wif1, Nes, Nos2, Ift122, Igf2, Lrtm1.
- **Scientific verdict so far:** the paper defines a valid exercise contrast (Swim vs sedentary within AAV9-Empty), so there is no reason to refuse on paper grounds. Whether the deposited samples support it (per-group n, counts vs FPKM, batch) is still unchecked.

## DEG counts vs paper
None computed. The paper reports no DEG counts to compare against, only the 16-gene list.

## Planned deviations (not executed)
- Paper method DESeq v1 → DESeq2 as a declared deviation.
- If only FPKM is deposited: limma on log2(FPKM+1), also as a declared deviation.

## Tool / environment problems
1. **Environment:** the permission mode denies every Python invocation, including the case_runner the skill requires. The run cannot proceed until `E:\agent\mwangLab_pdf\.venv-pdf\Scripts\python.exe -m tools.case_runner *` is allowed. The env-var form `$env:PYTHONIOENCODING='utf-8'` is also blocked.
2. **Data:** GSE319401 is not cached under `E:\agent\mwangLab_pdf\data`. `inspect` would download it, but only once Python is allowed.
3. No repository-code problems were observed, because no repository code ran.

## To resume
Allow Python, then:
1. Run `inspect GSE319401`.
2. Fill the pending gates following `_pending_gates_plan` in `case_spec.draft.json`, and rename the file to `case_spec.json`.
3. Run `execute`.
