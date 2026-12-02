# HANDBACK PMID20739510 / GSE24215

**The comparison with the paper rests on the PubMed abstract only.** No full text was available. The threshold comes from the GEO series description, not from the paper's Methods.

## What ran
- Route: limma_array, `python -m tools.case_runner execute case_spec.json`. Status completed, decision `valid`, 11 records, validator errors: none. Route `declared_deviation`.
- GEO provides no processed matrix. `inspect` found no matrix, and the `_RAW.tar` holds Agilent Feature Extraction files that the tar merger rejected, as expected.
- I built the matrix from the SOFT sample tables (`build_matrix.py`, `build_gene_matrix.py`):
  - Values are GeneSpring gProcessedSignal, 75th-percentile shifted and baselined to the median of all samples. They are log-scale and centred on 0.
  - Control probes were dropped. Probes were collapsed to 19,595 gene symbols by mean.
- Samples: 60 arrays minus 10 `_techrep` arrays (excluded as pseudo-replicates) leaves 50 arrays. That is 10 subjects at 5 conditions: B0, I0, B10, I10, B40 (basal or insulin-stimulated at T0 / T10 bed rest / T40 retraining).
- Model: one joint limma fit, `~ 0 + grp + subject`, with subject as a blocking term. All 10 comparisons were analyzable, and the 5 planned ones were run.
- Enrichment: GSEA on the full ranking of the primary contrast. It completed. ORA was not run.

## DEG counts vs the paper
Applied threshold: raw p < 0.05 and |FC| > 1.2, i.e. |log2FC| > 0.2630344. The source is the GEO `Sample_data_processing` text ("volcano plot ... p<0.05 and 1.2 fold change"). The abstract gives no threshold. Audit threshold: BH padj < 0.05, no fold-change cutoff.

| Contrast | Role | DEGs at p<0.05 and FC>1.2 (up/down) | Audit padj<0.05 |
|---|---|---|---|
| B10 vs B0 (bed rest, basal) | primary | 2411 (1060/1351) | 1154 |
| B40 vs B0 (retraining vs baseline) | secondary | 1842 (1191/651) | 157 |
| B40 vs B10 | secondary | 1973 (1321/652) | 920 |
| I0 vs B0 (insulin, pre bed rest) | exploratory | 1207 (536/671) | 210 |
| I10 vs B10 (insulin, post bed rest) | exploratory | 2819 (1030/1789) | 1232 |

- The abstract says bed rest "altered the expression of more than 4,500 genes". We found 2411 for B10 vs B0 under the GEO-described rule.
- The paper's count likely uses a different gene unit (probes rather than gene symbols) and different statistics (GeneSpring volcano plot). I could not check this without the full text.
- Direction agrees with the abstract: PPARGC1A is down after bed rest (log2FC -0.68, p 5.5e-4, padj 0.0155).
- The abstract's pathway result (34 downregulated pathways, mitochondrial) was not compared in detail. GSEA output is in the run directory.

## Deviations
- limma with subject blocking replaces the GeneSpring volcano plot. This is a declared deviation.
- Probes are collapsed to gene symbols by mean.
- The abstract says 20 men, while GEO has 10 subjects. I followed the GEO data.
- The I0 vs B0 contrast compares insulin with basal in the same men. It is not a bed-rest effect.

## Tool problems
- No tool errors.
- `case_runner inspect` returns no matrix for a series with only Agilent raw FE files in the tar. A SOFT-table matrix fallback would help; I wrote a prep script by hand.
- The paper-count comparison key is `joint/grp_B10_vs_B0`. The 4500 recorded is the abstract's lower bound ("more than 4,500"), not an exact count.
