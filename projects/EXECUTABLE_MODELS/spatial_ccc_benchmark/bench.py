"""Benchmark spatial cell-cell communication methods on tissue simulated with rdc.

    just spatial-ccc-benchmark install   # fetch the pinned rdc (needs git, swipl, node)
    just spatial-ccc-benchmark run       # LIANA+ and squidpy on every condition
    just spatial-ccc-benchmark commot    # COMMOT on the core conditions (slow)
    just spatial-ccc-benchmark embryo    # compare with a public seqFISH embryo
    just spatial-ccc-benchmark figures
    just spatial-ccc-benchmark demo      # build the browser demo
"""

from __future__ import annotations

import json
import os

# One thread per process: we already run several processes.
for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_name, "1")

import subprocess
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace

import anndata as ad
import numpy as np
import pandas as pd
import typer
import yaml
from methods import (
    RINGS,
    commot_target,
    fdr,
    liana,
    liana_moran,
    ligrec,
    normalise,
    quiet,
    ring,
)
from simulate import (
    HERE,
    PAIRS,
    PLANTED,
    RDC,
    REV,
    UNTIL,
    WORK,
    Condition,
    expression,
    simulate,
)

SEEDS = range(1, 11)
COMMOT_SEEDS = range(1, 4)
COMMOT_DISTANCES = ("1.5", "4")
SWEEPS = {
    "signal": (0.0, 0.02, 0.05, 0.1, 0.2, 0.5),
    "depth": (0.05, 0.1, 0.2, 0.5),
    "density": (0.2, 0.35, 0.5, 0.7),
    "size": (24, 96),
}
DECOY = {
    "TWINL": "same_expression_as_planted", "PATCHL1": "own_patches", "PATCHL2": "own_patches",
    "FLATL1": "no_pattern", "FLATL2": "no_pattern", "FLATL3": "no_pattern",
}
app = typer.Typer(help=__doc__)


def core() -> list[Condition]:
    return [Condition(t, m) for t in PLANTED for m in ("signalling", "mixed", "clonal")]


def conditions() -> list[Condition]:
    out = core() + [Condition(t, feedback=True) for t in PLANTED]
    # The nulls at the larger size too, so that power is never bought with false calls unseen.
    out += [Condition(t, m, size=96) for t in PLANTED for m in ("mixed", "clonal")]
    out += [replace(Condition(t), **{k: v}) for t in PLANTED for k, vs in SWEEPS.items() for v in vs]
    return out


def seeded(items: list[Condition], seeds: range) -> list[Condition]:
    return [replace(c, seed=s) for c in items for s in seeds]


def label(c: Condition) -> dict:
    """What distinguishes a condition from the default one."""
    default = Condition(c.tissue)
    keys = ("layout", "signal", "depth", "density", "feedback", "size")
    return {"tissue": c.tissue} | {k: getattr(c, k) for k in keys if getattr(c, k) != getattr(default, k)}


def category(ligand: str, tissue: str) -> str:
    """
    >>> category("DLL1", "contact"), category("DLL1", "paracrine"), category("FLATL1", "contact")
    ('planted', 'pair_of_the_other_tissue', 'no_pattern')
    """
    if ligand in PLANTED[tissue]:
        return "planted"
    return DECOY.get(ligand, "pair_of_the_other_tissue")


def true_profile(sites_xy: np.ndarray, state: np.ndarray) -> list[float]:
    """Extra share of responders k spacings from a sender, over the share everywhere.

    Read from the simulated states, before any gene counts are drawn.
    """
    on = np.isin(state, ["responder_on", "sender_on"]).astype(float)
    sender = np.isin(state, ["sender", "sender_on"]).astype(float)
    out = []
    for k in RINGS:
        w = ring(sites_xy, k)
        out.append(float(sender @ (w @ on) / max(sender @ w.sum(axis=1).A1, 1) - on.mean()))
    return out


def reach(scores: np.ndarray, p: np.ndarray) -> int:
    """How many rings outward from the sender, without a break, show the signal.

    >>> reach(np.array([0.2, 0.1, -0.1, 0.1]), np.array([0.001, 0.001, 0.001, 0.001]))
    2
    """
    ok = (fdr(p) < 0.05) & (scores > 0)
    return int(np.argmin(np.r_[ok, False]))


