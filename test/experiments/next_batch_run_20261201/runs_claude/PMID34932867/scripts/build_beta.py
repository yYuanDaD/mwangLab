"""Assemble a CpG x sample beta matrix from GSE175410 Bismark .cov.gz files.

Deterministic data assembly (no statistics): beta = meth / (meth + unmeth) per CpG,
keeping CpGs with >= MIN_COV reads in every one of the 15 samples.
Bismark .cov columns: chr, start, end, pct_meth, n_meth, n_unmeth.
Usage: python build_beta.py <unpacked_dir> <out_dir>
"""
import sys, glob, os, re, json
import pandas as pd

MIN_COV = 10
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
files = sorted(glob.glob(os.path.join(src, "GSM*.cov.gz")))
assert len(files) == 15, files
beta, stats = None, {}
for f in files:
    gsm = re.match(r"(GSM\d+)_", os.path.basename(f)).group(1)
    d = pd.read_csv(f, sep="\t", header=None, names=["chr", "start", "end", "pct", "m", "u"],
                    dtype={"chr": str})
    n_all = len(d)
    d = d[(d.m + d.u) >= MIN_COV]
    s = pd.Series((d.m / (d.m + d.u)).values, index=d.chr + ":" + d.start.astype(str), name=gsm)
    s = s[~s.index.duplicated()]
    stats[gsm] = {"sites_total": n_all, f"sites_ge{MIN_COV}x": int(len(s))}
    beta = s.to_frame() if beta is None else beta.join(s, how="inner")
    print(gsm, n_all, len(s), "running intersect", len(beta), flush=True)
beta.index.name = "cpg"
beta.to_csv(os.path.join(out, f"GSE175410_beta_cov{MIN_COV}_all.csv"), float_format="%.5f")
chroms = beta.index.str.split(":").str[0].value_counts().to_dict()
json.dump({"min_cov_all_samples": MIN_COV, "n_sites": int(len(beta)), "per_sample": stats,
           "sites_per_chrom": chroms}, open(os.path.join(out, "beta_build_report.json"), "w"), indent=2)
print("final", beta.shape)
