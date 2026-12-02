"""Build the SST-RMA log2 matrix (probesets x GSM) from the GEO family SOFT sample tables.

GSE335793 deposits CEL files plus per-sample processed VALUE tables (log2 SST-RMA signal,
TAC software) inside the family SOFT; no series-level matrix file exists.
Usage: python -I prep_soft_matrix.py <family.soft.gz> <out.csv>
"""
import gzip
import sys

import pandas as pd


def main(soft_path: str, out_path: str) -> None:
    cols = {}
    gsm, rows, in_table = None, None, False
    with gzip.open(soft_path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                gsm = line.split("=", 1)[1].strip()
            elif line == "!sample_table_begin":
                in_table, rows = True, {}
                next(fh)  # header ID_REF\tVALUE
            elif line == "!sample_table_end":
                in_table = False
                cols[gsm] = pd.Series(rows, dtype=float)
            elif in_table:
                pid, val = line.split("\t")[:2]
                if pid in rows:
                    raise SystemExit(f"duplicate probeset {pid} in {gsm}")
                rows[pid] = float(val) if val not in ("", "null", "NA") else float("nan")
    mat = pd.DataFrame(cols)
    mat.index.name = "ID_REF"
    print(mat.shape, "NaN:", int(mat.isna().sum().sum()), "range:", mat.min().min(), mat.max().max())
    mat.to_csv(out_path)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
