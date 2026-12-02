"""Build a log2, quantile-normalized, gene-level matrix from GSE175622 Agilent FE files.

Usage: python -I prep_agilent_matrix.py <GSE175622_RAW.tar> <out_dir>

Steps (method decisions recorded in the case spec):
- read gProcessedSignal (FE background-subtracted, detrended) for ControlType == 0 features;
- probes detected (gIsWellAboveBG == 1) in >= 3 arrays are kept;
- log2(signal), quantile normalization across arrays (limma normalizeBetweenArrays default for single-channel);
- replicate probes averaged per ProbeName, then probes mapped to GeneName from the
  GPL13912 annotation in the tar; probes without a gene symbol dropped; multi-probe genes
  collapsed to the probe with the highest mean expression.
Writes probe-level and gene-level CSVs plus slide/array columns parsed from the file names.
"""
import gzip
import io
import re
import sys
import tarfile
from pathlib import Path

import numpy as np
import pandas as pd


def read_fe(raw: bytes) -> pd.DataFrame:
    lines = gzip.decompress(raw).decode("latin1").splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith("FEATURES\t"))
    header = lines[start].split("\t")
    rows = [l.split("\t") for l in lines[start + 1:] if l.startswith("DATA\t")]
    df = pd.DataFrame(rows, columns=header)
    df = df[df["ControlType"].astype(int) == 0]
    return pd.DataFrame({
        "probe": df["ProbeName"].values,
        "signal": df["gProcessedSignal"].astype(float).values,
        "well": df["gIsWellAboveBG"].astype(int).values,
    })


def quantile_normalize(m: pd.DataFrame) -> pd.DataFrame:
    ranks = m.rank(method="first").astype(int) - 1
    sorted_mean = np.sort(m.values, axis=0).mean(axis=1)
    out = m.copy()
    for c in m.columns:
        out[c] = sorted_mean[ranks[c].values]
    return out


def main(tar_path: str, out_dir: str) -> None:
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    t = tarfile.open(tar_path)
    sig, well, info = {}, {}, []
    annot = None
    for m in t.getmembers():
        raw = t.extractfile(m).read()
        if m.name.startswith("GPL13912"):
            txt = gzip.decompress(raw).decode("latin1")
            body = "\n".join(l for l in txt.splitlines() if not l.startswith(("^", "#", "!")))
            annot = pd.read_csv(io.StringIO(body), sep="\t", dtype=str)
            continue
        gsm = m.name.split("_")[0]
        mt = re.search(r"_(\d{12})_S001_.*_(\d)_(\d)\.txt\.gz$", m.name)
        info.append({"gsm": gsm, "slide": mt.group(1), "array": f"{mt.group(2)}_{mt.group(3)}"})
        fe = read_fe(raw).groupby("probe").agg(signal=("signal", "mean"), well=("well", "max"))
        sig[gsm] = fe["signal"]
        well[gsm] = fe["well"]
    S = pd.DataFrame(sig)
    W = pd.DataFrame(well)
    keep = (W == 1).sum(axis=1) >= 3
    S = S[keep]
    L = np.log2(S.clip(lower=1.0))
    Q = quantile_normalize(L)
    Q.index.name = "ProbeName"
    Q.to_csv(out / "GSE175622_probe_log2_qnorm.csv")
    pd.DataFrame(info).to_csv(out / "GSE175622_slide_info.csv", index=False)

    # annotation: find the probe and gene symbol columns
    pcol, gcol = "NAME", "GENE_SYMBOL"
    amap = annot.dropna(subset=[pcol]).drop_duplicates(pcol).set_index(pcol)[gcol].dropna()
    amap = amap[amap.str.strip() != ""]
    G = Q.loc[Q.index.intersection(amap.index)].copy()
    G["gene"] = amap.reindex(G.index).values
    G["mean"] = G.drop(columns="gene").mean(axis=1)
    G = G.sort_values("mean", ascending=False).drop_duplicates("gene")
    G = G.drop(columns="mean").set_index("gene")
    G.index.name = "gene"
    G.to_csv(out / "GSE175622_gene_log2_qnorm.csv")
    print(f"probes total={len(W)}, detected kept={int(keep.sum())}, genes={len(G)}, "
          f"annot cols={list(annot.columns)[:8]}, pcol={pcol}, gcol={gcol}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
