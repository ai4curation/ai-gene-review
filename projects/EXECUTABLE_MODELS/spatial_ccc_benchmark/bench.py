"""Benchmark spatial cell-cell communication methods on tissue simulated with rdc.

    just spatial-ccc-benchmark install   # fetch the pinned rdc (needs git, swipl, node)
    just spatial-ccc-benchmark run       # LIANA+ and squidpy on every condition
    just spatial-ccc-benchmark misty     # MISTy (slower)
    just spatial-ccc-benchmark commot    # COMMOT, fewer conditions (slowest)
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
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
import typer
import yaml
from methods import (
    RINGS,
    Misty,
    called,
    commot_target,
    fdr,
    liana,
    liana_moran,
    ligrec,
    moran_shift,
    normalise,
    quiet,
    repeated,
    ring,
    shifts,
)
from scipy.stats import rankdata
from simulate import (
    HERE,
    PAIRS,
    PLANTED,
    RDC,
    REV,
    UNTIL,
    WORK,
    Condition,
    decay_length,
    expression,
    simulate,
)

SEEDS = range(1, 11)
COMMOT_SEEDS = range(1, 4)
WORKERS = 5
TOUCHING = 1.5  # cells closer than this many spacings touch
SWEEPS = {
    "signal": (0.0, 0.02, 0.05, 0.1, 0.2, 0.5),
    "depth": (0.05, 0.1, 0.2, 0.5),
    "density": (0.2, 0.35, 0.5, 0.7),
    "size": (24, 96),
}
LOSS = (0.125, 1.0, 2.0)  # the diffusing ligand's loss rate; the default is 0.5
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
    return out + [Condition("paracrine", loss=v) for v in LOSS]


def misty_conditions() -> list[Condition]:
    keep = ("signal", "loss", "layout", "size")
    return [c for c in conditions() if not set(label(c)) - {"tissue", *keep} and c.size >= Condition("contact").size]


def commot_conditions() -> list[Condition]:
    out = core() + [Condition(t, signal=v) for t in PLANTED for v in (0.0, 0.05, 0.2)]
    return out + [Condition("paracrine", loss=v) for v in LOSS if decay_length(v) < 4]


def seeded(items: list[Condition], seeds: range) -> list[Condition]:
    return [replace(c, seed=s) for c in items for s in seeds]


def label(c: Condition) -> dict:
    """What distinguishes a condition from the default one."""
    default = Condition(c.tissue)
    keys = ("layout", "signal", "depth", "density", "feedback", "size", "loss")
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


def tissue_shifts(adata: ad.AnnData, c: Condition) -> np.ndarray:
    return shifts(adata.obsm["spatial"], c.size, np.random.default_rng([c.seed, 4]))


def analyse(job: tuple[Condition, np.ndarray]) -> dict:
    c, sites = job
    quiet()
    adata = expression(c, sites)
    norm = normalise(adata)
    moved = tissue_shifts(norm, c)
    ligand, _, target = PAIRS[planted_index(c)]
    by_ring = {
        "shuffled_cells": pd.concat([liana_moran(norm, [(ligand, target)], k) for k in RINGS]),
        "shifted_tissue": pd.concat([moran_shift(norm, [(ligand, target)], k, moved) for k in RINGS]),
    }
    calls = {"ligrec": ligrec(norm)["called"], "ligrec_unscaled": ligrec(normalise(adata, scale=False))["called"]}
    for name, partner in (("receptor", 1), ("target", 2)):
        calls[f"liana_{name}"] = liana(norm, partner)["called"]
        calls[f"liana_{name}_shift"] = called(moran_shift(norm, [(p[0], p[partner]) for p in PAIRS], 1, moved))["called"]
    return {
        "condition": c, "cells": adata.n_obs, "calls": {k: v.tolist() for k, v in calls.items()},
        "profile": by_ring["shuffled_cells"]["score"].to_numpy(),
        "reach": {k: reach(v["score"].to_numpy(), v["p"].to_numpy()) for k, v in by_ring.items()},
        "truth": true_profile(adata.obsm["spatial"], adata.obs["state"].to_numpy(str)),
        "states": adata.obs["state"].value_counts(normalize=True), "repeated": repeated(moved),
    }


def planted_index(c: Condition) -> int:
    return {"contact": 0, "paracrine": 2}[c.tissue]


def analyse_misty(job: tuple[Condition, np.ndarray]) -> dict:
    c, sites = job
    quiet()
    norm = normalise(expression(c, sites))
    moved = tissue_shifts(norm, c)
    model = Misty(norm)
    calls = {}
    for view in Misty.VIEWS:
        calls[view] = model.pairs(view)["called"].tolist()
        calls[f"{view}_shift"] = model.pairs_shift(view, moved)["called"].tolist()
    return {"condition": c, "calls": calls}


def spread(function, conditions: list[Condition], chunk: int) -> list[list[dict]]:
    """Run a function on ten seeds of every condition; one list of results per condition."""
    todo = seeded(conditions, SEEDS)
    tissue = [s[-1] for s in simulate(todo)]
    with ProcessPoolExecutor(WORKERS, initializer=os.nice, initargs=(10,)) as pool:
        rows = list(pool.map(function, zip(todo, tissue), chunksize=chunk))
    return [rows[i : i + len(SEEDS)] for i in range(0, len(rows), len(SEEDS))]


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
    settled = simulate(base, times)
    settling = {
        t: {
            f"time_{when:g}": round(float(np.mean([
                np.isin(s[i], ["responder_on", "sender_on"]).sum() / (s[i] != "").sum()
                for c, s in zip(base, settled) if c.tissue == t])), 3)
            for i, when in enumerate(times)
        } for t in PLANTED
    }
    out = []
    for group in spread(analyse, conditions(), 4):
        states = pd.DataFrame([r["states"] for r in group]).fillna(0).mean()
        out.append({
            "condition": label(group[0]["condition"]), "cells": round(float(np.mean([r["cells"] for r in group]))),
            "share_of_cells": {str(k): round(float(v), 3) for k, v in states.sort_index().items()},
            "share_of_cells_repeated_by_shift": round(float(np.mean([r["repeated"] for r in group])), 3),
            "share_called": {m: share(group, m) for m in group[0]["calls"]},
            "reach_in_cell_spacings": {k: [r["reach"][k] for r in group] for k in group[0]["reach"]},
            "ligand_target_score_by_distance": np.mean([r["profile"] for r in group], axis=0).round(4).tolist(),
            "true_excess_of_responders_by_distance": np.mean([r["truth"] for r in group], axis=0).round(4).tolist(),
        })
    dump("results.yaml", {"rdc_revision": REV, "seeds": len(SEEDS), "share_of_cells_with_target_on": settling, "results": out})
    # A small example of each tissue to keep in git.
    small = [Condition(t, size=24) for t in PLANTED]
    (HERE / "example").mkdir(exist_ok=True)
    for c, s in zip(small, simulate(small)):
        expression(c, s[-1]).write_h5ad(HERE / "example" / f"{c.tissue}.h5ad", compression="gzip")


@app.command()
def misty() -> None:
    """Run MISTy (LIANA+'s version) and write misty.yaml."""
    out = []
    for group in spread(analyse_misty, misty_conditions(), 1):
        i = planted_index(group[0]["condition"])
        out.append({
            "condition": label(group[0]["condition"]), "share_called": {m: share(group, m) for m in group[0]["calls"]},
            # Found only in touching cells, or also further out?
            "range": {
                n: dict(Counter(
                    "diffusing" if r["calls"]["para" + n_][i] else "contact" if r["calls"]["juxta" + n_][i] else "none" for r in group))
                for n, n_ in (("shuffled_cells", ""), ("shifted_tissue", "_shift"))
            },
        })
    dump("misty.yaml", {"seeds": len(SEEDS), "results": out})


def true_radius(c: Condition) -> float:
    return TOUCHING if c.tissue == "contact" else decay_length(c.loss)


@app.command()
def commot() -> None:
    """Run COMMOT on some conditions, told the true range, and write commot.yaml."""
    quiet()
    jobs = [(c, true_radius(c)) for c in seeded(commot_conditions(), COMMOT_SEEDS)]
    # And told the other tissue's range.
    jobs += [(c, 4.0 if c.tissue == "contact" else TOUCHING) for c in seeded([Condition(t) for t in PLANTED], COMMOT_SEEDS)]
    (WORK / "data").mkdir(parents=True, exist_ok=True)
    data, files = [], []
    for (c, told), sites in zip(jobs, simulate([c for c, _ in jobs])):
        a = normalise(expression(c, sites[-1]))
        state = a.obs["state"].to_numpy(str)
        files.append(str(WORK / "data" / f"{c.key}_{told:.2f}.npz"))
        data.append(a)
        signals = c.layout == "signalling" and c.signal > 0
        np.savez(
            files[-1], x=a.X, genes=np.array(a.var_names, dtype=str), spatial=a.obsm["spatial"], told=told,
            radius=true_radius(c), planted=np.array(PAIRS[planted_index(c)]),
            sender=np.isin(state, ["sender", "sender_on"]) & signals, receiver=np.isin(state, ["responder_on", "sender_on"]),
        )
    pairs = WORK / "data" / "pairs.json"
    pairs.write_text(json.dumps(PAIRS))
    todo = [f for f in files if not Path(f.replace(".npz", ".commot.npz")).is_file()]
    if todo:
        subprocess.run(
            ["uv", "run", "--script", str(HERE / "commot_run.py"), str(pairs), str(WORKERS), *todo],
            check=True, env={k: v for k, v in os.environ.items() if k != "UV_PROJECT_ENVIRONMENT"},
        )
    out = []
    n = len(COMMOT_SEEDS)
    for i in range(0, len(jobs), n):
        group = []
        for (c, _), a, f in zip(jobs[i : i + n], data[i : i + n], files[i : i + n]):
            result = np.load(f.replace(".npz", ".commot.npz"))
            received, moved = result["received"], tissue_shifts(a, c)
            group.append({
                "condition": c, "total": float(received[:, planted_index(c)].sum()), "cell_pairs": json.loads(str(result["cell_pairs"])),
                "calls": {"plain": commot_target(a, received)["called"].tolist(), "shift": commot_target(a, received, moved)["called"].tolist()},
            })
        out.append({
            "condition": label(jobs[i][0]), "told_range": round(jobs[i][1], 2),
            "share_called": {m: share(group, m) for m in ("plain", "shift")},
            "signal_reported_for_planted_pair": round(float(np.mean([g["total"] for g in group])), 1),
            "average_precision_on_cell_pairs": {
                k: round(float(np.mean([g["cell_pairs"][k] for g in group])), 3) for k in group[0]["cell_pairs"]},
        })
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
    shown = [Condition("contact", m) for m in ("signalling", "mixed", "clonal")]
    for c, sites in zip(shown, simulate(shown)):
        tissue = expression(c, sites[-1])
        a, xy = tissue.to_df(), tissue.obsm["spatial"]
        # Dll1 is seen in 46% of the embryo's spinal cord cells, so use that cut-off too. Ties are broken at random.
        high = {(g, s): (rankdata(a[g] + rng.random(len(a)) / 2, method="ordinal") > (1 - s) * len(a)).astype(float) for g in ("DLL1", "HES1") for s in (0.2, 0.46)}
        out[f"simulated_{c.layout}"] = {"cells": len(a)} | {
            f"{x}_{y}_top_{s:.0%}": enrichment(xy, high[x, s], high[y, s], rng)
            for s in (0.2, 0.46) for x, y in (("DLL1", "DLL1"), ("DLL1", "HES1"))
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