def analyse(job: tuple[Condition, np.ndarray]) -> dict:
    c, sites = job
    quiet()
    adata = expression(c, sites)
    if c in seeded(core(), COMMOT_SEEDS):
        (WORK / "data").mkdir(parents=True, exist_ok=True)
        adata.write_h5ad(WORK / "data" / f"{c.key}.h5ad", compression="gzip")
    norm = normalise(adata)
    ligand, _, target = PAIRS[{"contact": 0, "paracrine": 2}[c.tissue]]
    rings = pd.concat([liana_moran(norm, [(ligand, target)], k) for k in RINGS])
    profile, p = rings["score"].to_numpy(), rings["p"].to_numpy()
    calls = {
        "ligrec": ligrec(norm)["called"], "liana_receptor": liana(norm, 1)["called"], "liana_target": liana(norm, 2)["called"],
    }
    return {
        "condition": c, "cells": adata.n_obs, "calls": {k: v.tolist() for k, v in calls.items()},
        "profile": profile, "reach": reach(profile, p), "truth": true_profile(adata.obsm["spatial"], adata.obs["state"].to_numpy(str)),
    }


def share(rows: list[dict], method: str) -> dict[str, float]:
    """Share of pairs called, by kind of pair, over seeds."""
    tissue = rows[0]["condition"].tissue
    kinds = pd.Series([category(p[0], tissue) for p in PAIRS])
    called = np.mean([r["calls"][method] for r in rows], axis=0)
    out = pd.Series(called).groupby(kinds.to_numpy()).mean()
    out = pd.concat([out.drop("planted"), pd.Series({p[0]: v for p, v, k in zip(PAIRS, called, kinds) if k == "planted"})])
    return {k: round(float(v), 3) for k, v in out.items()}


def dump(name: str, data: dict) -> None:
    (HERE / name).write_text("# Written by bench.py; do not edit.\n" + yaml.safe_dump(data, sort_keys=False, width=120, default_flow_style=None))


@app.command()
def install() -> None:
    """Clone rdc at the pinned revision into .cache/."""
    if not RDC.is_dir():
        subprocess.run(["git", "clone", "--quiet", "https://github.com/ihh/rdc", str(RDC)], check=True)
    subprocess.run(["git", "-C", str(RDC), "checkout", "--quiet", REV], check=True)


@app.command()
def run() -> None:
    """Simulate every condition, run LIANA+ and squidpy, and write results.yaml."""
    # Has the pattern settled by the time we look?
    base = seeded([Condition(t) for t in PLANTED], SEEDS)
    times = (UNTIL / 4, UNTIL / 2, UNTIL)
    settling = {
        t: {
            f"time_{when:g}": round(float(np.mean([
                np.isin(s[i], ["responder_on", "sender_on"]).sum() / (s[i] != "").sum()
                for c, s in zip(base, simulate(base, times)) if c.tissue == t])), 3)
            for i, when in enumerate(times)
        } for t in PLANTED
    }
    todo = seeded(conditions(), SEEDS)
    tissue = [s[-1] for s in simulate(todo)]
    with ProcessPoolExecutor(6) as pool:
        rows = list(pool.map(analyse, zip(todo, tissue), chunksize=4))
    n = len(SEEDS)
    out = []
    for i in range(0, len(rows), n):
        group = rows[i : i + n]
        out.append({
            "condition": label(group[0]["condition"]), "cells": round(float(np.mean([r["cells"] for r in group]))),
            "share_called": {m: share(group, m) for m in group[0]["calls"]},
            "reach_in_cell_spacings": [r["reach"] for r in group],
            "ligand_target_score_by_distance": np.mean([r["profile"] for r in group], axis=0).round(4).tolist(),
            "true_excess_of_responders_by_distance": np.mean([r["truth"] for r in group], axis=0).round(4).tolist(),
        })
    dump("results.yaml", {"rdc_revision": REV, "seeds": n, "share_of_cells_with_target_on": settling, "results": out})
    # A small example of each tissue to keep in git.
    small = [Condition(t, size=24) for t in PLANTED]
    (HERE / "example").mkdir(exist_ok=True)
    for c, s in zip(small, simulate(small)):
        expression(c, s[-1]).write_h5ad(HERE / "example" / f"{c.tissue}.h5ad", compression="gzip")


