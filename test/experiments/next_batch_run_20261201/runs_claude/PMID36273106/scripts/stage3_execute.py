import sys, pathlib, json
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())))
from tools import native
import pandas as pd
RUN = pathlib.Path(__file__).resolve().parents[1]
native.enable_native_mode()
run = native.RunRecorder.open(RUN)
case = run.case("PMID36273106")
aligned = json.loads((case.dir / "aligned" / "aligned_index.json").read_text())
paper = case.evidence_item("paper:PMC9588010.paper.md"); meta = case.evidence_item("metadata:GSE214544_metadata.csv")
suit = case.evidence_item("tool_output:suitability.json")
ssum = json.loads((case.dir / "suitability" / "suitability.json").read_text())
summary = {"verdict": ssum["verdict"], "failed": ssum["failed"], "warnings": ssum["warnings"], "report": str(case.dir / "suitability" / "suitability.md"),
           "n_comparisons": len(ssum["comparisons"]), "n_analyzable": sum(c["analyzable"] for c in ssum["comparisons"])}
cm = case.evidence_item("tool_output:cell_metadata_assigned.csv"); pb = case.evidence_item("tool_output:pseudobulk_manifest.json")
ann = case.evidence_item("tool_output:annotation_summary.csv")
types = list(aligned)

case.decide("design", final={
    "analysis_type": "paired", "formula": "~ subject + cond", "design_column": "cond", "control": "pre", "treatment": "post",
    "contrasts": [{"name": f"post_vs_pre|{t}", "cell_type": t} for t in types],
    "unit": "one pseudobulk profile per subject x condition x cell type (raw UMI sums); cells are not replicates",
    "cell_types_analyzed": types, "cell_types_skipped": {"unassigned": "no lineage marker score above threshold/margin (~25% of cells)"},
    "excluded_from_estimand": ["myogenic subclusters PAX7/TNNI1/TNNI2 (needs re-clustering; no deposited labels)", "cell-type composition change (no executor; recorded as not analyzed)", "pseudotime shift (Fig 5)"],
    "cell_annotation": "marker-score lineage assignment by this session (6 lineages, z-scored mean log1p of 6-10 canonical markers; argmax with margin) - declared deviation from the paper's Leiden+scCATCH labels",
    "rejected_alternatives": ["all-cell bulk pseudobulk (confounded by the post-exercise lymphoid/myeloid influx)", "cells as replicates (pseudoreplication; the paper's Wilcoxon)"],
    "suitability": summary},
    evidence=[paper, meta, suit, cm, pb, ann], paper={"locator": "S2.7.p1"}, confidence="medium",
    reasoning="Paper estimand is the per-cell-type paired pre/post effect in the same 3 people. 3 complete pairs in each of 6 lineages; subject pairing must be modelled. Cell types are self-annotated because GEO has no labels.")

case.decide("covariance", final={"status": "required", "blocking_terms": ["subject"],
    "covariates": [{"name": "sex", "disposition": "nested: constant within subject, absorbed by the subject term"},
                   {"name": "age", "disposition": "nested: constant within subject, absorbed by the subject term"},
                   {"name": "n_cells", "disposition": "excluded: depth differences are handled by DESeq2 size factors"},
                   {"name": "library/run (deep-seq)", "disposition": "excluded: only the deep-seq libraries are used for subject 3"}],
    "design_check": native.design_check(pd.read_csv(aligned["myogenic"]["meta"], index_col=0), ["subject", "cond"]),
    "pairs": "3 complete subjects per cell type; no incomplete pairs"},
    evidence=[paper, suit], paper={"locator": "S4.3.p1"}, confidence="high",
    reasoning="Same three people before and after; subject is a blocking term. Residual df = 6 - (3 subject + 1 cond) = 2.")

case.decide("method", final={"method": "DESeq2 (Wald, pydeseq2)", "matrix_type": "raw counts", "formula": "~ subject + cond",
    "paper_route": {"method": "Wilcoxon signed-rank test per cluster with cells as replicates", "status": "blocked",
                    "reason": "treats cells as replicates (pseudoreplication) and needs the paper's own cell labels/clusters, which are not deposited; replicates here are the 3 subjects"},
    "alternative": "per-cell-type pseudobulk + DESeq2 with subject blocking (declared deviation)",
    "filters": "paper's >50%-of-cells expression filter is not applied (no per-cell filter at pseudobulk level); DESeq2 independent filtering/low-count removal as in the tool"},
    evidence=[paper, suit], paper={"locator": "S4.6.p1"}, confidence="medium",
    reasoning="Pseudobulk + count model is the validated route for scRNA with donor replication; paper's cell-level Wilcoxon is not used.")

PT = {"metric": "FDR", "adjustment": "BH-type FDR (Wilcoxon, cells as replicates)", "cutoff": 0.05, "effect_metric": None,
      "effect_cutoff": None, "inclusive": False, "source_locator": "S4.6.p1",
      "additional_rule": "gene expressed in >50% of cells of the cluster both pre and post"}
AT = {"metric": "padj", "adjustment": "BH", "cutoff": 0.05, "effect_metric": None, "effect_cutoff": None, "inclusive": False}
case.decide("threshold", final={"paper_threshold": PT, "threshold_source": "paper_on_deviation_route", "applied_threshold": AT,
    "deviation_note": "paper FDR<0.05 (cell-level Wilcoxon, plus >50% expression filter) applied as BH padj<0.05 on the DESeq2 pseudobulk result; no log2FC cutoff in either"},
    evidence=[paper], paper={"locator": "S4.6.p1"}, confidence="high", reasoning="Paper states FDR<0.05 and no fold-change cutoff.")

results = {}
for t in types:
    out = case.dir / "results" / t
    try:
        msg = native.call_tool("tools.deseq2_tools:run_deseq2_analysis", counts_csv=aligned[t]["counts"], metadata_csv=aligned[t]["meta"],
                               design_column="cond", control_group="pre", treatment_group="post", output_dir=str(out),
                               covariate_columns="subject", alpha=0.05)
        deg = native.deg_outputs(out)[0]
        cnt = native.apply_threshold(deg, metric="padj", cutoff=0.05, effect_cutoff=None)
        ev = case.add_output(deg, f"deg_{t}")
        results[t] = {"deg_csv": str(deg), "n_significant": cnt["n_significant"], "counts": cnt, "evidence": ev, "message": str(msg)[-300:]}
        case.decide("execution", final={"method": "DESeq2", "subset": t, "formula": "~ subject + cond", "outputs": [str(deg)],
                                        "n_significant": cnt["n_significant"], "deg_sanity": cnt.get("deg_sanity")},
                    evidence=[ev], decision_status="valid", execution_status="completed", confidence="high", reasoning=f"DESeq2 completed for {t}.")
    except native.NativeToolError as e:
        results[t] = {"error": str(e)}
        case.decide("execution", final={"method": "DESeq2", "subset": t, "execution_error": str(e)}, evidence=[pb],
                    decision_status="valid", execution_status="failed", confidence="high", reasoning=f"DESeq2 failed for {t}.")
(RUN / "stage3_results.json").write_text(json.dumps(results, indent=1, default=str))
for t, r in results.items():
    print(t, r.get("n_significant"), r.get("counts", {}).get("deg_sanity"), r.get("error", ""))
