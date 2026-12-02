"""Build matrices from the sample tables inside the GEO family SOFT files.

GSE161750: Clariom S SST-RMA log2 gene-level values (VALUE), transcript-cluster IDs mapped to
gene symbols from the platform SPOT_ID RefSeq text; multiple clusters per symbol averaged.
GSE244359: EPIC beta values (VALUE), written as is (beta->M is done by the runner transform).
Columns are GSM ids. Writes into <run_dir>/prep/.
"""
import gzip, re, sys, os
import pandas as pd

DATA = "E:/agent/mwangLab_pdf/data"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prep")
os.makedirs(OUT, exist_ok=True)


def parse(gse, want_platform=False):
    cols, plat = {}, {}
    cur, mode = None, None
    ids = None
    with gzip.open(f"{DATA}/{gse}/{gse}_family.soft.gz", "rt", encoding="utf-8", errors="replace") as f:
        vals = None
        for line in f:
            if line.startswith("^SAMPLE"):
                cur = line.split("=")[1].strip(); mode = None
            elif line.startswith("!platform_table_begin"):
                mode = "plat"; hdr = next(f).rstrip("\n").split("\t")
            elif line.startswith("!platform_table_end"):
                mode = None
            elif line.startswith("!sample_table_begin"):
                mode = "samp"; next(f); ids = []; vals = []
            elif line.startswith("!sample_table_end"):
                s = pd.Series(vals, index=ids, dtype="float64")
                if cur in cols: raise SystemExit("dup " + cur)
                cols[cur] = s; mode = None
            elif mode == "samp":
                a = line.rstrip("\n").split("\t")
                ids.append(a[0]); vals.append(float(a[1]) if len(a) > 1 and a[1] not in ("", "null") else float("nan"))
            elif mode == "plat" and want_platform:
                a = line.rstrip("\n").split("\t")
                plat[a[0]] = "\t".join(a[1:])
    return pd.DataFrame(cols), plat


def main():
    x, plat = parse("GSE161750", True)
    sym = {}
    for k, v in plat.items():
        m = re.search(r"\(([A-Za-z0-9\-\.@]+)\), (?:mRNA|transcript|non-coding)", v) or re.search(r"\(([A-Z][A-Za-z0-9\-\.]+)\), ", v)
        if m: sym[k] = m.group(1)
    x["symbol"] = [sym.get(i) for i in x.index]
    n_all = len(x); x = x.dropna(subset=["symbol"])
    g = x.groupby("symbol").mean()
    g.index.name = "gene"
    g.to_csv(f"{OUT}/GSE161750_gene_mean_log2.csv")
    print("GSE161750 clusters", n_all, "with symbol", len(x), "genes", len(g), "samples", g.shape[1])
    b, _ = parse("GSE244359")
    b.index.name = "cpg"
    b.to_csv(f"{OUT}/GSE244359_beta.csv")
    print("GSE244359", b.shape, "NaN frac", float(b.isna().mean().mean()))


if __name__ == "__main__":
    main()
