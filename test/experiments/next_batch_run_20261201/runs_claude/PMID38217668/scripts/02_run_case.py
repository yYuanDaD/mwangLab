"""PMID38217668 / GSE234278: whole-hippocampus pseudobulk, exercise vs control (declared deviation).

Decisions are made by the agent session; this script records them and runs the approved executors.
"""
import sys, pathlib, json, math
ROOT = next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())
sys.path.insert(0, str(ROOT))
import pandas as pd
from tools import native

native.enable_native_mode()
RUN = pathlib.Path(__file__).resolve().parents[1]
DATA = pathlib.Path("E:/agent/mwangLab_pdf/data/GSE234278")
PAPER_MD = pathlib.Path("E:/agent/mwangLab/test/experiments/paper_screen_20261124/rescreen_a/papers/PMC11249425.paper.md")
PAPER_JSON = PAPER_MD.with_name("PMC11249425.paper.json")

run = native.RunRecorder(RUN, request=("Analyze GSE234278 (snRNA-seq, screen route pseudobulk) for PMID 38217668: "
                                      "how voluntary exercise affects hippocampal gene expression as the paper intends."),
                         platform_name="claude-code", decision_maker="claude-sonnet-5-5 (agent session)",
                         case_ids=["case_01"])
case = run.case("case_01", accession="GSE234278")
paper = case.add_input(PAPER_MD, "paper")
paper_json = case.add_input(PAPER_JSON, "paper", label="PMC11249425.paper.json")
meta_item = case.add_input(DATA / "GSE234278_metadata.csv", "metadata")
tar_item = case.add_input(DATA / "GSE234278_RAW.tar", "matrix")
qc_summary = json.loads((case.dir / "qc" / "qc_summary.json").read_text(encoding="utf-8"))
qc_item = case.add_output(case.dir / "qc" / "qc_summary.json", "nucleus_qc_summary")
meta = pd.read_csv(DATA / "GSE234278_metadata.csv", index_col=0)

# ------------------------------------------------------------------ 1 paper_reconstruction
paper_threshold = {"metric": "not_reported", "adjustment": "not_reported", "cutoff": "not_reported",
                   "effect_metric": "avg_log2FC (Seurat FindMarkers)", "effect_cutoff": "not_reported",
                   "note": ("Only FindMarkers(logfc.threshold = 0.1, test.use = 'MAST', latent.vars = c('batch','percent.mt')) "
                            "is stated; logfc.threshold is a test-inclusion pre-filter, not a significance rule. "
                            "The rule used to call 'significant' DEGs in Fig. 4A/B and Supplementary Table 16 is not given in the text."),
                   "source_locator": "S2.5.p1"}
case.write_json("paper_reconstruction.json", {
    "accessions": ["GSE234278"], "assay": "10x Chromium 3' v3.1 snRNA-seq, whole hippocampus (both hemispheres = 1 sample)",
    "samples": "8 male C57BL/6J mice, 3 months old; 4 runners (voluntary wheel 4 weeks) vs 4 sedentary (blocked wheel)",
    "inclusion": "nuclei >=200 genes, 500-50,000 UMIs, percent.mt <= 0.1; DoubletFinder; clusters 22-24 removed; 22,817 nuclei, 21 clusters",
    "primary_estimand": "per-cluster exercise vs control gene expression (19 of 21 clusters; InN2 and ExN12 excluded) + cell-type proportion changes",
    "method": "Seurat FindMarkers MAST per-cell test, latent.vars batch + percent.mt, RNA assay",
    "paper_counts": "per-cluster DEG counts only shown graphically (Fig. 4A/B UpSet); Supplementary Table 16 not available here",
}, role="paper_reconstruction")
case.decide("paper_reconstruction", final={
    "accessions": ["GSE234278"],
    "primary_estimand": "within-cluster exercise (4 wk voluntary wheel running) vs sedentary control expression, per cell-type cluster",
    "planned_contrasts": ["exercise_vs_control within each of 19 clusters (all except InN2, ExN12)"],
    "sample_inclusion": "8 male mice, 4 exercise / 4 control, one sample per mouse",
    "repeated_measure_unit": "none (one sample per mouse); cells nested in mouse",
    "method": "MAST per-cell (FindMarkers), latent batch + percent.mt",
    "normalization": "SCTransform for clustering; RNA assay for DE",
    "paper_threshold": paper_threshold,
    "named_findings": {"up_in_exercise": ["Vps13a (8/21 clusters)", "Plxna4 (ExN1, ExN6)", "Zbtb16 (ODC, ExN7)", "Fkbp5 (ODC, MGL)"],
                       "down_in_exercise": ["Ddx5", "Tcf4 (ExN1, InN1)", "Prdm16 (InN2, control-enriched cluster)"],
                       "no_change": ["Bdnf (ExN11)"],
                       "most_DEGs": ["ExN6", "ExN1", "ExN2", "InN1", "ODC"]},
}, evidence=[paper, paper_json], paper={"locator": "S2.5.p1; S2.2.p1; S3.4.p1"}, confidence="high",
    reasoning="Methods S2.1-S2.5 and Results S3.4 define a per-cluster exercise-vs-control MAST test; no significance cutoff is stated.")

