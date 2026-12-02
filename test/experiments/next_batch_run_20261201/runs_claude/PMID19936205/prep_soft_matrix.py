"""Build the GSE17620 probe x sample matrix from the GEO-deposited sample tables
(VALUE = AGCC global-scaled signal, target 500, linear scale) in GSE17620_family.soft.gz.
Usage: python -I prep_soft_matrix.py <family.soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd


def main(soft, out):
    cols, cur, rows, header = {}, None, None, None
    with gzip.open(soft, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                cur = line.split("=", 1)[1].strip()
            elif line.startswith("!sample_table_begin"):
                rows, header = {}, None
            elif line.startswith("!sample_table_end"):
                cols[cur] = pd.Series(rows, dtype=float)
                rows = None
            elif rows is not None:
                parts = line.split("\t")
                if header is None:
                    header = parts
                    vi = header.index("VALUE")
                    continue
                v = parts[vi]
                rows[parts[0]] = float(v) if v not in ("", "null", "NA") else float("nan")
    df = pd.DataFrame(cols)
    df.index.name = "ID_REF"
    df = df[sorted(df.columns)]
    df.to_csv(out)
    print(df.shape, df.isna().sum().sum(), df.min().min(), df.max().max(), header)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
