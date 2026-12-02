import sys, pathlib; sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())))  # repository root
import json, shutil
import pandas as pd
from tools import native

RUN = pathlib.Path(__file__).resolve().parents[1]
PAPER_MD = r"E:\agent\mwangLab\test\experiments\paper_screen_20261124\multi_a\papers\PMC8761012.paper.md"
PAPER_JSON = PAPER_MD.replace(".paper.md", ".paper.json")
DATA = pathlib.Path(r"E:\agent\mwangLab_pdf\data\GSE175410")
META = DATA / "GSE175410_metadata.csv"
TAR = DATA / "GSE175410_RAW.tar"
BUILD = RUN / "case_01_build"
BETA = BUILD / "GSE175410_beta_cov10_all.csv"

native.enable_native_mode()
run = native.RunRecorder(RUN, request=("GSE175410 (RRBS methylation) for PMID 34932867: how late-life exercise "
                                       "(PoWeR) affects skeletal muscle methylation as the paper intends"),
                         platform_name="claude-code", decision_maker="claude-sonnet-5-5 (agent session)",
                         case_ids=["case_01"])
case = run.case("case_01", accession="GSE175410")
# keep the beta assembly next to the case
dst = case.dir / "beta_build"
if not dst.exists():
    shutil.copytree(BUILD, dst)
BETA = dst / BETA.name
paper = case.add_input(PAPER_MD, "paper")
paper_json = case.add_input(PAPER_JSON, "paper")
meta = case.add_input(META, "metadata")
script = case.add_input(RUN / "scripts" / "build_beta.py", "user", label="beta assembly script")
beta = case.add_output(BETA, "beta_matrix_cov10_all_samples")
build_rep = case.add_output(dst / "beta_build_report.json", "beta_build_report")

PAPER_THR = {"metric": "FDR", "adjustment": "BH", "cutoff": 0.05, "effect_metric": None, "effect_cutoff": None,
             "inclusive": False, "source_locator": "FIG1"}

# 1 paper_reconstruction
recon = {
    "accessions": ["GSE175410"],
    "assay": "RRBS (Bismark), mouse skeletal muscle; plus targeted methylation and DNAge (not deposited as matrices)",
    "groups": {"young": "4 mo sedentary, n=5", "oldsed": "24 mo sedentary, n=5",
               "oldex": "24 mo, PoWeR wheel running 22-24 mo, n=5"},
    "sample_inclusion": "all 15; one aberrantly young sedentary mouse explicitly kept (S2.p5)",
    "primary_estimand": ("effect of late-life PoWeR exercise on age-associated CpG methylation; paper tests each aged "
                         "group against young in one GLM over all 3 groups and reads exercise as attenuation; "
                         "direct exercise estimand = aged PoWeR vs aged sedentary"),
    "planned_contrasts": ["grp_oldsed_vs_young (aging, FDR<0.05; S2.p1)",
                          "grp_oldex_vs_young (aged PoWeR vs young; S2.p2)",
                          "grp_oldex_vs_oldsed (direct exercise effect; DNAge t-test only in paper, FIG2)"],
    "repeated_measure_unit": "none (one muscle per mouse)",
    "method": "generalized linear model accounting for all groups, BH FDR (FIG1 legend); per Park 2014 / Wen 2021 (methylSig-type)",
    "coverage_filter": "not stated for nuclear CpGs; >=10x in each animal stated for mtDNA (S2.p4)",
    "paper_threshold": PAPER_THR,
    "paper_counts": {"oldsed_vs_young_promoter_CpG": "103 hypo / 762 hyper (S2.p1)",
                     "oldsed_vs_young_exon_CpG": "68 hypo / 864 hyper", "oldsed_vs_young_intron_CpG": "271 hypo / 2261 hyper",
                     "oldsed_vs_young_rDNA_CpG": "360 (15 hypo / 345 hyper) (S2.p4)",
                     "oldex_vs_young_rDNA_unique": "85 unique sites (78 hyper) (S2.p4)",
                     "mtDNA": "33 CpGs >=10x in each animal, none altered (S2.p4)",
                     "oldex_vs_oldsed": "not reported per CpG"},
    "tissue": "paper: gastrocnemius (S2.p1); GEO: tibialis anterior",
}
case.write_json("paper_reconstruction.json", recon)
case.decide("paper_reconstruction", final=recon, evidence=[paper, paper_json], paper={"locator": "S2.p1"},
            reasoning="Three groups n=5; paper's GLM over all groups with BH FDR<0.05, contrasts vs young; exercise effect read as attenuation.",
            confidence="high")