# ------------------------------------------------------------------ 2 ownership
case.decide("ownership", final={
    "accession": "GSE234278", "matrix_file": "GSE234278_RAW.tar (8 x filtered_feature_bc_matrix MEX, CellRanger 4.0.0, mm10)",
    "metadata_file": "GSE234278_metadata.csv", "owned": True,
    "checks": ["paper DA.p1 names GSE234278", "8 samples, 4 control4weeks / 4 exercise4weeks = paper's 4/4 design",
               "tissue whole hippocampus, C57BL/6J, 10x Genomics, cellranger-4.0.0 mm10 match S2.3.p1",
               f"nuclei passing the paper's nucleus filter = {sum(v['n_keep_paper_filter'] for v in qc_summary.values())} vs paper 22,817 after doublet/cluster removal"],
}, evidence=[paper, meta_item, tar_item, qc_item], paper={"locator": "DA.p1"}, confidence="high",
    reasoning="Accession, sample count, groups, tissue and processing match the paper.")

# ------------------------------------------------------------------ 3 alignment (+ pseudobulk aggregation as evidence)
agg_root = case.dir / "pseudobulk"
cols, pb_meta, dropped_all = {}, [], {}
gene_index = None
for gsm, info in qc_summary.items():
    qc = pd.read_csv(case.dir / "qc" / f"{gsm}_cell_qc.csv", index_col=0)
    cm = qc[qc["keep"]].copy()
    cm["sample"] = gsm
    cm["celltype"] = "all_nuclei"
    cm["condition"] = info["condition"]
    cm_path = case.dir / "qc" / f"{gsm}_cell_metadata_kept.csv"
    cm[["sample", "celltype", "condition", "n_umi", "n_genes", "percent_mt"]].to_csv(cm_path)
    rep = {}
    man = native.call_tool("tools.scrna_tools:aggregate_pseudobulk", matrix_path=info["mtx_dir"],
                           sample_col="sample", celltype_col="celltype", condition_col="condition",
                           cell_metadata_path=str(cm_path), min_cells=10,
                           output_dir=str(agg_root / gsm), report=rep)
    dropped_all[gsm] = rep.get("dropped", [])
    pb = pd.read_csv(man["all_nuclei"]["counts_csv"], index_col=0)
    if gene_index is None:
        gene_index = list(pb.index)
    assert list(pb.index) == gene_index, "feature order differs between samples"
    cols[gsm] = pb[gsm].to_numpy()
    pb_meta.append({"sample": gsm, "celltype": "all_nuclei", "condition": info["condition"],
                    "n_cells": man["all_nuclei"]["n_cells"], "title": info["title"]})
