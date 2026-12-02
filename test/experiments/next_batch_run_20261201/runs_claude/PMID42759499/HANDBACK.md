# HANDBACK PMID42759499 / GSE315652

STATUS: refused (manual_review at ownership: no expression matrix; decision_status recorded as manual_review in case_spec.json)

NOTE: the comparison with the paper rests on the PubMed abstract only (no full text) plus the GEO series description.

## What ran
- inspect GSE315652 (cached data). 28 Clariom S (GPL26140) arrays, female Wistar rats, left/right atrium x intense exercise/sedentary (LA: 8 ex/7 sed; RA: 7 ex/6 sed per source_name counts). Left and right atria come from the same animal (GEO: atrial side "considered a repeated measurement"; pairing key not given as a column).
- Read the PubMed abstract. Planned estimand: intense vs sedentary within each atrium (paper: remodeling more pronounced in female left atrium).
- The case stopped before alignment: the deposit holds only per-sample CEL.gz and sst-rma-gene-full.chp.gz in GSE315652_RAW.tar. There is no series matrix or supplementary expression table, and no repository executor reads CEL/CHP.
- I did not write my own CEL/RMA reader (policy: no hand-written substitute for a missing executor). Unblock by running RMA/CHP-to-matrix extraction with R oligo/affy or Thermo apt, then re-running the limma_array route, with limma on the log2 values and animal as a block.

## DEG counts vs paper
None computed. The abstract gives no DEG counts, threshold or method, so there is nothing to compare. Paper threshold: unknown.

## Deviations
None executed.

## Tool problems
- tools/case_runner.py spec validation requires inputs.matrix or raw_tar: true, so a case with no matrix cannot be declared. With raw_tar: true, execute fails with NativeToolError at tools/native.py:626 (merge_raw_tar, no_supported_members) before any gate is recorded. As a result, 0 records were written and the stop (ownership, manual_review) exists only in case_spec.json.
- tools/native.py merge_raw_tar does not support Affymetrix CEL/CHP members.
