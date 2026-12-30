# /// script
# requires-python = ">=3.10,<3.11"
# dependencies = [
#     "commot==0.0.3", "numpy==1.26.4", "scipy==1.11.4", "anndata==0.10.9",
#     "scanpy==1.11.5", "pandas==2.3.3", "pot==0.9.7.post1", "pysal==25.1", "setuptools==80.10.2",
# ]
# ///
"""Run COMMOT on exported matrices. It has its own environment because it needs numpy 1.

Usage: commot_run.py PAIRS.json DISTANCE... -- FILE.npz...
Writes FILE.commot.npz: signal received per cell, one array (cells x pairs) per distance.
"""

import json
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

warnings.filterwarnings("ignore")


def received(job):
    path, pairs, distances = job
    import anndata as ad
    import commot as ct
    import pandas as pd

    data = np.load(path)
    adata = ad.AnnData(data["x"].astype(float), var=pd.DataFrame(index=data["genes"].astype(str)))
    adata.obsm["spatial"] = data["spatial"]
    ligrec = pd.DataFrame([[p[0], p[1], f"path{i}"] for i, p in enumerate(pairs)])
    out = {}
    for d in distances:
        ct.tl.spatial_communication(
            adata, database_name="db", df_ligrec=ligrec, dis_thr=float(d), heteromeric=False, pathway_sum=False
        )
        table = adata.obsm["commot-db-sum-receiver"]
        out[d] = np.column_stack([table[f"r-{p[0]}-{p[1]}"] for p in pairs])
    np.savez_compressed(path.replace(".npz", ".commot.npz"), **out)


if __name__ == "__main__":
    split = sys.argv.index("--")
    pairs = json.loads(Path(sys.argv[1]).read_text())
    jobs = [(path, pairs, sys.argv[2:split]) for path in sys.argv[split + 1 :]]
    with ProcessPoolExecutor(6) as pool:
        list(pool.map(received, jobs))