counts = pd.DataFrame(cols, index=gene_index)
counts.index.name = "gene"
dup = counts.index[counts.index.duplicated(keep=False)]
n_dup_rows = int(len(dup))
counts = counts[~counts.index.isin(set(dup))]
counts_csv = case.dir / "aligned" / "pseudobulk_all_nuclei_counts.csv"
counts_csv.parent.mkdir(exist_ok=True)
counts.to_csv(counts_csv)
pbm = pd.DataFrame(pb_meta).set_index("sample")
pbm_csv = case.dir / "aligned" / "pseudobulk_raw_metadata.csv"
pbm.to_csv(pbm_csv)
design_csv = case.dir / "aligned" / "design_metadata.csv"
pbm.to_csv(design_csv)  # columns are already formula-safe: condition (control|exercise), celltype, n_cells, title
derived = {"note": "no derivation needed; condition copied from GEO characteristics_ch1.2.treatment (control|exercise)"}
counts_item = case.add_output(counts_csv, "pseudobulk_counts")
design_item = case.add_output(design_csv, "design_metadata")
assert sorted(counts.columns) == sorted(meta.index)
case.decide("alignment", final={
    "method": "exact: GSM accession in each tar member name (GSMxxxx_filtered_feature_bc_matrix_<A|B>_<n>) -> metadata index; "
              "every barcode inherits its file's GSM; title suffix (A_1..B_4) cross-checked",
    "key_column": "geo_accession (index)", "n_aligned": 8, "n_metadata": 8, "coverage": 1.0,
    "cell_annotation_source": "none deposited (GEO holds only CellRanger filtered MEX; no cluster/cell-type labels)",
    "pseudobulk": {"unit": "mouse (all QC-passing nuclei)", "min_cells": 10,
                   "cells_per_sample": {r["sample"]: int(r["n_cells"]) for r in pb_meta},
                   "nucleus_filter": "paper S2.3.p2: >=200 genes, >=500 and <=50,000 UMIs, percent.mt <= 0.1 (mt- genes)",
                   "not_reproduced": "DoubletFinder doublet removal; removal of unassigned clusters 22-24",
                   "dropped_groups": dropped_all,
                   "duplicate_gene_symbol_rows_removed": n_dup_rows,
                   "n_genes": int(counts.shape[0])},
    "derived_columns": derived,
}, evidence=[tar_item, meta_item, qc_item, counts_item, design_item], paper={"locator": "S2.3.p2"}, confidence="high",
    reasoning="Each per-sample archive is named by its GSM; alignment is exact. Pseudobulk sums raw UMIs of QC-passing nuclei per mouse.")

# ------------------------------------------------------------------ 4 matrix
prof = native.profile_matrix(counts_csv)
case.decide("matrix", final={
    "matrix_type": "raw counts", "recommended_method": "DESeq2",
    "source": "CellRanger 4.0.0 filtered_feature_bc_matrix (integer UMI counts, pre-mRNA reference) summed per mouse",
    "profile": {k: prof.get(k) for k in ("integer_fraction", "min", "max", "negatives", "missing", "type_candidates") if k in prof},
    "per_cell_integer_check": {g: v["integer_counts"] for g, v in qc_summary.items()},
    "paper_input": "per-cell RNA assay counts (MAST on log-normalized)",
}, evidence=[counts_item, qc_item, meta_item], paper={"locator": "S2.3.p1"}, confidence="high",
    reasoning="data_processing says filtered feature-barcode matrices from cellranger count; every per-cell value is an integer UMI count, so sums are valid raw counts.")

# ------------------------------------------------------------------ 5 design
dm = pd.read_csv(design_csv, index_col=0)
rep, suit_item, suit = case.suitability(matrix_type="raw counts", metadata=dm, factors=["condition"],
                                        matrix_csv=str(counts_csv), organism="Mouse",
                                        references={"condition": "control"},
                                        planned=["condition_exercise_vs_control"], method="DESeq2")
