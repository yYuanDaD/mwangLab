# HANDBACK PMID21717121 / GSE28498

**The comparison with the paper rests on the PubMed abstract only.** No full text was available. I also used the GEO series description.

## What ran
- Status: finished, route `declared_deviation`. Decision records are valid and both executions completed.
- GEO has no matrix file. The series has CEL files in `_RAW.tar`, so `inspect` found no matrix.
- I rebuilt the matrix from the per-sample VALUE tables in `GSE28498_family.soft.gz` (`prep_gse28498.py`).
- `prep_gene_level.py` then collapsed probes to gene symbols (23307 genes x 52 samples) by keeping the highest-mean probe per symbol.
- The GEO description says "RMA", but the values are linear: range 3.3 to 20628, median about 76. I used log2(x+1) and then limma.
- Design: a paired before/after contrast, with athlete as a block (`~ tcode + subject`).
  - RTE: 19 athletes, after vs before.
  - MT: 7 athletes, after vs before.
- The two tests were fitted separately. The deposit says RTE and MT were normalized separately, and the abstract describes them as separate tests.
- Threshold: the abstract states none, so I used the `workflow_default`: BH padj < 0.05, no fold-change cutoff, both directions counted.
- No enrichment (the abstract reports no table to compare against).

## DEG counts vs the paper
The paper's counts are upregulated genes only, and its cutoff is unknown. Our counts use the default rule above.

| Contrast | Ours, all (up/down) | Paper |
|---|---|---|
| RTE after vs before | 4298 (2717 up / 1581 down) | 310 up |
| MT after vs before | 30 (29 up / 1 down) | 69 up (64 shared with RTE) |

- RTE: we found far more genes than the paper, and the counts are not comparable. The paper's cutoff is probably stricter (a fold-change rule or a smaller p), and the paper may have used a different test. Exhaustive exercise also changes the white-cell mix (leukocytosis), which moves many genes.
- MT: we found fewer genes than the paper (29 up vs 69). Again, the threshold and test are unknown.
- I did not check the 64 overlapping genes or any named genes. The abstract names no genes.

## Deviations
- log2(x+1) applied to linear values.
- Athlete block in the model. The paper's handling of pairing is unknown.
- Probes collapsed to gene symbols by highest mean. The paper's gene-level handling is unknown.
- No paper threshold or test was available.

## Tool problems
- The `inspect` step finds no matrix when GEO deposits only CEL files in `_RAW.tar` and sample VALUE tables in the SOFT file. A prep script is needed, and a note says `no_supported_members`.
- The `limma` executor takes `covariate_columns` as a comma-separated string. A list fails with `'list' object has no attribute 'strip'` (`tools/limma_tools.py:115-116`). The case-spec doc says "as DESeq2", but the DESeq2 example passes a string too, so this is easy to get wrong.
- `subset` is an execution-level field. Putting it inside `args` raises `TypeError`.
- The inspect console output prints the JSON twice, and the 'µ' and '°' characters in the GEO protocol text appear garbled.
