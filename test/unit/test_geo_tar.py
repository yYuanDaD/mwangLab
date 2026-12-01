"""RAW.tar merging (STAR ReadsPerGene, plain tables) and multi-sheet Excel conversion.

From the 2026-10-19 large-run pilot: GSE208639 shipped STAR ReadsPerGene tables in its
_RAW.tar, which no helper could merge, and a 4-sheet edgeR workbook of which only the first
sheet survived download.
"""
import gzip
import io
import os
import tarfile

import pandas as pd

from tools import native
from tools.geo_tools import excel_to_csvs
from tools.omics_semantics import choose_star_strand, read_star_reads_per_gene

GENES = [f"ENSG{i:011d}" for i in range(60)]


def _star(forward_scale: float, reverse_scale: float, seed: int) -> str:
    rows = ["N_unmapped\t100\t100\t100", "N_multimapping\t50\t50\t50",
            "N_noFeature\t10\t900\t20", "N_ambiguous\t5\t1\t1"]
    for i, g in enumerate(GENES):
        base = (i * 37 + seed) % 200
        rows.append(f"{g}\t{base}\t{int(base * forward_scale)}\t{int(base * reverse_scale)}")
    return "\n".join(rows) + "\n"


def _tar(path: str, members: dict) -> None:
    with tarfile.open(path, "w") as t:
        for name, text in members.items():
            data = gzip.compress(text.encode()) if name.endswith(".gz") else text.encode()
            info = tarfile.TarInfo(name)
            info.size = len(data)
            t.addfile(info, io.BytesIO(data))


def test_read_star_and_choose_strand(tmp_path):
    p = tmp_path / "GSM1_S1.ReadsPerGene.out.tab"
    p.write_text(_star(0.05, 0.95, 1))
    t = read_star_reads_per_gene(str(p))
    assert list(t.columns) == ["unstranded", "forward", "reverse"] and len(t) == len(GENES)
    assert "N_unmapped" not in t.index
    assert choose_star_strand([t]).column == "reverse"
    p2 = tmp_path / "u.tab"
    p2.write_text(_star(0.5, 0.48, 2))
    assert choose_star_strand([read_star_reads_per_gene(str(p2))]).column == "unstranded"
    p3 = tmp_path / "m.tab"
    p3.write_text(_star(0.7, 0.3, 3))
    assert choose_star_strand([read_star_reads_per_gene(str(p3))]).column is None   # ratio ~2.3
    q = tmp_path / "plain.txt"
    q.write_text("gene\tcount\nG1\t3\n")
    assert read_star_reads_per_gene(str(q)) is None


def test_merge_raw_tar_star(tmp_path):
    d = tmp_path / "GSE208639"
    d.mkdir()
    _tar(str(d / "GSE208639_RAW.tar"), {
        f"GSM{i}_P{i}.ReadsPerGene.out.tab.gz": _star(0.04, 0.96, i) for i in range(4)})
    res = native.merge_raw_tar(d)
    assert res["n_samples"] == 4 and res["n_genes"] == len(GENES), res
    assert res["samples"] == [f"GSM{i}_P{i}" for i in range(4)], res["samples"]
    merged = pd.read_csv(res["output"], index_col=0)
    star0 = read_star_reads_per_gene(str(d / "_unpacked" / "GSM0_P0.ReadsPerGene.out.tab.gz"))
    assert (merged["GSM0_P0"] == star0["reverse"]).all()


def test_merge_raw_tar_plain_counts(tmp_path):
    d = tmp_path / "GSE1"
    d.mkdir()
    table = "gene\tcount\n" + "".join(f"{g}\t{i}\n" for i, g in enumerate(GENES))
    _tar(str(d / "GSE1_RAW.tar"), {"GSM1_a.txt.gz": table, "GSM2_b.txt.gz": table})
    res = native.merge_raw_tar(d)
    assert res["samples"] == ["GSM1_a", "GSM2_b"] and res["n_genes"] == len(GENES)


