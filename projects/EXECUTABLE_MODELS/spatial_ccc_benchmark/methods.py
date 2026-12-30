"""Run communication methods on one simulated tissue and turn them into yes/no calls."""

from __future__ import annotations

import warnings

import anndata as ad
import liana as li
import numpy as np
import pandas as pd
import scanpy as sc
import squidpy as sq
from scipy import sparse
from scipy.spatial import cKDTree
from scipy.stats import norm, rankdata
from simulate import PAIRS

ALPHA = 0.05
PERMUTATIONS = 500
RINGS = range(1, 9)


def normalise(adata: ad.AnnData) -> ad.AnnData:
    adata = adata.copy()
    sc.pp.normalize_total(adata)
    sc.pp.log1p(adata)
    return adata


def ring(xy: np.ndarray, k: int) -> sparse.csr_matrix:
    """Pairs of cells whose distance rounds to k spacings.

    >>> ring(np.array([[0.0, 0], [1.1, 0], [2.0, 0]]), 1).toarray().astype(int).tolist()
    [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
    """
    tree = cKDTree(xy)
    pairs = tree.query_pairs(k + 0.5, output_type="ndarray")
    d = np.linalg.norm(xy[pairs[:, 0]] - xy[pairs[:, 1]], axis=1)
    i, j = pairs[d > k - 0.5].T
    n = len(xy)
    return sparse.csr_matrix(
        (np.ones(2 * len(i), np.float32), (np.r_[i, j], np.r_[j, i])), shape=(n, n)
    )


def fdr(p: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg q values.

    >>> fdr(np.array([0.01, 0.5, 0.02])).round(3).tolist()
    [0.03, 0.5, 0.03]
    """
    order = np.argsort(p)
    q = np.minimum.accumulate((p[order] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p))
    out[order] = np.minimum(q, 1)
    return out


def liana_moran(adata: ad.AnnData, interactions: list[tuple[str, str]], k: int) -> pd.DataFrame:
    """LIANA+ bivariate Moran's R between two genes, over cells k spacings apart."""
    adata.obsp["ring"] = ring(adata.obsm["spatial"], k)
    out = li.mt.bivariate(
        adata, interactions=interactions, connectivity_key="ring", local_name=None,
        global_name="morans", n_perms=PERMUTATIONS, nz_prop=0, seed=1,
    )
    out = out.set_index([out["ligand"], out["receptor"]]).loc[interactions]
    p = (out["morans_pvals"].to_numpy() * PERMUTATIONS + 1) / (PERMUTATIONS + 1)
    return pd.DataFrame({"score": out["morans"].to_numpy(), "p": p})


def liana(adata: ad.AnnData, partner: int, k: int = 1) -> pd.DataFrame:
    """Ligand against receptor (partner 1) or against the pair's target gene (partner 2)."""
    names = [(p[0], p[partner]) for p in PAIRS]
    out = liana_moran(adata, names, k)
    out["called"] = (fdr(out["p"].to_numpy()) < ALPHA) & (out["score"] > 0)
    return out


def ligrec(adata: ad.AnnData) -> pd.DataFrame:
    """squidpy's CellPhoneDB-style test between cell states. It never looks at positions."""
    out = sq.gr.ligrec(
        adata, cluster_key="state", interactions=pd.DataFrame([p[:2] for p in PAIRS], columns=["source", "target"]),
        n_perms=PERMUTATIONS, rng=1, use_raw=False, copy=True, show_progress_bar=False, n_jobs=1,
        corr_method="fdr_bh", corr_axis="interactions", threshold=0,
    )
    table = {(str(a).upper(), str(b).upper()): row for (a, b), row in zip(out["pvalues"].index, out["pvalues"].to_numpy(float))}
    p = np.array([np.nanmin(np.r_[table[q[:2]], 1.0]) for q in PAIRS])
    return pd.DataFrame({"score": -np.log10(p + 1e-3), "p": p, "called": p < ALPHA})


def partial_spearman(x: np.ndarray, y: np.ndarray, given: np.ndarray) -> tuple[float, float]:
    """Rank correlation of x and y once `given` is accounted for, with a one-sided p.

    >>> rng = np.random.default_rng(0)
    >>> z = rng.normal(size=500)
    >>> x, y = z + rng.normal(size=500), z + rng.normal(size=500)
    >>> partial_spearman(x, y, np.empty((500, 0)))[1] < 1e-6
    True
    >>> partial_spearman(x, y, z[:, None])[1] > 0.01
    True
    """
    if np.ptp(x) == 0 or np.ptp(y) == 0:
        return 0.0, 1.0
    basis = np.column_stack([np.ones(len(x)), *(rankdata(g) for g in given.T)])
    rx, ry = (v - basis @ np.linalg.lstsq(basis, v, rcond=None)[0] for v in (rankdata(x), rankdata(y)))
    r = float(rx @ ry / np.sqrt((rx @ rx) * (ry @ ry)))
    return r, float(norm.sf(np.arctanh(r) * np.sqrt(len(x) - given.shape[1] - 3)))


def commot_target(adata: ad.AnnData, received: np.ndarray, adjust: bool) -> pd.DataFrame:
    """Does the signal COMMOT says a cell received go with the pair's target gene?

    ``adjust`` accounts for the cell's own ligand and receptor, which COMMOT's
    received signal contains by construction.
    """
    x = pd.DataFrame(adata.X, columns=adata.var_names)
    rows = [
        partial_spearman(received[:, i], x[t].to_numpy(), x[[lig, rec]].to_numpy() if adjust else np.empty((len(x), 0)))
        for i, (lig, rec, t) in enumerate(PAIRS)
    ]
    out = pd.DataFrame(rows, columns=["score", "p"])
    out["called"] = (fdr(out["p"].to_numpy()) < ALPHA) & (out["score"] > 0)
    return out


def quiet() -> None:
    warnings.filterwarnings("ignore")