case.write_json("paper_data_discrepancies.json", [
    {"item": "muscle", "paper": "gastrocnemius (S2.p1, FIG1)", "data": "tibialis anterior (GEO source_name, treatment_protocol)",
     "impact": "does not change estimand or design; same 3x5 design; recorded, not resolvable from data"},
    {"item": "region annotation", "paper": "counts by promoter/exon/intron/CpG island",
     "data": "no CpG-to-gene annotation available in repo", "impact": "only genome-wide, rDNA and mtDNA counts comparable"}])

# 2 ownership
case.decide("ownership", final={"accession": "GSE175410", "matrix_file": str(TAR) + " (15 Bismark .cov.gz)",
                                "metadata_file": str(META), "owned": True},
            evidence=[meta, paper], paper={"locator": "DA.p1"},
            reasoning=("Paper names GSE175410 (DA.p1). Series has 15 RRBS samples Young/Old Sedentary/Old Exercise x5, matching "
                       "N=5 per group, 4mo/24mo and PoWeR 22-24mo. Tissue label differs (TA vs gastrocnemius) -> medium."),
            confidence="medium")

# 3 alignment (+ beta assembly)
b = pd.read_csv(BETA, index_col=0, nrows=5)
m = pd.read_csv(META, index_col=0)
aln = native.align_to_metadata(BETA, META, case.dir / "aligned")
aligned_meta = aln["outputs"]["aligned_metadata"]["path"]
derived = native.derive_columns(aligned_meta, case.dir / "aligned" / "design_metadata.csv",
                                patterns={"grp": ("title", r"^(\w+ \w+) \d+$")},
                                recode={"grp": {"Young Sedentary": "young", "Old Sedentary": "oldsed", "Old Exercise": "oldex"}})
design_csv = case.dir / "aligned" / "design_metadata.csv"
dm = case.add_output(design_csv, "design_metadata")
case.decide("alignment", final={"method": aln["method"], "n_aligned": aln["n_aligned"], "n_metadata": aln["n_metadata"],
                                "coverage": aln["coverage"], "derived": derived,
                                "matrix_assembly": "beta=meth/(meth+unmeth) from Bismark .cov; CpGs with >=10 reads in all 15 samples (scripts/build_beta.py)"},
            evidence=[beta, meta, script, build_rep, dm],
            reasoning="Columns named by GSM parsed from each .cov file name; exact match to metadata index. grp from title.",
            confidence="high")

# 4 matrix
prof = native.profile_matrix(BETA)
case.write_json("matrix_profile.json", prof)
build = json.loads((dst / "beta_build_report.json").read_text())
case.decide("matrix", final={"matrix_type": "beta", "recommended_method": "limma on M-values",
                             "n_sites": build["n_sites"], "coverage_filter": ">=10 reads in every sample",
                             "profile_summary": {k: prof.get(k) for k in ("min", "max", "n_missing", "type_candidates") if k in prof}},
            evidence=[beta, build_rep], paper={"locator": "S2.p4"},
            reasoning=("Bismark .cov gives methylated/unmethylated counts per CpG; beta in [0,1]. The >=10x-in-every-animal filter "
                       "is the paper's stated rule for mtDNA and yields exactly 33 mtDNA (AY172335.1) CpGs, as the paper reports."),
            confidence="high")

# 5 design
dmeta = pd.read_csv(design_csv, index_col=0)
rep, suit_item, suit = case.suitability(matrix_type="beta", metadata=dmeta, factors=["grp"], organism="Mouse",
                                        references={"grp": "young"},
                                        planned=["grp_oldsed_vs_young", "grp_oldex_vs_young", "grp_oldex_vs_oldsed"])
print("suitability", suit, [c["name"] for c in rep["comparisons"]])
comps = rep["comparisons"]
case.decide("design", final={"analysis_type": "multilevel", "formula": "~ 0 + grp",
                             "contrasts": [{"name": "grp_oldex_vs_oldsed", "role": "primary exercise estimand"},
                                           {"name": "grp_oldsed_vs_young", "role": "paper planned (aging)"},
                                           {"name": "grp_oldex_vs_young", "role": "paper planned (aged PoWeR vs young)"}],
                             "suitability": suit},
            evidence=[dm, suit_item, paper], paper={"locator": "FIG1"},
            candidates=[{"value": "two-arm oldex vs oldsed only", "reason_rejected": "paper fits one GLM over all groups"},
                        {"value": "group x age factors", "reason_rejected": "not crossed (no young exercise); single 3-level factor"}],
            reasoning="One 3-level factor fitted on all 15 samples as in the paper; exercise effect = oldex - oldsed, paper contrasts vs young also run.",
            confidence="high")

# 6 covariance
conf = native.confounding_report(dmeta, "grp", [])
case.decide("covariance", final={"status": "not_required", "blocking_terms": [], "covariates": [],
                                 "confounding": conf},
            evidence=[dm, meta], reasoning="Independent mice, one sample each; no batch/sex column in metadata (all constant).",
            confidence="high")