def test_merge_raw_tar_headerless_htseq(tmp_path):
    """GSE232510: header-less HTSeq files lost their first gene to the header, and the
    __no_feature/__ambiguous summary rows were merged as genes."""
    d = tmp_path / "GSE2"
    d.mkdir()
    table = "".join(f"{g}\t{i + 1}\n" for i, g in enumerate(GENES)) + "__no_feature\t2300000\n__ambiguous\t500\n"
    _tar(str(d / "GSE2_RAW.tar"), {"GSM1_a.txt.gz": table, "GSM2_b.txt.gz": table})
    res = native.merge_raw_tar(d)
    merged = pd.read_csv(res["output"], index_col=0)
    assert list(merged.index) == GENES, merged.index[:3]


def test_merge_raw_tar_plain_counts_unchanged(tmp_path):
    """Normal case: one count column per GSM file, same genes -> same matrix, no warnings."""
    d = tmp_path / "GSE3"
    d.mkdir()
    a = "gene\tcount\n" + "".join(f"{g}\t{i}\n" for i, g in enumerate(GENES))
    b = "gene\tcount\n" + "".join(f"{g}\t{2 * i}\n" for i, g in enumerate(GENES))
    _tar(str(d / "GSE3_RAW.tar"), {"GSM1_a.txt.gz": a, "GSM2_b.txt.gz": b})
    res = native.merge_raw_tar(d)
    merged = pd.read_csv(res["output"], index_col=0)
    assert list(merged.index) == GENES and list(merged.columns) == ["GSM1_a", "GSM2_b"]
    assert merged["GSM2_b"].tolist() == [2 * i for i in range(len(GENES))]
    assert res["warnings"] == [] and res["merge_report"]["status"] == "merged", res["warnings"]
    assert res["feature_level"] == "gene_or_unknown" and res["merge_report"]["skipped"] == []


def test_merge_raw_tar_duplicate_symbols_keyed_on_transcript_id(tmp_path):
    """GSE283250: Gene symbol first, unique Transcript ID second; keep-first lost 10,116 rows."""
    d = tmp_path / "GSE283250"
    d.mkdir()
    rows = [("Gapdh", "NM_001", 5), ("Gapdh", "NM_002", 7), ("Actb", "NM_003", 9), ("Myh1", "NM_004", 1)]
    t = "Gene symbol\tTranscript ID\tlib\n" + "".join(f"{g}\t{tx}\t{c}\n" for g, tx, c in rows)
    _tar(str(d / "GSE283250_RAW.tar"), {"GSM1_a.txt.gz": t, "GSM2_b.txt.gz": t})
    res = native.merge_raw_tar(d)
    merged = pd.read_csv(res["output"], index_col=0)
    assert list(merged.index) == ["NM_001", "NM_002", "NM_003", "NM_004"]
    assert merged["GSM1_a"].tolist() == [5, 7, 9, 1]
    dup = res["merge_report"]["duplicate_ids"]["GSM1_a.txt.gz"]
    assert dup == {"n_duplicated": 1, "column": "Gene symbol", "resolution": "keyed_on:Transcript ID"}
    assert res["feature_level"] == "transcript"   # RefSeq NM_ IDs are not gene-level
    assert any("duplicated feature IDs" in w for w in res["warnings"])


def test_merge_raw_tar_duplicate_ids_kept_not_dropped_or_summed(tmp_path):
    d = tmp_path / "GSE4"
    d.mkdir()
    t = "gene\tcount\nG1\t3\nG2\t4\nG1\t10\nG3\t1\n"
    _tar(str(d / "GSE4_RAW.tar"), {"GSM1_a.txt": t, "GSM2_b.txt": t})
    res = native.merge_raw_tar(d)
    merged = pd.read_csv(res["output"], index_col=0)
    assert list(merged.index) == ["G1", "G2", "G1#2", "G3"] and merged["GSM1_a"].tolist() == [3, 4, 10, 1]
    assert res["merge_report"]["duplicate_ids"]["GSM1_a.txt"]["n_duplicated"] == 1


