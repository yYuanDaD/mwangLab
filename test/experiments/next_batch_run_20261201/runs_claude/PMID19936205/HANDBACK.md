# HANDBACK — PMID19936205 / GSE17620

Status: **finished** (case `completed`, decision `valid`, route `declared_deviation`; contract validator: 10 records, 0 errors).

## What ran
- `inspect` on GSE17620. No deposited series matrix; `_RAW.tar` holds 14 Affymetrix CEL files only (not mergeable).
- `prep_soft_matrix.py` built a probe × sample matrix (22690 × 14, no NaN, range 1.22–13.84 = log2 scale) from the GSM `VALUE` columns in `GSE17620_family.soft.gz` (AGCC/MAS5 global-scaled signal, target 500). Output: `GSE17620_soft_signal.csv`.
- Case spec `case_spec.json` → `tools.case_runner execute`. Alignment was an exact match on GSM ids (14/14). Derived columns: `stim` (ctrl/stim), `geno` (WT/KO) and `subject` (the mouse number in the title; WT m1, m3, m7 and KO m2, m4, m5, m8). Each mouse gives one stimulated and one contralateral TA.
- One limma model with mouse blocking on all 14 arrays: `~ 0 + C(subject) + sWT + sKO`. `sWT` and `sKO` are genotype-specific stimulation indicators. Contrasts:
  - WT stimulation (primary)
  - KO stimulation
  - pooled stimulation (mean of the two)
  - KO − WT stimulation response (the paper's p38γ question)
- Suitability verdict: analyzable (5/5 comparisons). No enrichment was run: the IDs are probe sets, and the request is DE only.

## DEG counts vs paper
The paper's threshold is a **≥2-fold change only, with no statistical test** (S2.4.p3, FIG4; clustering plus "zero transformation"). It cannot be expressed as a statistical rule, so the applied rule is the workflow default, BH FDR < 0.05. The audit rule is FDR < 0.05 and |log2FC| ≥ 1.

| Contrast (probe sets) | FDR<0.05 (up/down) | audit FDR<0.05 & \|log2FC\|≥1 | Paper |
|---|---|---|---|
| stim vs ctrl, WT (primary) | 609 (341/268) | 85 (74 up) | — |
| stim vs ctrl, KO | 283 (214/69) | 60 (58 up) | — |
| stim vs ctrl, pooled | 1764 (872/892) | 76 (71 up) | 241 probe sets in a stim-up cluster (FIG4B, Table S1); 932 genes with ≥2-fold variation |
| KO − WT stim response | 0 (min FDR 0.73) | 0 | 601 genes ≥2-fold different between WT and MKO (S2.4.p3) |

The counts are not comparable, because the paper's numbers come from fold-change filtering and clustering without statistics. Gene-level direction does agree with the paper:
- Stimulation induces Ppargc1a in WT (+1.42 log2FC, FDR 0.014). The KO induction is weaker (+0.67, FDR 0.09).
- Vegfa, Nr4a3, Rcan1 (Dscr1), Atf3 and Fos are up in both genotypes.
- In the KO − WT response contrast, every paper "attenuated in MKO" gene has a negative sign: Ppargc1a −0.63, Chrng, Fgf4, Myh3, Myl3, Camkk2 (p = 0.007), Myog, Ppara (p = 0.01), Acsl1, Bdh1. None survive FDR.
- Most "enhanced in MKO" genes have a positive sign (Ankrd1, Hspa1a, Socs3, Junb, Myh7). Fos is the exception (−0.56, not significant).
- The paper reports that Rcan1/Dscr1 is unaffected by the KO. Here it is induced similarly in both genotypes, which agrees.
- With 3 vs 4 mice, the interaction has no FDR-level power. The paper's 601-gene set is not supported statistically.

## Deviations
1. **Normalization.** The paper's Results say RMA (S2.4.p2), but its Methods (S4.8.p1) and GEO `data_processing` say AGCC global scaling. I used the GEO-deposited log2 signal. RMA from the CELs was not possible because R lacks affy/oligo and the Mouse430A_2 CDF.
2. **DE rule.** I used limma (moderated t, mouse fixed effects) with FDR < 0.05 instead of the paper's fold-change-only calls and clustering. Recorded as `paper_route: blocked`.
3. **Pooled contrast.** The "stim vs ctrl pooled" estimate is my averaged-genotype contrast. The paper's 241-probe cluster came from unsupervised clustering.

## Tool problems
- `tools/case_runner.py:1008-1012` (`_study` → `_gene_lookup`): `paper_gene_check` returned `null` for every gene. The result IDs are Affymetrix probe sets, and the runner has no probe→symbol mapping (for example from the GPL table in the family SOFT). I looked the genes up by hand with the GPL8321 `Gene Symbol` column.
- `case_runner inspect` returned `matrices: []` for a microarray series with no series-matrix file. It does not fall back to the GSM `VALUE` tables in `*_family.soft.gz`, so a prep script was needed (`prep_soft_matrix.py`).
- `tools/geo_tar.py:189`: a CEL-only `_RAW.tar` is reported as `no_supported_members`, and there is no RMA executor for Affymetrix CELs. As a result, the paper's stated RMA normalization cannot be reproduced in this environment.
