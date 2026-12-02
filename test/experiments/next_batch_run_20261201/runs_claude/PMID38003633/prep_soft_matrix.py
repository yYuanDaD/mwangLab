"""Build a probe x GSM matrix from the per-sample VALUE columns in GSE243228_family.soft.gz.

Usage: python -I prep_soft_matrix.py <family.soft.gz> <out.csv>
The deposited GSE243228_processed.xls.gz cannot be read here (no xlrd) and the CEL
files cannot be re-processed (no affy/oligo in R), so the GSM tables are used.
"""
import gzip
import sys

import pandas as pd


def read_soft_tables(path):
    tables, cur, rows, in_table, header = {}, None, [], False, None
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as fh:
        for line in fh:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                cur = line.split("=", 1)[1].strip()
            elif line.startswith("!sample_table_begin"):
                in_table, header, rows = True, None, []
            elif line.startswith("!sample_table_end"):
                df = pd.DataFrame(rows, columns=header)
                tables[cur] = df.set_index(header[0])["VALUE"].astype(float)
                in_table = False
            elif in_table:
                parts = line.split("\t")
                if header is None:
                    header = parts
                else:
                    rows.append(parts)
    return tables


if __name__ == "__main__":
    tabs = read_soft_tables(sys.argv[1])
    m = pd.DataFrame(tabs)
    m.index.name = "ID_REF"
    print(m.shape, m.describe().T[["min", "50%", "max"]].to_string())
    m.to_csv(sys.argv[2])
