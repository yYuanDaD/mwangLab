# HANDBACK — PMID 37922340 / GSE220181

Paper: Regulatory T cells shield muscle mitochondria from IFN-γ-mediated damage to promote the beneficial effects of exercise (PMC10860652). Spec: `case_spec.json`, run with `python -m tools.case_runner execute`. Validator: 33 records, 0 errors. All three cases finished with `completed`.

## What ran
Matrix: `GSE220181_Genes_count_table.tsv.gz`. It holds 61 samples of integer featureCounts raw counts. Matrix columns match the GEO titles exactly. I split the series into three cases. Each case excludes the samples that belong to the other experiments.

| Case | Samples | Contrasts | Route |
|---|---|---|---|
| GSE220181_EXT | Qd from DT-injected Foxp3-DTR− and DTR+ mice, SED vs 2-week wheel EXT, n=3 per arm | EXT vs SED within DTR− (primary, Fig. 2D); EXT vs SED within DTR+ (secondary, Fig. 3H/I) | declared_deviation |
| GSE220181_AEX_WT | C57BL/6J Qd and TA at d0 (Sed) and d1, d2, d7 after one acute treadmill bout, n=3 per cell | d1, d2 and d7 vs d0, separately for each muscle (Fig. 1J) | declared_deviation |
| GSE220181_AEX_DTR | Qd from DTR− and DTR+ mice at Sed, d1 and d7 after acute exercise. Three cells have n=2 | d1 and d7 vs d0, separately for each genotype (Fig. 3G) | exploratory |

Method: pydeseq2 Wald test. GSEA used the MSigDB Hallmark mouse sets and was run on both EXT contrasts.

I did not run the following, because they are not exercise contrasts: EXT DTR+ vs DTR− (Fig. 6A), anti-IFNγ vs IgG in trained mice, and the aged sedentary anti-IFNγ/IgG samples.

## Threshold
The paper's rule (S4.7.p2) is maSigPro FDR 5% (alpha 0.05), with no fold-change cutoff. I applied it as DESeq2 BH padj < 0.05 with no effect-size rule (`paper_on_deviation_route`). The audit rule adds |log2FC| > 1.

## DEG counts (padj<0.05) vs the paper
The paper gives **no numeric DEG totals** in its text. The cluster sizes in Fig. 1J and 3G come from a maSigPro time-course union, which a pairwise count cannot match. I therefore compared named genes and pathway directions instead.

| Table | DEGs (up/down) | audit (abs log2FC>1) |
|---|---|---|
| EXT vs SED, DTR− | 127 (88/39) | 24 |
| EXT vs SED, DTR+ | 268 (123/145) | 246 |
| WT Qd d1/d2/d7 vs d0 | 156 / 128 / 112 | 51 / 32 / 23 |
| WT TA d1/d2/d7 vs d0 | 89 / 98 / 24 | 6 / 3 / 3 |
| DTR− Qd d1/d7 vs d0 | 2511 / 16 | 894 / 11 |
| DTR+ Qd d1/d7 vs d0 | 5001 / 241 | 3928 / 206 |

How the paper's named genes and pathways compare:

- **Fig. 2D genes:** all 13 genes go up after EXT, matching the paper's direction.
  - 8 reach padj<0.05: Actn2, Ankrd2, Cryab, Myh1, Myh2, Postn, Lyz2, Col4a2.
  - Cd44, Cd68, Mmp14 and Angpt1 have raw p<0.05, but DESeq2 independent filtering set their padj to NA.
  - Cd274 has p=0.10.
- **Fig. 2E GSEA (EXT, DTR−):** OXIDATIVE_PHOSPHORYLATION has the top NES (3.06). IFN-γ (2.16) and IFN-α (2.10) responses are up with FDR≈0. This matches the paper.
- **Treg-depleted training (DTR+):** the IFN-α and IFN-γ responses have the top NES (3.37 and 3.29). This agrees with Fig. 3H/I, where IFN responses are stronger in DTR+.
- **Fig. 1J, Qd:**
  - Ankrd2 and Cryab are strongly up at d1. Des is only +0.22 log2FC (padj 0.06).
  - At d7, H19 and Ifi27 are significant. Myog and Ncam1 go up with p<0.005 but padj is NA (filtered).
- **Fig. 3G, d7 in DTR+:** Stat1 (+4.4), Irf1 (+2.9), H2-Ab1 (+2.0) and Ankrd2 are significant. In DTR− at d7 none of these is significant, which matches the paper's "stronger in Treg-deficient" result. Cryab, Dysf and Hif1a are not significant in DTR+ at d7.

## Deviations
1. **Wild-type arms for Fig. 2D:** the series has no trained C57BL/6J mice. I used the DT-injected Foxp3-DTR− littermates, which are Treg-replete, as the Fig. 2D arms.
2. **Two sedentary DTR batches:** I assigned `SED_Foxp3DTRneg/pos` to the training experiment and `Sed_Foxp3DTR+/-` to the acute experiment, going by the title style. GEO does not record this assignment explicitly.
3. **Method:** maSigPro (Fig. 1J/3G) and the Multiplot Studio volcano test (Fig. 2D) were replaced by pairwise DESeq2 Wald tests against d0 or SED. The paper's gene filter (<15 reads total, CV>0.30) was not applied.
4. **Joint models:** the joint executions fit one cell-means model (`~ cell`) over every stratum in the case, so dispersion is pooled across muscles or genotypes. Comparisons still stay within a stratum.
5. **AEX_DTR is exploratory:** three of its six cells have n=2.
   - Its d1 counts (2,511 and 5,001) are about 15–30 times the WT Qd d1 count (156).
   - This looks like a separate sequencing batch for the Sed_ vs ExerD1 DTR samples, combined with n=2 cells. The data cannot test that.
   - Treat the d1 DTR counts as unreliable.

## Tool problems
- `tools/case_runner.py`: the reported alignment `n_aligned: 61, coverage 1.0` counts samples before `exclude_samples` is applied. Each case actually analysed 12, 24 or 15 samples, so the alignment summary overstates the sample set.
- The method gate records my `formula: "~ time"`, but `tools.joint_contrasts:run_joint_deseq2` fitted `~ cell` (see `GSE220181_AEX_DTR/decisions.json:857` vs `:767`). The runner does not reconcile the declared formula with the one that was executed.
- `tools/case_runner.py` reports `n_deg` in `finish` for a single headline table only. For AEX_DTR that table is d1 DTR− (2511), an exploratory table that may be batch-affected.
- No executor failures.
