"""Build a probe x GSM matrix from the GEO family SOFT sample tables (VALUE column).

The VALUE column holds the submitter's quantile-normalized (affy, linear scale)
signals, which is the input the paper analyzed (S4.5.p1). The supplementary
*_non-normalized.txt.gz holds raw BeadStudio signals (GSE20319's has
"Sample N" column names, not GSM ids), so it is not used.

usage: python prep_soft_matrix.py <family.soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd


def main(soft, out):
    cols = {}
    gsm = None
    in_table = False
    header = None
    rows = {}
    with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                gsm = line.split("=", 1)[1].strip()
            elif line.startswith("!sample_table_begin"):
                in_table, header, rows = True, None, {}
            elif line.startswith("!sample_table_end"):
                in_table = False
                cols[gsm] = pd.Series(rows, dtype=float)
            elif in_table:
                parts = line.split("\t")
                if header is None:
                    header = parts
                    vi = header.index("VALUE")
                    continue
                v = parts[vi] if vi < len(parts) else ""
                rows[parts[0]] = float(v) if v not in ("", "null") else float("nan")
    df = pd.DataFrame(cols)
    df.index.name = "ID_REF"
    df.to_csv(out)
    print(out, df.shape, "missing", int(df.isna().sum().sum()), "min", df.min().min(), "max", df.max().max())


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
