# HANDBACK: PMID 42989977 / GSE335793

Paper: *Acute sprint exercise transcriptome in adipose tissue of healthy adults: Associations with growth hormone* (PMC13740967).
Design: subcutaneous abdominal adipose tissue, Affymetrix Human Gene 2.1 ST (GPL17692). 18 subjects with a biopsy before and 2 h after exercise: SIT (3×30-s all-out sprints, n=12, 6F/6M) and CON (unloaded cycling, n=6, 3F/3M). 36 arrays.

## What ran

- **Matrix.** GEO has no series or supplementary matrix, only CEL files in `_RAW.tar`. The family SOFT does hold each sample's processed table (`#VALUE = log2, SST-RMA signal`, from TAC), which is the paper's own processing (S2.5.p2). `prep_soft_matrix.py` (in this folder) built `data/GSE335793/GSE335793_sst_rma_from_soft.csv`: 48,225 transcript clusters × 36 samples, values 0.71–13.46, no NaN. Samples were matched exactly by GSM ID (36/36).
- **Spec.** `case_spec.json` has two cases because the paper uses different FDR cut-offs.
  - **`GSE335793_by_arm`** (paper threshold BH adj p < 0.1, from S3.4.p1; audit adj p < 0.3, which is Table 2's CON list):
    - SIT post vs pre: limma on each subject's post−pre log2 difference (`paired_change`, `~1`), n=12. Primary.
    - CON post vs pre: the same model, n=6.
    - Interaction (SIT change vs CON change): `~ C(arm)` on the differences, n=18.
    - Sensitivity: unpaired limma, post vs pre, SIT only.
  - **`GSE335793_pooled`** (paper threshold adj p < 0.05, from S3.4.p3 and the Table 3 note):
    - All 18 subjects, paired post−pre, `~1`.
    - Sensitivity: unpaired limma.
- No fold-change cut-off, because the paper uses none. No enrichment: the paper used IPA upstream analysis, which has no equivalent here, and the request did not ask for pathways.
- The decision-contract validator reported 24 records and 0 errors. Both cases finished with status `paper_aligned`.

## DEG counts vs paper

| Contrast | Threshold (paper) | Ours (paired) | Ours (unpaired sens.) | Paper |
|---|---|---|---|---|
| SIT post vs pre | adj p < 0.1 | **46** (19 up / 27 down) | 17 | **34** (13 up / 21 down) |
| CON post vs pre | adj p < 0.1 | **0** (1 at adj p < 0.3) | – | **0** (15 listed at adj p < 0.3) |
| time × load interaction | not stated; adj p < 0.1 applied | **0** | – | **15** (robust limma) |
| Pooled SIT+CON post vs pre | adj p < 0.05 | **146** (62 up / 84 down) | 54 | **74** (30 up / 44 down) |

How the paper's own tables compare with ours:
- **Fold changes match almost exactly.** Examples: PER1 log2FC −1.105 vs paper FC −2.15 (log2 −1.10); MIR604 1.533 vs FC 2.89 (log2 1.53).
- **Direction agrees for every listed gene:** 34/34 in Table 2 (SIT) and 74/74 in Table 3 (pooled).
- **How many of the paper's DEGs we recover:**

  | Analysis | Paper DEGs in our DEG set |
  |---|---|
  | SIT, paired | 21/34 |
  | SIT, unpaired | 12/34 |
  | Pooled, paired | 59/74 |
  | Pooled, unpaired | 35/74 |

- **Likely cause of the count gap:** the paper's model is between our paired and unpaired fits, or it used a different set of features for the BH correction. TAC's default analysis and filtering are not stated, so this was not resolved.
- **CON agrees with the paper:** no DEG at adj p < 0.1. DDIT4, SMAD7 and PER1 have adj p 0.21–0.32 here, against the paper's 0.10–0.26.
- **The interaction is not reproduced.** We find 0 genes against the paper's 15. The paper used robust regression in limma, which the executor cannot do, and its interaction threshold is not stated.

## Deviations

1. The matrix came from the SOFT VALUE tables, not from re-running RMA on the CEL files. It is the same SST-RMA processing as the paper.
2. The paper does not say whether its limma model was paired. Paired post−pre differences were used, which suits each subject having a pre and post biopsy. Unpaired fits were added as sensitivity runs.
3. The interaction was fitted with ordinary limma eBayes, not robust regression (paper S2.5.p3). This is a declared deviation.
4. Sex is not in the model, matching the paper. It is balanced within each arm and cancels out in the within-subject differences.
5. **Interpretation caveat.** SIT post-vs-pre and the pooled contrast both include time-of-day and repeat-biopsy effects; the paper attributes the drop in clock genes (PER1, NR1D1, CIART) to diurnal rhythm (S4.2.p1). Only the interaction isolates the effect of sprint load, and it found nothing.
6. The GH-regression analyses (S3.6) were not run. They need serum GH values per subject, which are not in GEO.

## Tool problems

1. **`tools/suitability.py:411-419`: spurious `not_analyzable` in the pooled case.** Covariate candidates that break rank are dropped one at a time. Here two candidates, `arm` and `sex`, are both constant within subject and therefore aliased with the `subject` block. Dropping either one alone still leaves the design rank-deficient, so neither is dropped and the covariance check fails. Candidates constant within the blocking unit should be classed as between-subjects, as factors are at lines 404-408, or dropped together. Workaround used: empty `covariate_candidates` in the pooled case.
2. **`tools.case_runner inspect` finds no matrix** when the processed values exist only as sample tables in the family SOFT, which is common for Affymetrix CEL-only series. Its note says only `merge_raw_tar: no_supported_members`. A one-off prep script was needed. A SOFT VALUE-table extractor in inspect would cover this case.
3. **`tools/multigroup_tools.py:125` (`_fit_contrasts`, `paired_change` path): misleading `AveExpr` column.** In the `paired_change` result tables, `AveExpr` is the mean of the differences, so it equals log2FoldChange, not average expression. The case runner's gene check prints it as if it were average expression. This is cosmetic, but it could mislead any downstream filter on `AveExpr`.
4. **Sex check returns `no_markers`.** The features are probeset IDs, and the hint lists mouse marker symbols (`Ddx3y`, `Xist` …) even with organism Human. No probe-to-gene mapping is attempted for arrays, so sex labels could not be verified against the data.