def test_merge_raw_tar_cufflinks_fpkm_duplicates_not_summed(tmp_path):
    d = tmp_path / "GSE5"
    d.mkdir()
    head = "tracking_id\tgene_short_name\tlocus\tlength\tcoverage\tFPKM\tFPKM_conf_lo\tFPKM_conf_hi\n"
    t = head + "G1\tA\tchr1:1-9\t-\t-\t1.5\t0.5\t2.5\nG1\tA\tchr2:1-9\t-\t-\t2.5\t0.5\t3.5\nG2\tB\tchr3:1-9\t-\t-\t4.0\t1.0\t5.0\n"
    _tar(str(d / "GSE5_RAW.tar"), {"GSM1.genes.fpkm_tracking.txt": t, "GSM2.genes.fpkm_tracking.txt": t})
    res = native.merge_raw_tar(d)
    assert res["output"].endswith("_FPKM.csv")
    merged = pd.read_csv(res["output"], index_col=0)
    assert merged.loc["G1", "GSM1.genes.fpkm_tracking"] == 1.5 and merged.loc["G1#2", "GSM1.genes.fpkm_tracking"] == 2.5


def test_merge_raw_tar_refuses_low_overlap_assays(tmp_path):
    """GSE188236: long-RNA and small-RNA members were outer-joined and zero-filled."""
    import pytest
    d = tmp_path / "GSE188236"
    d.mkdir()
    long_rna = "gene\tcount\n" + "".join(f"{g}\t{i}\n" for i, g in enumerate(GENES))
    small = "gene\tcount\n" + "".join(f"mmu-miR-{i}\t{i}\n" for i in range(10))
    _tar(str(d / "GSE188236_RAW.tar"), {"GSM1_long.txt": long_rna, "GSM2_long.txt": long_rna,
                                        "GSM3_small.txt": small, "GSM4_small.txt": small})
    from tools.geo_tar import merge_geo_tar
    out, report = merge_geo_tar(str(d))
    assert out is None and report["status"] == "refused_low_overlap"
    assert [g["members"] for g in report["feature_groups"]] == [["GSM1_long", "GSM2_long"], ["GSM3_small", "GSM4_small"]]
    assert not (d / "GSE188236_merged_from_tar.csv").exists()
    with pytest.raises(native.NativeToolError, match="refused_low_overlap"):
        native.merge_raw_tar(d)


def test_merge_raw_tar_reports_missing_features_and_skipped_members(tmp_path):
    d = tmp_path / "GSE6"
    d.mkdir()
    full = "gene\tcount\n" + "".join(f"{g}\t{i + 1}\n" for i, g in enumerate(GENES))
    part = "gene\tcount\n" + "".join(f"{g}\t{i + 1}\n" for i, g in enumerate(GENES[:-3]))
    _tar(str(d / "GSE6_RAW.tar"), {"GSM1_a.txt": full, "GSM2_b.txt": part, "GSM3_c.bed.gz": "chr1\t1\t2\n"})
    res = native.merge_raw_tar(d)
    rep = res["merge_report"]
    assert rep["missing_features"] == {"GSM2_b": 3} and rep["n_zero_filled_cells"] == 3
    assert rep["skipped"] == [{"member": "GSM3_c.bed.gz", "reason": "unsupported_member_type"}]
    assert any("filled with 0" in w for w in res["warnings"]) and any("GSM3_c.bed.gz" in w for w in res["warnings"])


def test_merge_raw_tar_flags_salmon_transcripts(tmp_path):
    d = tmp_path / "GSE7"
    d.mkdir()
    sf = "Name\tLength\tEffectiveLength\tTPM\tNumReads\n" + "".join(
        f"ENSMUST{i:011d}.1\t1000\t800.5\t{i * 0.5}\t{i}.0\n" for i in range(20))
    _tar(str(d / "GSE7_RAW.tar"), {"GSM1_quant.sf.gz": sf, "GSM2_quant.sf.gz": sf})
    res = native.merge_raw_tar(d)
    assert res["feature_level"] == "transcript" and any("NOT gene-level" in w for w in res["warnings"])


