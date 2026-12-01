"""limma-voom differential expression for RAW counts — backed by R's canonical limma::voom.

inmoose (the pure-Python limma/edgeR port used for run_limma_analysis / run_edger_analysis)
does NOT implement voom. Rather than hand-roll the voom precision-weight algorithm (and risk a
subtly-wrong reimplementation we can't validate against the reference), this tool calls R's
authoritative `limma::voom` via an Rscript subprocess (no rpy2 needed — just R on PATH).

Division of labour: Python does all the messy bits (read counts, drop annotation columns, the
sample-alignment cascade, group filtering, integer coercion) and writes two small temp CSVs;
the bundled tools/limma_voom.R runs DGEList -> calcNormFactors (TMM by default) -> voom ->
lmFit -> eBayes -> topTable and writes a DESeq2-compatible DEG CSV (log2FoldChange / padj /
pvalue / stat) which we move into place. The normalisation method, library sizes and
normalisation factors are written to a sidecar ``<DEG csv stem>.voom.json`` and stated in the
returned summary.

Requires R with the `limma` and `edgeR` Bioconductor packages (edgeR only for the
normalisation factors; ``normalization="none"`` works without it). If R/limma is unavailable
the tool returns a clear error (it does NOT crash the batch) — the caller can fall back to DESeq2 or edgeR.
"""

import json
import os
import shutil
import subprocess
import tempfile

import pandas as pd
from tools.tooling import tool

from tools.de_common import deg_filename, collapse_duplicate_genes
from tools.analysis_policy import (
    PolicyViolation, enforce_method_matrix_compatibility, numeric_matrix,
    select_valid_two_group_design,
)

_R_SCRIPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "limma_voom.R")

# edgeR::calcNormFactors methods accepted by limma_voom.R (canonical spelling).
_NORM_METHODS = {m.lower(): m for m in ("TMM", "TMMwsp", "RLE", "upperquartile", "none")}


def _normalize_method_name(normalization: str) -> str:
    """Return the canonical calcNormFactors method name, or raise ValueError."""
    key = str(normalization or "TMM").strip().lower()
    if key in ("", "default"):
        key = "tmm"
    if key not in _NORM_METHODS:
        raise ValueError(f"unknown normalization {normalization!r}; use one of "
                         f"{sorted(_NORM_METHODS.values())}")
    return _NORM_METHODS[key]


def _find_rscript() -> str:
    """Locate Rscript: BIOAGENT_RSCRIPT, then PATH, then standard install folders.

    Checked on every platform: Windows Program Files, macOS R.framework and
    Homebrew, and /usr/local or /opt on Linux.
    """
    configured = os.environ.get("BIOAGENT_RSCRIPT", "").strip()
    if configured and os.path.isfile(configured):
        return configured
    exe = shutil.which("Rscript") or shutil.which("Rscript.exe")
    if exe:
        return exe
    fixed = ("/Library/Frameworks/R.framework/Resources/bin/Rscript", "/opt/homebrew/bin/Rscript",
             "/usr/local/bin/Rscript", "/usr/bin/Rscript", "/opt/R/bin/Rscript")
    for path in fixed:
        if os.path.isfile(path):
            return path
    for base in (r"C:\Program Files\R", r"C:\Program Files (x86)\R"):
        if os.path.isdir(base):
            for root, _, files in os.walk(base):
                if "Rscript.exe" in files:
                    return os.path.join(root, "Rscript.exe")
    return ""


