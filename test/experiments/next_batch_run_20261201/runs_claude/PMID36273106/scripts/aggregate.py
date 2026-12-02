import sys, pathlib, json
sys.path.insert(0, str(next(p for p in pathlib.Path(__file__).resolve().parents if (p / "tools" / "native.py").exists())))
from tools import native
import pandas as pd
RUN = pathlib.Path(__file__).resolve().parents[1]
native.enable_native_mode()
meta = pd.read_csv(RUN / "cell_metadata.csv", index_col=0)
meta = meta[meta.celltype != "unassigned"]
meta.to_csv(RUN / "cell_metadata_assigned.csv")
dropped = {}
man = native.call_tool("tools.scrna_tools:aggregate_pseudobulk", matrix_path=str(RUN / "cells"),
                       sample_col="subject", celltype_col="celltype", condition_col="condition",
                       cell_metadata_path=str(RUN / "cell_metadata_assigned.csv"), min_cells=10,
                       output_dir=str(RUN / "pseudobulk"), report=dropped)
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "counts_csv" and kk != "metadata_csv"} for k, v in man.items()}, indent=1, default=str))
print(json.dumps(dropped, indent=1, default=str))
(RUN / "pseudobulk_manifest.json").write_text(json.dumps({"manifest": man, "dropped": dropped}, indent=2, default=str))
for ct, v in man.items():
    print(ct); print(pd.read_csv(v["metadata_csv"]).to_string())
