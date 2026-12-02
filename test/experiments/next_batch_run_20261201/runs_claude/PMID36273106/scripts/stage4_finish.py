import sys, pathlib, json
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())))
from tools import native
RUN = pathlib.Path(__file__).resolve().parents[1]
native.enable_native_mode()
run = native.RunRecorder.open(RUN)
case = run.case("PMID36273106")
R = json.loads((RUN / "stage3_results.json").read_text())
paper = case.evidence_item("paper:PMC9588010.paper.md")
n = {t: r["n_significant"] for t, r in R.items()}
total = sum(n.values())
case.decide("study", final={"route": "declared_deviation",
    "exploratory": True,
    "exploratory_reason": "3 biological replicates per arm (paired), residual df = 2 (<4); cell types self-annotated",
    "paper_counts": {"mesenchymal": 304, "endothelial": 281, "monocyte(myeloid)": 120, "myogenic": 111, "pericyte": 49, "lymphocyte": 9, "total": 874},
    "our_counts_padj_lt_0.05": n, "our_total": total,
    "named_gene_comparison": {
        "agree_in_direction_nominal": ["mesenchymal TPM1 up p=0.003, RGCC up p=0.005", "endothelial TIMP3 up (padj 0.04)", "pericyte TIMP3/TPM1/ACTA2 up (nominal p<0.05)", "myeloid NFKBIA up (nominal p=0.05)", "myogenic MYOD1 up (nominal p=0.01)"],
        "not_reproduced": ["mesenchymal VIM/UBC/GPX4/RHOBTB3, endothelial ACTB/UBC/CALM1, lymphoid FTH1/IFITM2/CALM1/HLA-E, myogenic MYF6/UBC/HSP90AB1/SOD2 not significant"],
        "other_top_myogenic": "NR4A1, NR4A3, PPARGC1A, MT-genes: canonical acute-exercise genes"},
    "caveats": ["Counts are 36 vs the paper's 874: the paper used cells as replicates (Wilcoxon); 3-donor pseudobulk has little power, so the difference in counts is expected and not evidence against the paper's biology",
                "Cell labels are marker-score assignments, not the paper's clusters; ~25% of cells unassigned; DoubletFinder not run",
                "Endothelial top hits S100A8/S100A9/HBB/LCN6 suggest ambient-RNA or myeloid/erythroid contamination, plausibly from the post-exercise immune influx (lymphoid and myeloid fractions rose, as in the paper); read the endothelial result with caution",
                "Subject 3 contributes most cells (>80%) but one pseudobulk each; pseudobulk per subject is weighted equally",
                "Composition change, pseudotime shift and myogenic subclusters (PAX7/TNNI1/TNNI2) not analysed; no enrichment run"]},
    evidence=[paper], paper={"locator": "S2.7.p1"}, confidence="medium",
    reasoning="Planned route differs from the paper's method and labels, so declared_deviation; directions of several named genes agree.")
row = case.finish(n_deg=total, deg_sanity="ok")
print(row)
print(run.finish())