def test_excel_every_sheet_kept(tmp_path):
    x = tmp_path / "GSE208639_edgeR_output.xlsx"
    with pd.ExcelWriter(x) as w:
        for name in ("Post vs Pre", "Pre vs Ctrl", "Per patient", "Counts"):
            pd.DataFrame({"gene": ["A", "B"], "v": [1, 2]}).to_excel(w, sheet_name=name, index=False)
    out = excel_to_csvs(str(x))
    names = [os.path.basename(p) for p in out]
    assert names == ["GSE208639_edgeR_output.csv", "GSE208639_edgeR_output__Pre_vs_Ctrl.csv",
                     "GSE208639_edgeR_output__Per_patient.csv", "GSE208639_edgeR_output__Counts.csv"], names
    assert x.exists()


def test_gsea_rat_uses_mouse_hallmark_by_symbol(tmp_path, monkeypatch):
    """Rat has no MSigDB collection: rat symbols are ranked against mh.all (10 rat papers
    in the 47-paper list)."""
    from tools import enrichment_tools as et
    seen = {}

    def fake_gmt(category, dbver):
        seen["gmt"] = (category, dbver)
        return {"HALLMARK_A": [f"Gene{i}" for i in range(40)], "HALLMARK_B": [f"Gene{i}" for i in range(40, 90)]}

    class Res:
        res2d = pd.DataFrame({"Term": ["HALLMARK_A", "HALLMARK_B"], "NES": [1.5, -1.2],
                              "NOM p-val": [0.01, 0.02], "FDR q-val": [0.05, 0.1]})

    monkeypatch.setattr(et, "_get_hallmark_gmt", fake_gmt)
    monkeypatch.setattr(et.gp, "prerank", lambda **kw: Res())
    deg = tmp_path / "DEG_rat.csv"
    pd.DataFrame({"stat": [float(i % 17 - 8) for i in range(200)]},
                 index=[f"Gene{i}" for i in range(200)]).to_csv(deg)
    out = et.run_gsea_analysis.invoke({"deg_csv": str(deg), "organism": "Rat", "output_dir": str(tmp_path)})
    assert seen["gmt"] == ("mh.all", "2024.1.Mm"), seen
    assert "matched to mouse Hallmark by symbol: 90/90" in out, out
    assert et._ORGANISM_GENE_SETS["Rat"] == et._ORGANISM_GENE_SETS["Mouse"]


def test_tmm_recovers_composition_shift():
    """10% of genes 8x up in one group: library-size scaling alone mis-scales the rest by
    ~1.66x; TMM brings unchanged genes back to ~1 (edgeR calcNormFactors algorithm)."""
    import numpy as np
    from tools.de_common import tmm_factors
    rng = np.random.default_rng(1)
    mu = rng.gamma(2, 50, 2000)
    up = mu.copy()
    up[:200] *= 8
    x = pd.concat([pd.DataFrame({f"a{i}": rng.poisson(mu) for i in range(4)}),
                   pd.DataFrame({f"b{i}": rng.poisson(up) for i in range(4)})], axis=1)
    f = tmm_factors(x)
    assert abs(np.exp(np.log(f).mean()) - 1) < 1e-9
    eff = x.sum() * f
    ratio = (x.iloc[200:, :4] / eff[:4]).mean(axis=1).sum() / (x.iloc[200:, 4:] / eff[4:]).mean(axis=1).sum()
    assert abs(ratio - 1) < 0.05, ratio
    same = pd.DataFrame({f"s{i}": rng.poisson(mu) for i in range(4)})
    assert (tmm_factors(same) - 1).abs().max() < 0.05