print("suitability:", suit)
design_status = "valid" if suit["verdict"] != "not_analyzable" else "refused"
case.decide("design", final={
    "analysis_type": "two_group_unpaired", "design_column": "condition",
    "control": "control", "treatment": "exercise",
    "contrasts": [{"name": "condition_exercise_vs_control", "unit": "whole-hippocampus pseudobulk per mouse"}],
    "estimand": "average effect of 4 wk voluntary running on whole-hippocampus nuclear transcript abundance (includes cell-composition shifts)",
    "estimand_type": "interventional",
    "suitability": suit,
    "not_analyzed": ["per-cluster exercise vs control (paper's 19 contrasts): no cell-type/cluster labels deposited; the skill route uses supplied labels and does not re-cluster",
                     "cell-type proportion changes (scProportionTest): different estimand, no executor, no labels"],
}, evidence=[paper, design_item, suit_item, counts_item], paper={"locator": "S3.1.p1; S3.4.p1"},
    candidates=[{"value": "per-cluster pseudobulk exercise vs control (paper's estimand)",
                 "reason_rejected": "GEO deposit has no cluster or cell-type annotation; re-clustering and marker annotation would be a new, unvalidated analysis"},
                {"value": "per-cell MAST test", "reason_rejected": "cells are pseudoreplicates of 8 mice; inflates significance"}],
    confidence="medium", decision_status=design_status,
    stop_reason=None if design_status == "valid" else f"suitability verdict not_analyzable: {suit['failed']}",
    reasoning=("The exercise contrast is identifiable at the mouse level (4 vs 4). The paper's per-cluster estimand is not, "
               "because no cell labels are deposited; the whole-tissue pseudobulk is the closest valid estimand and runs as a declared deviation."))
if design_status != "valid":
    print(case.finish()); print(run.finish()); sys.exit(0)

# ------------------------------------------------------------------ 6 covariance
conf = native.confounding_report(dm, "condition", ["n_cells"])
dchk = native.design_check(dm, ["condition"])
case.write_json("covariance_checks.json", {"confounding": conf, "design_check": dchk}, role="covariance_checks")
case.decide("covariance", final={
    "status": "not_required", "blocking_terms": [], "covariates": [
        {"name": "batch", "disposition": "excluded: sequencing batch not deposited in GEO; the A/B title letter is one-to-one with condition "
                                         "(read as the group label, not batch); paper's batch latent variable cannot be reproduced"},
        {"name": "percent_mt", "disposition": "excluded: per-cell covariate in the paper's MAST model; not meaningful after summing to one profile per mouse"},
        {"name": "n_cells", "disposition": "excluded: nuclei per mouse is a technical yield, not a design factor; size factors absorb depth"}],
    "design_check": dchk,
}, evidence=[design_item, case.add_output(case.dir / "covariance_checks.json", "covariance_checks_out"), meta_item],
    paper={"locator": "S2.5.p1; S2.3.p2"}, confidence="medium",
    reasoning="One pseudobulk sample per mouse, no repeated measures; the only paper covariates are unavailable (batch) or per-cell (percent.mt).")

# ------------------------------------------------------------------ 7 method
case.decide("method", final={
    "method": "DESeq2 (pydeseq2) on per-mouse pseudobulk raw counts", "matrix_type": "raw counts",
    "formula": "~ condition", "alpha": 0.05,
    "paper_route": {"method": "Seurat FindMarkers MAST per cell, latent.vars batch + percent.mt, per cluster",
                    "status": "blocked",
                    "reason": "no cluster labels or batch deposited; per-cell tests treat cells as replicates (pseudoreplication) and no R/Seurat/MAST executor exists here"},
}, evidence=[counts_item, design_item, paper], paper={"locator": "S2.5.p1"}, confidence="high",
    reasoning="Integer pseudobulk counts with 4 vs 4 mice: DESeq2 is the standard validated pseudobulk route.")

# ------------------------------------------------------------------ 8 threshold
applied = {"metric": "padj", "adjustment": "BH", "cutoff": 0.05, "effect_metric": None, "effect_cutoff": None, "inclusive": False}
audit = {"metric": "padj", "adjustment": "BH", "cutoff": 0.05, "effect_metric": "log2FoldChange", "effect_cutoff": 0.1,
         "note": "mirrors Seurat logfc.threshold = 0.1 (avg_log2FC) as an effect floor; audit only"}
case.decide("threshold", final={"paper_threshold": paper_threshold, "threshold_source": "workflow_default",
                                "applied_threshold": applied, "audit_threshold": audit},
            evidence=[paper], paper={"locator": "S2.5.p1"}, confidence="high",
            reasoning="The paper states no significance cutoff for exercise-vs-control DEGs, so the workflow default (BH padj < 0.05, no effect cutoff) applies.")

