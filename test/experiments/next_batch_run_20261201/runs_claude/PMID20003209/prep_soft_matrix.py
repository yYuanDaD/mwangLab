"""Build a probe x GSM matrix from the per-sample VALUE columns of GSE18801_family.soft.gz.

GEO deposited no series-matrix/processed file other than the SOFT sample tables;
the VALUE column is the submitter's processed signal (RMA per data_processing).
Usage: python prep_soft_matrix.py <family.soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd


def main(soft_path, out_path):
    cols, cur, rows, in_table, header = {}, None, [], False, None
    with gzip.open(soft_path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                cur = line.split("=", 1)[1].strip()
            elif line.startswith("!sample_table_begin"):
                in_table, header, rows = True, None, []
            elif line.startswith("!sample_table_end"):
                in_table = False
                df = pd.DataFrame(rows, columns=header)
                cols[cur] = pd.to_numeric(df.set_index("ID_REF")["VALUE"], errors="coerce")
            elif in_table:
                parts = line.split("\t")
                if header is None:
                    header = parts
                else:
                    rows.append(parts)
    mat = pd.DataFrame(cols)
    mat.index.name = "ID_REF"
    if mat.index.duplicated().any():
        raise SystemExit("duplicated probe IDs")
    mat.to_csv(out_path)
    print(mat.shape, mat.isna().sum().sum())
    print(mat.describe().T)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