@app.command()
def commot() -> None:
    """Run COMMOT on the core conditions and write commot.yaml. Needs `run` first."""
    quiet()
    todo = seeded(core(), COMMOT_SEEDS)
    data = [normalise(ad.read_h5ad(WORK / "data" / f"{c.key}.h5ad")) for c in todo]
    files = [str(WORK / "data" / f"{c.key}.npz") for c in todo]
    for a, f in zip(data, files):
        np.savez(f, x=a.X, genes=np.array(a.var_names, dtype=str), spatial=a.obsm["spatial"])
    pairs = WORK / "data" / "pairs.json"
    pairs.write_text(json.dumps(PAIRS))
    subprocess.run(
        ["uv", "run", "--script", str(HERE / "commot_run.py"), str(pairs), *COMMOT_DISTANCES, "--", *files],
        check=True, env={k: v for k, v in os.environ.items() if k != "UV_PROJECT_ENVIRONMENT"},
    )
    out = []
    n = len(COMMOT_SEEDS)
    for i in range(0, len(todo), n):
        entry: dict = {"condition": label(todo[i])}
        for d in COMMOT_DISTANCES:
            for adjust in (False, True):
                tables = [
                    commot_target(a, np.load(f.replace(".npz", ".commot.npz"))[d], adjust)
                    for a, f in zip(data[i : i + n], files[i : i + n])
                ]
                entry[f"distance_{d}_{'adjusted' if adjust else 'plain'}"] = {
                    p[0]: {"score": [round(float(t["score"][j]), 3) for t in tables], "called": int(sum(t["called"][j] for t in tables))}
                    for j, p in enumerate(PAIRS)
                }
        out.append(entry)
    dump("commot.yaml", {"seeds": n, "results": out})


def enrichment(xy: np.ndarray, a: np.ndarray, b: np.ndarray, rng: np.random.Generator, permutations: int = 200) -> dict:
    """How often a and b cells sit k spacings apart, as log2 of observed over shuffled."""
    ratio, z = [], []
    for k in RINGS:
        w = ring(xy, k)
        seen = float(a @ (w @ b))
        null = []
        for _ in range(permutations):
            i = rng.permutation(len(a))
            null.append(float(a[i] @ (w @ b[i])))
        ratio.append(round(float(np.log2((seen + 0.5) / (np.mean(null) + 0.5))), 3))
        z.append(round(float((seen - np.mean(null)) / np.std(null)), 1))
    return {"log2_enrichment": ratio, "z": z}


@app.command()
def embryo() -> None:
    """Neighbour patterns of Dll1 in a public mouse embryo, beside the simulated ones."""
    import squidpy as sq
    from scipy.spatial import cKDTree

    quiet()
    rng = np.random.default_rng(1)
    out: dict = {}
    for c in (Condition("contact"), Condition("contact", "mixed"), Condition("contact", "clonal")):
        a = ad.read_h5ad(WORK / "data" / f"{c.key}.h5ad").to_df()
        xy = ad.read_h5ad(WORK / "data" / f"{c.key}.h5ad").obsm["spatial"]
        high = {g: (a[g] > a[g].quantile(0.8)).to_numpy(float) for g in ("DLL1", "HES1")}
        out[f"simulated_{c.layout}"] = {
            "cells": len(a),
            "DLL1_DLL1": enrichment(xy, high["DLL1"], high["DLL1"], rng), "DLL1_HES1": enrichment(xy, high["DLL1"], high["HES1"], rng),
        }
    data = sq.datasets.seqfish(path=WORK / "public")
    for tissue in ("Spinal cord", "Forebrain/Midbrain/Hindbrain", "Presomitic mesoderm"):
        a = data[data.obs["celltype_mapped_refined"] == tissue]
        counts, xy = a.to_df(), a.obsm["spatial"]
        spacing = np.median(cKDTree(xy).query(xy, k=2)[0][:, 1])
        has = {g: (counts[g] > 0).to_numpy(float) for g in ("Dll1", "Notch1", "Hes3", "Hes7", "Lfng")}
        out[f"embryo_{tissue}"] = {
            "cells": a.n_obs, "share_detected": {g: round(float(v.mean()), 3) for g, v in has.items()},
        } | {f"Dll1_{g}": enrichment(xy / spacing, has["Dll1"], v, rng) for g, v in has.items() if v.sum() >= 20}
    dump("embryo.yaml", out)


@app.command()
def demo() -> None:
    """Build the browser demo in .cache/spatial_ccc/demo. Serve that folder over HTTP."""
    from demo import build

    typer.echo(build())


@app.command()
def figures() -> None:
    """Draw the figures from the results files."""
    from figures import draw

    draw()


if __name__ == "__main__":
    app()
