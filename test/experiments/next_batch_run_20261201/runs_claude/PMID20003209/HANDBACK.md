# HANDBACK — PMID20003209 / GSE18801

Paper: Galindo et al. 2009, *Transcriptional profile of isoproterenol-induced cardiomyopathy and comparison to exercise-induced cardiac hypertrophy and human cardiac failure* (PMC2799380).
Status: **finished**, route `declared_deviation`. The contract validator reported 0 errors in 10 records.

## What ran
- `inspect GSE18801`: GEO has no series-matrix or processed supplementary file. The only files are `GSE18801_RAW.tar` (9 Affymetrix CEL files) and the family SOFT file.
- `prep_soft_matrix.py`: builds a 45,101 probe × 9 GSM matrix (`GSE18801_soft_values.csv`) from the SOFT per-sample `VALUE` columns. These hold "RMA normalized signal, median centered (median=0)": every probe's median across the 9 arrays is exactly 0. Per-probe centring is a row shift, so group log2 differences and variances are unchanged.
- `case_runner execute case_spec.json`:
  - alignment: exact match on GSM, 9/9 samples; `grp` taken from the title (SED 3 / ISO 3 / SWIM 3); suitability verdict `analyzable`.
  - model: one limma model `~ 0 + grp` on all 9 arrays.
  - contrasts: SWIM vs SED (primary, the exercise estimand: 8 weeks of swimming, twice daily) and ISO vs SED (secondary, the paper's pathological comparator).
  - enrichment: not run. Features are probe IDs, and the paper's pathway results come from IPA.
- `audit_consistency_and_genes.py` is a post-hoc audit, not part of the decision record. It applies the paper's replicate-consistency filter, runs a per-pair Student's t test with BH, and looks up the paper's named genes using GPL1261 symbols. Output: `audit_consistency_and_genes.json`.

## Threshold
The paper's rule (S5.3.p1, S2.2.p1) is fold change ≥ 1.5 and BH-adjusted p ≤ 0.05, both inclusive. We applied it as padj ≤ 0.05 and |log2FC| ≥ 0.5849625 (`paper_on_deviation_route`). The audit rule is padj ≤ 0.05 alone.

The paper adds a filter we did not apply in the main run: all 9 control-vs-treated replicate pairs must show FC ≥ 1.5, and that change must be ≥ 50% greater than any within-group replicate FC.

## DEG counts (probe sets) vs paper
| Contrast | Paper | Ours: limma, paper threshold | Student t + BH, paper threshold (audit) | limma + consistency filter (audit) |
|---|---|---|---|---|
| SWIM vs SED | 2,670 (936↑ / 1,598↓ genes) | 7,567 (3,101↑ / 4,466↓) | 5,094 (1,933↑ / 3,161↓) | 664 (304↑ / 360↓) |
| ISO vs SED | 940 (634↑ / 231↓ genes) | 2,688 (1,703↑ / 985↓) | 403 (311↑ / 92↓) | 291 (224↑ / 67↓) |

- **Direction:** the up/down balance matches the paper. Exercise gives mostly down-regulated genes and ISO mostly up-regulated.
- **Counts:** our numbers sit above or below the paper's depending on whether the consistency filter is applied. My reading of that filter is evidently stricter than GeneSifter's implementation. The paper's counts cannot be reproduced exactly without GeneSifter.

## Named genes (paper Table 1 / Table 4)
The array fold changes match closely, often to the first decimal.

- **SWIM vs SED:** all listed genes are called with the paper's sign.

  | Gene | Ours | Paper |
  |---|---|---|
  | Acta2 | −3.22 | −3.2 |
  | Timp4 | 3.62 | 3.6 |
  | Loxl1 | −2.6 | −2.6 |
  | Sorbs1 | 11.24 | 11.3 |
  | Itga7 | −2.81 | −2.8 |
  | Nfia | 1.93 | 1.9 |
  | Lmo7 | 1.84 | 1.8 |
  | Ap2s1 | −1.98 | −2 |
  | Aplp2 | −1.71 | −1.7 |
  | Col3a1 | −3.12 / −2.78 | down 1.6 / 3.1 |

  - Also called with the paper's direction: Cd74 down, Timp3 up (Table 4), Dbp down in mice (S2.3.p3).
  - SOCS3, Mmp3, Ppargc1b, Adrb1 and Adamtsl2 are not significant, as the paper reports (ND).
- **ISO vs SED:**

  | Gene | Ours | Paper |
  |---|---|---|
  | Acta2 | −3.68 | −3.7 |
  | Mmp3 | 5.97 | 6.0 |
  | Ppargc1b | −2.81 | −2.8 |
  | Timp4 | 5.47 | 5.4 |
  | Adamtsl2 | 2.02 | 2.0 |
  | Socs3 | 6.14 / 8.13 | 5.9 |
  | Lox | 10.17 / 4.92 | 7.5 |

  - Adrb1 is −1.70 but padj = 0.060, so it is not called. This is the only named gene that misses.

## Deviations
1. **Test:** limma moderated t in one 3-group model (pooled variance) instead of GeneSifter's per-pair Student's t test. The paper's route is blocked because no executor reproduces GeneSifter.
2. **Consistency filter:** the replicate-consistency filter is not applied in the recorded result. It appears only as a post-hoc audit, under my interpretation of S5.3.p1.
3. **Input matrix:** the deposited median-centred RMA values were used instead of RMA re-run from CEL files, because R `affy`/`mouse4302cdf` are not installed. Contrasts are unaffected; absolute intensity is unavailable.

## Caveats (also recorded in the study gate)
- n = 3 per group.
- The swim arm (8 weeks) and ISO arm (10 days) differ in duration and age, and the timing of the controls is not stated.
- CEL file names inside the tar (WT_A/B/E for controls, CTR_726/728/730 for ISO, SND_1–3 for swim) do not clearly match the GEO group labels. The GEO characteristics and titles were used, and the named-gene agreement supports that mapping.

## Tool problems
- `tools/case_runner.py:366` (`inspect_series`) together with `tools/geo_tar.py:189`: for an Affymetrix series with only CEL files, inspect reports `matrices: []` and `no_supported_members`.
  - There is no route that builds a matrix from the SOFT sample tables or the series matrix (the series matrix is not downloaded).
  - There is no CEL → RMA route.
  - A one-off prep script (`prep_soft_matrix.py`) was needed. Microarray "limma_array" cases will hit this often.
- `GSE18801/aligned/aligned_metadata.csv` does not carry the derived `grp` column; it is only in `design_metadata.csv`. This is minor, but post-hoc scripts that read `aligned_metadata.csv` fail.
- Enrichment cannot run on Affymetrix probe IDs from the case-spec route because there is no probe→symbol collapse option there (only `native.collapse_to_genes` on the scripted route). Enrichment was therefore omitted.
