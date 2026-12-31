# /// script
# requires-python = ">=3.10,<3.11"
# dependencies = [
#     "commot==0.0.3", "numpy==1.26.4", "scipy==1.11.4", "anndata==0.10.9",
#     "scanpy==1.11.5", "pandas==2.3.3", "pot==0.9.7.post1", "pysal==25.1", "setuptools==80.10.2",
#     "scikit-learn==1.7.2",
# ]
# ///
"""Run COMMOT on exported tissues. It has its own environment because it needs numpy 1.

Usage: commot_run.py PAIRS.json WORKERS FILE.npz...
Writes FILE.commot.npz: signal received per cell (cells x pairs), the total for each pair, and how
well the planted pair's signal between two cells picks out the cell pairs that really signal.
"""

import json
import os
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

warnings.filterwarnings("ignore")
WITHIN = 4.0  # cell pairs up to this far apart are ranked


def cell_pairs(data, signal):
    """Average precision of several ways to rank ordered cell pairs, and the share by chance."""
    from scipy.spatial import distance_matrix
    from sklearn.metrics import average_precision_score

    d = distance_matrix(data["spatial"], data["spatial"])
    near = (d > 0) & (d <= max(WITHIN, float(data["radius"])))
    true = (data["sender"][:, None] & data["receiver"][None, :] & (d <= float(data["radius"])))[near]
    if not true.any():
        return {}
    told = d <= float(data["told"])
    gene = {g: data["x"][:, list(data["genes"]).index(g)] for g in data["planted"]}
    ligand, receptor, target = (gene[g] for g in data["planted"])
    ways = {
        "commot": signal,
        "ligand_x_receptor": np.outer(ligand, receptor) * told,
        "ligand_x_target": np.outer(ligand, target) * told,
    }
    out = {k: float(average_precision_score(true, np.asarray(v)[near])) for k, v in ways.items()}
    return out | {"chance": float(true.mean())}


def one(job):
    path, pairs = job
    import anndata as ad
    import commot as ct
    import pandas as pd

    data = np.load(path)
    adata = ad.AnnData(data["x"].astype(float), var=pd.DataFrame(index=data["genes"].astype(str)))
    adata.obsm["spatial"] = data["spatial"]
    ligrec = pd.DataFrame([[p[0], p[1], f"path{i}"] for i, p in enumerate(pairs)])
    ct.tl.spatial_communication(
        adata, database_name="db", df_ligrec=ligrec, dis_thr=float(data["told"]), heteromeric=False, pathway_sum=False
    )
    table = adata.obsm["commot-db-sum-receiver"]
    received = np.column_stack([table[f"r-{p[0]}-{p[1]}"] for p in pairs])
    signal = adata.obsp[f"commot-db-{data['planted'][0]}-{data['planted'][1]}"].toarray()
    np.savez_compressed(path.replace(".npz", ".commot.npz"), received=received, cell_pairs=json.dumps(cell_pairs(data, signal)))


if __name__ == "__main__":
    os.nice(10)
    pairs = json.loads(Path(sys.argv[1]).read_text())
    with ProcessPoolExecutor(int(sys.argv[2])) as pool:
        list(pool.map(one, [(path, pairs) for path in sys.argv[3:]]))