@tool
def run_limma_voom_analysis(
    counts_csv: str,
    metadata_csv: str,
    design_column: str,
    control_group: str,
    treatment_group: str,
    output_dir: str = "./output",
    normalization: str = "TMM",
    padj_cutoff: float = 0.05,
    lfc_cutoff: float = 1.0,
) -> str:
    """
    Run Differential Expression Analysis using limma-voom (R's canonical limma::voom +
    moderated t / empirical Bayes), for RAW integer counts.

    USE THIS TOOL for raw counts as an alternative to run_deseq2_analysis / run_edger_analysis.
    DO NOT use for log-scale matrices (CPM/FPKM/TPM/proteomics) — use run_limma_analysis there.
    Requires R with the `limma` package installed (calls Rscript under the hood).

    Args:
        counts_csv: Path to the raw counts CSV (rows=genes, cols=samples).
        metadata_csv: Path to the metadata CSV containing sample grouping (index=sample IDs).
        design_column: Metadata column to use as the design factor.
        control_group: Value in design_column for the control / baseline samples.
        treatment_group: Value in design_column for the treatment samples.
        output_dir: Directory to save the DEG CSV.
        normalization: edgeR::calcNormFactors method applied before voom. "TMM" (default, the
            standard limma-voom recipe), "TMMwsp", "RLE", "upperquartile", or "none" (raw
            library sizes; only to reproduce a paper that ran voom without normalisation).
        padj_cutoff: Adjusted p-value cutoff used for the up/down counts in the summary.
        lfc_cutoff: |log2FC| cutoff used for the up/down counts in the summary (0 = none).
            Cutoffs only affect the printed summary; the DEG CSV always holds every gene.
    """
    os.makedirs(output_dir, exist_ok=True)
    try:
        norm_method = _normalize_method_name(normalization)
    except ValueError as e:
        return f"limma-voom analysis failed. Error: {e}"

    rscript = _find_rscript()
    if not rscript:
        return ("limma-voom unavailable: Rscript not found on this system. limma-voom needs R with the "
                "limma package. Use run_deseq2_analysis or run_edger_analysis for raw counts instead.")
    if not os.path.isfile(_R_SCRIPT):
        return f"limma-voom unavailable: bundled R script missing at {_R_SCRIPT}."

    try:
        print("Loading data for limma-voom analysis...")
        counts_df = pd.read_csv(counts_csv, index_col=0, sep=None, engine="python")
        metadata_df = pd.read_csv(metadata_csv, index_col=0)

        # Drop entirely non-numeric columns (annotation columns some GEO files mix in).
        counts_df = numeric_matrix(counts_df, label="limma-voom counts matrix")
        counts_df = collapse_duplicate_genes(counts_df, "limma-voom")

        # Smart sample alignment (exact/substring/token-overlap/LLM) — same cascade as DESeq2/limma/edgeR.
        counts_cols = counts_df.columns.tolist()
        meta_index = metadata_df.index.tolist()
        exact_n = len(set(counts_cols).intersection(set(meta_index)))
        exact_required = max(1, (min(len(counts_cols), len(meta_index)) + 1) // 2)
        if exact_n < exact_required:
            print("Sample names do not match between counts and metadata. Attempting smart alignment...")
            from tools.llm_helpers import align_samples_with_llm_fallback
            mapping, method = align_samples_with_llm_fallback(counts_cols, metadata_df)
            if not mapping:
                return ("FATAL ERROR: sample names could not be matched (exact/substring/token-overlap/llm "
                        "all failed). Counts columns and metadata likely use different naming conventions.")
            metadata_df = metadata_df.rename(index=mapping)
            metadata_df = metadata_df[~metadata_df.index.duplicated(keep="first")]
            print(f"Aligned via {method}.")

        metadata_df, group_stats = select_valid_two_group_design(
            metadata_df, design_column=design_column, control_group=control_group,
            treatment_group=treatment_group, available_samples=counts_df.columns,
        )
        print(f"Sample distribution after filtering:\n{group_stats}")

        common = [s for s in metadata_df.index if s in counts_df.columns]
        if len(common) < 4:
            return (f"FATAL ERROR: only {len(common)} samples remain after alignment + group filtering. "
                    f"limma-voom needs at least 2 samples per group (4 total).")
        metadata_df = metadata_df.loc[common]
        counts_sub = counts_df[common]
        enforce_method_matrix_compatibility(counts_sub, method="limma-voom")
        counts_sub = counts_sub.astype(int)
        counts_sub = counts_sub.loc[(counts_sub != 0).any(axis=1)]
        n_genes, n_samples = counts_sub.shape
        print(f"Running limma-voom (R) on {n_samples} samples and {n_genes} genes "
              f"(normalization={norm_method})...")

        # Hand counts + a {sample -> group} table to R via temp CSVs.
        tmpdir = tempfile.mkdtemp(prefix="voom_")
        counts_tmp = os.path.join(tmpdir, "counts.csv")
        groups_tmp = os.path.join(tmpdir, "groups.csv")
        out_tmp = os.path.join(tmpdir, "deg.csv")
        counts_sub.to_csv(counts_tmp)
        pd.DataFrame({"group": metadata_df[design_column].astype(str)}).to_csv(groups_tmp)

        proc = subprocess.run(
            [rscript, _R_SCRIPT, counts_tmp, groups_tmp, control_group, treatment_group, out_tmp,
             norm_method],
            capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=600,
        )
        if proc.returncode != 0 or not os.path.isfile(out_tmp):
            tail = (proc.stderr or proc.stdout or "").strip()[-600:]
            return f"limma-voom (R) failed (exit {proc.returncode}). R said:\n{tail}"

        res = pd.read_csv(out_tmp, index_col=0)
        norm_tmp = out_tmp + ".norm.csv"
        norm_df = pd.read_csv(norm_tmp) if os.path.isfile(norm_tmp) else None
        shutil.rmtree(tmpdir, ignore_errors=True)

        output_file = os.path.join(output_dir, deg_filename(treatment_group, control_group))
        res.to_csv(output_file)

        padj_cut = float(padj_cutoff)
        lfc_cut = abs(float(lfc_cutoff))
        sig = res.dropna(subset=["padj", "log2FoldChange"])
        sig = sig[sig["padj"] < padj_cut]
        up = sig[sig["log2FoldChange"] > lfc_cut]
        down = sig[sig["log2FoldChange"] < -lfc_cut]
        n_p05 = int((res["pvalue"] < 0.05).sum())

        report = {
            "method": "limma-voom",
            "normalization": norm_method,
            "n_samples": int(n_samples),
            "n_genes": int(n_genes),
            "padj_cutoff": padj_cut,
            "lfc_cutoff": lfc_cut,
            "n_padj_below_cutoff": int(len(sig)),
            "n_up": int(len(up)),
            "n_down": int(len(down)),
            "n_pvalue_below_0.05": n_p05,
            "samples": norm_df.to_dict(orient="records") if norm_df is not None else None,
        }
        report_file = os.path.splitext(output_file)[0] + ".voom.json"
        with open(report_file, "w", encoding="utf-8") as fh:
            json.dump(report, fh, indent=2)

        nf_text = ""
        if norm_df is not None and "norm.factors" in norm_df:
            nf_text = (f" (norm factors {norm_df['norm.factors'].min():.3f}-"
                       f"{norm_df['norm.factors'].max():.3f})")
        lfc_text = f", |log2FC| > {lfc_cut:g}" if lfc_cut > 0 else ""
        return (f"limma-voom analysis completed successfully!\n"
                f"Results saved to: {output_file}\n"
                f"Normalization: {norm_method}{nf_text}; report: {report_file}\n"
                f"Genes with raw p < 0.05: {n_p05} of {len(res)}\n"
                f"Summary (padj < {padj_cut:g}{lfc_text}):\n"
                f"- Up-regulated genes: {len(up)}\n"
                f"- Down-regulated genes: {len(down)}")

    except PolicyViolation as e:
        return f"POLICY BLOCKED: {e}"
    except subprocess.TimeoutExpired:
        return "limma-voom (R) timed out after 600s."
    except Exception as e:
        print(f"Tool Error: {str(e)}")
        return f"limma-voom analysis failed. Error: {str(e)}"