# ------------------------------------------------------------------ 9 execution
out_dir = case.dir / "results" / "all_nuclei"
try:
    msg = native.call_tool("tools.deseq2_tools:run_deseq2_analysis", counts_csv=str(counts_csv),
                           metadata_csv=str(design_csv), design_column="condition",
                           control_group="control", treatment_group="exercise",
                           output_dir=str(out_dir), alpha=0.05)
    deg = native.deg_outputs(out_dir)[0]
    deg_item = case.add_output(deg, "deg_table")
    counts_applied = native.apply_threshold(deg, metric="padj", cutoff=0.05, min_group_n=4)
    counts_audit = native.apply_threshold(deg, metric="padj", cutoff=0.05, effect_cutoff=0.1, min_group_n=4)
    case.decide("execution", final={"method": "DESeq2", "subset": "all_nuclei", "outputs": [str(deg)],
                                    "n_deg_applied": counts_applied, "n_deg_audit": counts_audit},
                evidence=[counts_item, design_item, deg_item], confidence="high", execution_status="completed",
                reasoning="DESeq2 completed on 8 pseudobulk samples.")
except native.NativeToolError as err:
    deg = None
    counts_applied = {"n_significant": None, "deg_sanity": "not_run"}
    case.decide("execution", final={"method": "DESeq2", "subset": "all_nuclei", "execution_error": str(err)},
                evidence=[counts_item, design_item], confidence="high", execution_status="failed",
                reasoning="DESeq2 failed.")

# ------------------------------------------------------------------ 10 study
named = {}
if deg is not None:
    t = pd.read_csv(deg, index_col=0)
    for g in ["Vps13a", "Plxna4", "Zbtb16", "Fkbp5", "Ddx5", "Tcf4", "Prdm16", "Bdnf", "Hes1", "Klf8", "Nr2f2", "Meis2", "Ano2"]:
        if g in t.index:
            r = t.loc[g]
            named[g] = {"log2FC": round(float(r["log2FoldChange"]), 3),
                        "padj": None if pd.isna(r["padj"]) else float(f"{r['padj']:.3g}"),
                        "pvalue": None if pd.isna(r["pvalue"]) else float(f"{r['pvalue']:.3g}")}
        else:
            named[g] = "absent"
case.write_json("named_gene_check.json", named, role="named_gene_check")
caveats = ["Whole-hippocampus pseudobulk mixes within-cell-type expression changes with cell-composition shifts (paper: InN2 lost, ExN11 gained); it is not the paper's per-cluster estimand.",
           "DoubletFinder and cluster 22-24 removal not reproduced; paper's batch latent variable unavailable.",
           "Paper reports no DEG significance rule and no per-cluster DEG counts in text; count comparison is not possible."]
paper_dirs = {"Vps13a": "up", "Plxna4": "up", "Zbtb16": "up", "Fkbp5": "up", "Ddx5": "down", "Tcf4": "down", "Prdm16": "down"}
for g, d in paper_dirs.items():
    v = named.get(g)
    if isinstance(v, dict):
        ours = "up" if v["log2FC"] > 0 else "down"
        if ours != d:
            caveats.append(f"{g}: paper reports {d} in exercise (cluster-level); whole-tissue pseudobulk log2FC={v['log2FC']} ({ours}), padj={v['padj']}.")
case.decide("study", final={
    "route": "declared_deviation",
    "deviation": "per-cluster MAST (paper) -> whole-hippocampus per-mouse pseudobulk DESeq2; no cell labels deposited",
    "paper_counts": "not reported in text (Fig. 4A/B UpSet bars; Supplementary Table 16 unavailable)",
    "our_counts": {"applied_padj<0.05": counts_applied.get("n_significant"),
                   "up": counts_applied.get("n_up"), "down": counts_applied.get("n_down")},
    "named_genes": named, "caveats": caveats,
}, evidence=[paper] + ([deg_item] if deg is not None else []), paper={"locator": "S3.4.p1"}, confidence="medium",
    reasoning="Valid exercise contrast at mouse level, run as declared deviation from the paper's per-cluster design.")

print(json.dumps({"applied": counts_applied, "named": named}, indent=1, default=str))
print(case.finish(n_deg=counts_applied.get("n_significant"), deg_sanity=counts_applied.get("deg_sanity")))
print(run.finish())
