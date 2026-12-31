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
LABEL_PERMUTATIONS = 5000  # more, because this test is corrected over more comparisons
RINGS = range(1, 9)


def normalise(adata: ad.AnnData, scale: bool = True) -> ad.AnnData:
    """Log counts, after scaling every cell to the same total unless told not to."""
    adata = adata.copy()
    if scale:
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
        mask_negatives=True,  # makes the p value one-sided; the score is unchanged
    )
    out = out.set_index([out["ligand"], out["receptor"]]).loc[interactions]
    p = (out["morans_pvals"].to_numpy() * PERMUTATIONS + 1) / (PERMUTATIONS + 1)
    return pd.DataFrame({"score": out["morans"].to_numpy(), "p": p})


def liana(adata: ad.AnnData, partner: int, k: int = 1) -> pd.DataFrame:
    """Ligand against receptor (partner 1) or against the pair's target gene (partner 2)."""
    names = [(p[0], p[partner]) for p in PAIRS]
    out = liana_moran(adata, names, k)
    return called(out)


def ligrec(adata: ad.AnnData) -> pd.DataFrame:
    """squidpy's CellPhoneDB-style test between cell states. It never looks at positions.

    Corrected over every gene pair and every pair of states, since either can be the hit.
    """
    out = sq.gr.ligrec(
        adata, cluster_key="state", interactions=pd.DataFrame([p[:2] for p in PAIRS], columns=["source", "target"]),
        n_perms=LABEL_PERMUTATIONS, rng=1, use_raw=False, copy=True, show_progress_bar=False, n_jobs=1, threshold=0,
    )["pvalues"]
    p = (out.to_numpy(float) * LABEL_PERMUTATIONS + 1) / (LABEL_PERMUTATIONS + 1)
    tested = np.isfinite(p)
    p[~tested] = 1.0
    p[tested] = fdr(p[tested])
    table = {(str(a).upper(), str(b).upper()): row for (a, b), row in zip(out.index, p)}
    q = np.array([table[x[:2]].min() for x in PAIRS])
    return pd.DataFrame({"score": -np.log10(q + 1e-3), "p": q, "called": q < ALPHA})


def shifts(xy: np.ndarray, size: int, rng: np.random.Generator) -> np.ndarray:
    """Slide the whole tissue around itself: which cell lands on each cell, per shift.

    Each gene keeps its own patches; only the match between two genes is broken. The simulated
    sheet wraps around, so nothing falls off an edge. Shifts shorter than a quarter of the
    sheet are left out, because they would leave part of a real signal in place.

    >>> xy = np.array([[x, y] for x in range(8) for y in range(7)], float)
    >>> moved = shifts(xy, 8, np.random.default_rng(0))
    >>> moved.shape, bool((moved == np.arange(56)).any())
    ((500, 56), False)

    Where a cell lands on an empty site, the nearest cell stands in, so some cells appear twice
    and some not at all. Tests must therefore rescale each shifted map (see ``standardise``).

    >>> gappy = shifts(np.delete(xy, [3, 17, 30, 41], axis=0), 8, np.random.default_rng(0))
    >>> repeated(moved) < 0.01, repeated(gappy) > 0.05
    (True, True)
    """
    box = np.array([size, size * np.sqrt(3) / 2])
    tree = cKDTree(xy % box, boxsize=box)
    out = []
    while len(out) < PERMUTATIONS:
        by = rng.uniform(-box / 2, box / 2)
        if np.hypot(*by) >= box.min() / 4:
            out.append(tree.query((xy + by) % box)[1])
    return np.array(out)


def repeated(moved: np.ndarray) -> float:
    """Average share of cells left out of a shifted map because another appears twice."""
    return float(np.mean([1 - len(np.unique(m)) / len(m) for m in moved]))


def standardise(x: np.ndarray) -> np.ndarray:
    """Give each row mean 0 and length 1.

    >>> standardise(np.array([[1.0, 3.0], [5.0, 5.0]])).round(3).tolist()
    [[-0.707, 0.707], [0.0, 0.0]]
    """
    x = x - x.mean(axis=-1, keepdims=True)
    return x / (np.linalg.norm(x, axis=-1, keepdims=True) + 1e-12)


def tail(seen: float, null: np.ndarray) -> float:
    """One-sided permutation p value, like every other p value here: we only look for a positive link.

    >>> tail(3.0, np.array([0.0, 1.0, -4.0]))
    0.25
    """
    return float((np.sum(null >= seen) + 1) / (len(null) + 1))


def called(out: pd.DataFrame) -> pd.DataFrame:
    out["called"] = (fdr(out["p"].to_numpy()) < ALPHA) & (out["score"] > 0)
    return out


def moran_shift(adata: ad.AnnData, pairs: list[tuple[str, str]], k: int, moved: np.ndarray) -> pd.DataFrame:
    """The same Moran's R as LIANA+, tested against shifted tissue instead of shuffled cells."""
    w = ring(adata.obsm["spatial"], k)
    x = pd.DataFrame(adata.X, columns=adata.var_names)
    rows = []
    for a, b in pairs:
        y = x[b].to_numpy(float)
        near = w @ standardise(x[a].to_numpy(float)) * len(x) / w.sum()
        seen = near @ standardise(y)
        rows.append((seen, tail(seen, standardise(y[moved]) @ near)))
    return pd.DataFrame(rows, columns=["score", "p"])


