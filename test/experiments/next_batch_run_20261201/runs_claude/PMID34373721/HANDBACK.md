# HANDBACK — PMID 34373721 (PMC8343800), run label PMID34373721

Treadmill exercise and the miRNA profile of mouse femur. The paper names two series (DA.p1). Both are on a RiboBio miRNA array (GPL22900), 3 vs 3.

## What ran

| Case | Content | Outcome |
|---|---|---|
| GSE179201 | Femur from male BALB/c mice: 8-week treadmill (LS1–3) vs untrained control (LD1–3) | **Completed.** limma `~ grp`, EX vs CON (declared deviation: the paper does not name its test) |
| GSE179199 | MLO-Y4 osteocyte cell line under in vitro cyclic tensile strain vs unloaded | **Refused at `design`.** The data have no exercise contrast. This is a cell-line mechanical-loading experiment, which the paper uses only to filter overlaps (S3.1.5.p1) |

- **Matrix:** neither series deposits a matrix, and the `_RAW.tar` files contain only GenePix `.gpr` files. `prep_soft_matrix.py` builds a probe × GSM matrix from the GEO SOFT sample tables, where VALUE is the submitter's normalized signal (quantile normalization, per `data_processing`). It maps the 1900 probes to unique miRNA names through the platform SPOT_ID. Values run from −1.35 to 16, which is a log2 intensity scale, so limma applies. Output: `GSE179201_soft_matrix.csv` and `GSE179199_soft_matrix.csv`.
- **Threshold:** the paper's rule from S2.1.6.p2 is ">2-fold higher or lower … (P<0.05)". It is applied as raw p < 0.05 and |log2FC| > 1 (`paper_on_deviation_route`). The audit rule is BH FDR < 0.05.
- **Enrichment:** not run. The features are miRNAs, not genes. The paper predicts miRNA targets; it does not do pathway enrichment.
- **Validator:** 15 records, 0 errors.

## DEG counts vs the paper

| Contrast | Ours (P<0.05 & \|log2FC\|>1) | Up / down | Paper | FDR<0.05 (audit) |
|---|---|---|---|---|
| Treadmill vs control femur | 215 | 116 / 99 | 122 | 0 |

**Paper's named miRNAs:**
- **Nine RT-qPCR-validated miRNAs, all up in the paper (S3.1.3.p1).** All nine are up in our result (log2FC +1.3 to +8.2). Six pass the paper's rule:
  - pass: miR-190a-5p, miR-203-5p, miR-5118, miR-449a-5p, miR-433-3p
  - fail on p only: miR-27a-5p (p = 0.068), miR-322-3p (0.073), miR-3103-3p (0.16)
  - fails on p and fold change: miR-361-3p (p = 0.25, log2FC 1.30)
- **Bone/osteocyte overlap set (TAB2).**
  - Up in the paper: miR-5118, 433-3p, 190a-5p and 470-5p. All four are up in our result; 470-5p has p = 0.0515.
  - Down in the paper: miR-3082-5p, 6348, 669m-5p and 32-3p. All four are down in our result; 32-3p has p = 0.12, the other three pass.
- **Direction:** all 14 named miRNAs agree with the paper. 9 of 14 pass the paper's rule.

## Deviations and caveats

1. **Sample size:** GEO has 3 mice per group, but the paper says the last 5 mice per group were used for the array (S2.1.2.p1). The paper's 122 may come from a different n or test.
2. **Test:** the paper's test is unnamed (vendor analysis). limma moderated t is used in its place, with the paper's P/FC rule kept. No miRNA survives FDR 0.05, so the result rests on raw p with 3 vs 3.
3. **Sample titles:** the control titles all read "mice 1 … LD1/LD2/LD3", while the exercise titles read mice 1/2/3. This is treated as a title typo: the GSMs and .gpr files are distinct, and the extract protocol says 3 femurs per group. If the controls were really technical replicates of one mouse, the contrast would be invalid.
4. **Normalization:** the deposited values are labelled quantile-normalized, but the per-sample distributions differ (medians 4.9–7.2). They are used as deposited, without re-normalizing.

## Tool problems

- `tools.case_runner inspect` returns `matrices: []` for both series. The tar contains only GenePix `.gpr` files ("no_supported_members"), and inspect does not offer the GEO SOFT sample tables (`!sample_table_begin`, VALUE column) as a matrix source, even though they are the usable normalized data for non-matrix array series. A one-off prep script was needed (`prep_soft_matrix.py`). Suggest a SOFT-table matrix candidate in inspect.
- Minor: the metadata CSV text is mojibake in places (e.g. "渭蔚" for µε, "掳C" for °C). It looks like a GBK/UTF-8 decode when the SOFT file is parsed into `GSE*_metadata.csv`. It did not affect the analysis.
