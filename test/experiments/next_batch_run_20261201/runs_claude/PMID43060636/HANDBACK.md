# HANDBACK — PMID43060636 / GSE287100

**Status: finished** (route `paper_aligned`, validator 14 records, 0 errors)

## What ran
- Paper: 3-week single-limb immobilization (cast on the right hindlimb, left limb as the contralateral control) in Diversity Outbred mice. Bulk total RNA-seq of gastrocnemius from 112 samples: 28 male and 28 female mice, both limbs each. The paper ran DESeq2 per sex with a subject fixed effect (S2.6.p1).
- Scope: the intervention is **disuse (unloading)**, not exercise training. I kept it in scope as the paper's loading manipulation, following the earlier disuse cases (e.g. GSE159861). Results are described as an effect of immobilization.
- `prep_merge.py`: merged the two per-sex raw-count supplementary files (32,544 genes each, identical gene lists, no overlapping sample names) into one 112-column matrix.
- Alignment: exact key `<mouse>_<L|R>`, built from the GEO title (`10F LG`) and the matrix column (`10L`). 112/112 samples matched. L = control and R = immobilized, which agrees with the GEO treatment field and S2.2.p1. The suitability report's sex check passed.
- Model: pydeseq2 Wald `~ subject + treat`, fitted separately in each sex. Primary contrasts:
  - `imm_vs_ctrl_male` (28 pairs)
  - `imm_vs_ctrl_female` (28 pairs)
- Exploratory: a pooled-sex model with the same paired formula.
- Enrichment: Hallmark preranked GSEA on stat, per sex. The paper used IPA and goseq, which were not reproduced.

## DEG counts vs paper (paper threshold FDR < 0.05 and |log2FC| > 1, S2.9.p1 / FIG1)
| Contrast | Ours (up/down) | Paper (up/down) | FDR<0.05 only (audit) |
|---|---|---|---|
| Male imm vs ctrl | 76 (49/27) | 139 (103/36) | 727 |
| Female imm vs ctrl | 119 (91/28) | 86 (70/16) | 364 |
| Pooled (exploratory) | 216 (173/43) | — | 2808 |

How the paper's named findings compare:
- **Myh4 / Myh7 log2FC** match FIG2 to within 0.06:
  - Male: Myh4 0.17 vs 0.21; Myh7 −0.56 vs −0.59.
  - Female: Myh4 0.16 vs 0.24; Myh7 −0.53 vs −0.41.
- **Mstn, Trim63, Fbxo32** are not DE, as in S3.3.p4.
- **OXPHOS** goes down in both sexes, as the paper says. Hallmark OXIDATIVE_PHOSPHORYLATION NES is −2.09 in males and −2.39 in females; FATTY_ACID_METABOLISM is also down, all at FDR ≈ 0.
- **Contradicts the paper:** the paper predicts TGF-β signaling is activated in males, but in our male GSEA TGF_BETA_SIGNALING goes down (NES −1.44, FDR 0.02). This is recorded in the study caveats.
- **Col1a1** is not DE in either sex: male +0.29 and female +0.50. The paper's male-up / female-down Col1a1 is an IPA prediction; the data do not show the female decrease.

## Deviations
- The paper removed PCA outliers (Fig. S1A-B), but their identities are not in the main text, so all 112 samples were kept. This, together with pydeseq2 vs Galaxy R DESeq2, is the likely source of the count differences: male lower, female higher.
- The matrix was merged from two per-sex files with a prep script. GEO `data_processing` names BioJupies, while the paper names Galaxy. Both deliver raw counts.

## Tool problems
- The pydeseq2 dispersion trend fit did not converge in all three fits and fell back to a mean-based trend (`.venv-pdf/Lib/site-packages/pydeseq2/dds.py:822` UserWarning). This is a silent model change, recorded only in `case_runner.log`, not in the decision records or summary. It probably contributes to the DEG-count gaps versus R DESeq2's parametric/local fit.
- The case spec takes only one `matrix` file. Per-sex deposits needed a hand-written merge script (`prep_merge.py`), because there is no multi-file `inputs.matrix` (tools/case_runner.py, `inputs` model).
- DESeq2 and GSEA output filenames drop the stratum. Both sexes write `DEG_results_imm_vs_ctrl*.csv` / `DEG_results_imm_vs_ctrl_GSEA_Hallmark.csv`, distinguished only by folder (`results/enrichment_imm_vs_ctrl_{male,female}/gsea/`). They are easy to confuse when copied out.
- gseapy warns that 7.6% of the prerank stats are duplicated (ties from low-count genes). This is harmless, but filtering low counts is not offered by default before GSEA.