class Misty:
    """MISTy, as implemented in LIANA+, with linear models.

    Every gene is predicted from the cell's own genes, from touching cells ("juxta") and from
    cells further out ("para"). A pair counts as found if the ligand in a view has a significant
    positive weight for the target gene, and the views improve on the cell's own genes.
    """

    VIEWS = ("juxta", "para")

    def __init__(self, adata: ad.AnnData) -> None:
        plain = ad.AnnData(np.asarray(adata.X, float), obs=adata.obs[[]], var=adata.var[[]], obsm={"spatial": adata.obsm["spatial"]})
        self.genes = plain.to_df()
        self.model = li.mt.genericMistyData(
            plain, nz_threshold=0, bandwidth=3, zoi=1.5, set_diag=False, add_juxta=True, n_neighs=6, max_neighs=6,
        )
        self.model(model=li.mt.sp.LinearModel, seed=1)

    def pairs(self, view: str) -> pd.DataFrame:
        weight = self.model.uns["interactions"].query("view == @view").set_index(["predictor", "target"])["importances"]
        gain = self.model.uns["target_metrics"].set_index("target")["gain_R2"]
        t = np.array([weight[p[0], p[2]] for p in PAIRS], float)
        out = called(pd.DataFrame({"score": t, "p": norm.sf(t)}))
        out["called"] &= np.array([gain[p[2]] > 0 for p in PAIRS])
        return out

    def pairs_shift(self, view: str, moved: np.ndarray) -> pd.DataFrame:
        """The same weights, tested against shifted tissue."""
        plain = self.pairs(view)
        rows = []
        for i, (ligand, _, target) in enumerate(PAIRS):
            others = [g for g in self.genes if g != target]
            x = np.asarray(self.model.get_weighted_matrix(view, others).todense())
            y = self.genes[target].to_numpy()
            seen = t_values(x, y[:, None], others.index(ligand))[0]
            if not np.isclose(seen, plain["score"][i], rtol=1e-3, atol=1e-3):
                raise ValueError(f"our t value {seen} is not MISTy's {plain['score'][i]} for {ligand} and {target}")
            rows.append((seen, tail(seen, t_values(x, y[moved].T, others.index(ligand)))))
        out = called(pd.DataFrame(rows, columns=["score", "p"]))
        gain = self.model.uns["target_metrics"].set_index("target")["gain_R2"]
        out["called"] &= np.array([gain[p[2]] > 0 for p in PAIRS])
        return out


def t_values(x: np.ndarray, y: np.ndarray, column: int) -> np.ndarray:
    """t value of one predictor in a linear model, for each column of y.

    >>> rng = np.random.default_rng(0)
    >>> x = rng.normal(size=(200, 3))
    >>> t_values(x, (x[:, 1] + rng.normal(size=200))[:, None], 1)[0] > 5
    np.True_
    """
    full = np.column_stack([np.ones(len(x)), x])
    inverse = np.linalg.pinv(full.T @ full)
    beta = inverse @ (full.T @ y)
    left = (y**2).sum(axis=0) - np.einsum("ij,ij->j", full.T @ y, beta)
    freedom = len(x) - np.linalg.matrix_rank(full)
    return beta[column + 1] / np.sqrt(left / freedom * inverse[column + 1, column + 1])


def residuals(x: np.ndarray, y: np.ndarray, given: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Ranks of x and y with a linear fit of the ranks of `given` removed."""
    basis = np.column_stack([np.ones(len(x)), *(rankdata(g) for g in given.T)])
    rx, ry = (v - basis @ np.linalg.lstsq(basis, v, rcond=None)[0] for v in (rankdata(x), rankdata(y)))
    return rx, ry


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
    rx, ry = residuals(x, y, given)
    r = float(rx @ ry / np.sqrt((rx @ rx) * (ry @ ry)))
    return r, float(norm.sf(np.arctanh(r) * np.sqrt(len(x) - given.shape[1] - 3)))


def commot_target(adata: ad.AnnData, received: np.ndarray, moved: np.ndarray | None = None) -> pd.DataFrame:
    """Does the signal COMMOT says a cell received go with the pair's target gene?

    Accounts for the cell's own ligand and receptor, which COMMOT's received signal contains by
    construction. With ``moved``, tested against shifted tissue.
    """
    x = pd.DataFrame(adata.X, columns=adata.var_names)
    rows = []
    for i, (ligand, receptor, target) in enumerate(PAIRS):
        own, y = x[[ligand, receptor]].to_numpy(), x[target].to_numpy()
        r, p = partial_spearman(received[:, i], y, own)
        if moved is not None and np.ptp(received[:, i]) > 0:
            rx, ry = residuals(received[:, i], y, own)
            p = tail(float(rx @ standardise(ry)), standardise(ry[moved]) @ rx)
        rows.append((r, p))
    return called(pd.DataFrame(rows, columns=["score", "p"]))


def quiet() -> None:
    warnings.filterwarnings("ignore")