# 7 method
case.decide("method", final={"method": "limma (joint model, moderated t) on M-values", "matrix_type": "beta",
                             "transform": "beta-to-M", "formula": "~ 0 + grp",
                             "paper_route": {"method": "GLM over all groups on per-CpG methylated/total counts (Park 2014 methylSig-type)",
                                             "status": "blocked", "reason": "no count-based methylation GLM executor in repository"}},
            evidence=[beta, paper], paper={"locator": "FIG1"},
            reasoning="limma on M-values is the validated methylation route; declared deviation from the paper's count GLM.",
            confidence="medium")

# 8 threshold
applied = dict(PAPER_THR)
case.decide("threshold", final={"paper_threshold": PAPER_THR, "threshold_source": "paper_on_deviation_route",
                                "applied_threshold": applied,
                                "deviation_note": "same BH FDR<0.05 rule applied to limma p-values instead of the paper's GLM p-values"},
            evidence=[paper], paper={"locator": "FIG1"}, reasoning="Paper: BH FDR alpha 0.05, no effect cutoff.",
            confidence="high")

# 9 execution
mv = case.dir / "results" / "GSE175410_mvalues.csv"
mv.parent.mkdir(parents=True, exist_ok=True)
conv = native.beta_to_m(BETA, mv)
results = {}
try:
    out = native.call_tool("tools.joint_contrasts:run_joint_limma", expression_csv=str(mv), metadata_csv=str(design_csv),
                           comparisons=[c for c in comps if c["name"] in ("grp_oldsed_vs_young", "grp_oldex_vs_young", "grp_oldex_vs_oldsed")],
                           output_dir=str(case.dir / "results" / "joint"))
    case.write_json("results/joint_out.json", out)
    for deg in native.deg_outputs(case.dir / "results" / "joint"):
        t = native.apply_threshold(deg, metric="padj", cutoff=0.05, effect_cutoff=None)
        d = pd.read_csv(deg, index_col=0)
        sig = d[d["padj"] < 0.05]
        chrom = sig.index.str.split(":").str[0]
        results[pathlib.Path(deg).name] = {
            "n_sig": t["n_significant"], "deg_sanity": t.get("deg_sanity"),
            "hyper": int((sig["log2FoldChange"] > 0).sum()), "hypo": int((sig["log2FoldChange"] < 0).sum()),
            "rDNA_sig": int((chrom == "BK000964.3").sum()),
            "rDNA_hyper": int(((chrom == "BK000964.3") & (sig["log2FoldChange"] > 0)).sum()),
            "mtDNA_sig": int((chrom == "AY172335.1").sum()), "n_tested": int(len(d))}
        case.add_output(deg, "deg_table")
    case.write_json("results/threshold_counts.json", results)
    case.decide("execution", final={"method": "limma joint model on M-values", "outputs": list(results),
                                    "counts": results, "beta_to_m": conv},
                evidence=[beta, dm], reasoning="Executed run_joint_limma; counts with paper rule.",
                confidence="high", execution_status="completed")
    ok = True
except native.NativeToolError as e:
    case.decide("execution", final={"method": "limma joint model on M-values", "execution_error": str(e)},
                evidence=[beta, dm], reasoning="executor failed", confidence="high", execution_status="failed")
    ok = False

# 10 enrichment: refused (CpG IDs without a region-to-gene annotation)
case.decide("enrichment", final={"method": "ORA (paper: pathway analysis of hypermethylated-promoter genes)",
                                 "gene_sets": "not applicable", "organism": "Mouse", "feature_id_type": "CpG (chrom:pos, GRCm39 GenBank names)"},
            evidence=[paper], paper={"locator": "S2.p1"}, decision_status="refused",
            stop_reason="CpG IDs need a CpG-to-promoter/gene annotation (GRCm39 TSS) that the repository does not provide",
            reasoning="No region-to-gene rule available.", confidence="high")

# 11 study
case.decide("study", final={"route": "declared_deviation",
                            "paper_counts": recon["paper_counts"],
                            "our_counts": results,
                            "caveats": ["limma on M-values instead of paper's count GLM",
                                        "no promoter/exon/intron annotation: paper's region-level counts not reproducible",
                                        "GEO tissue = tibialis anterior vs paper gastrocnemius",
                                        "methylation, not gene expression: no expression estimand in this dataset"]},
            evidence=[paper] + ([case.evidence_item("tool_output:" + n) for n in []]), reasoning="see HANDBACK.md",
            confidence="medium", execution_status="completed" if ok else "failed")
prim = results.get(next((k for k in results if "oldex_vs_oldsed" in k), ""), {})
print(json.dumps(results, indent=2))
case.finish(n_deg=prim.get("n_sig"), deg_sanity=prim.get("deg_sanity"))
print(run.finish())
