"""Simulate tissues with rdc and give each cell a position, a state and gene counts."""

from __future__ import annotations

import hashlib
import json
import subprocess
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from pathlib import Path

import anndata as ad
import numpy as np
import pandas as pd
from scipy.ndimage import gaussian_filter

REV = "7ba49fd657039c66b96acda088a994eef1d803b7"
HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[2] / ".cache"
RDC = CACHE / "rdc" / REV
WORK = CACHE / "spatial_ccc"
SIZE = 48  # sites along each side; must be even
UNTIL = 60.0  # settled well before this; see `settling` in results.yaml
CLONAL_UNTIL = 4.0  # patches keep growing, so this one is a choice of patch size
WORKERS = 6

# Sender-like, responder and other states share these names across all tissues.
CONTACT = {"n(1,0)": "sender", "n(1,1)": "sender_on", "n(0,1)": "responder_on", "n(0,0)": "neither"}
PARACRINE = {"src": "sender", "other": "other", "rcv(0)": "responder_off", "rcv(1)": "responder_on"}


@dataclass(frozen=True)
class Condition:
    """One simulated data set.

    ``tissue`` is the biology (contact or paracrine); ``layout`` says whether the
    cells signalled or are one of the two nulls with the same mix of states.
    """

    tissue: str
    layout: str = "signalling"
    signal: float = 1.0
    depth: float = 1.0
    density: float = 0.95
    feedback: bool = False
    size: int = SIZE
    loss: float = 0.5  # paracrine only: faster loss of ligand means a shorter range
    seed: int = 1

    @property
    def key(self) -> str:
        text = json.dumps(asdict(self), sort_keys=True)
        return f"{self.tissue}_{self.layout}_{hashlib.sha256(text.encode()).hexdigest()[:10]}"


def decay_length(loss: float) -> float:
    """Distance over which the diffusing ligand falls by a factor e, in cell spacings.

    >>> round(decay_length(0.5), 1)
    3.5
    """
    return float(np.sqrt(HOP / loss))


def positions(width: int, height: int) -> np.ndarray:
    """Centres of the hexagonal sites, in cell spacings, wrapped into a rectangle.

    >>> positions(4, 2).round(2).tolist()[3:6]
    [[3.0, 0.0], [0.5, 0.87], [1.5, 0.87]]
    """
    y, x = np.divmod(np.arange(width * height), width)
    return np.c_[(x + y / 2) % width, y * np.sqrt(3) / 2]


def compile_models(programs: dict[str, str]) -> None:
    def one(item: tuple[str, str]) -> None:
        name, text = item
        source = WORK / "models" / f"{name}.pl"
        source.write_text(text)
        out = source.with_suffix("")
        done = subprocess.run(
            ["swipl", str(RDC / "rdc.pl"), "--", str(source), str(out)],
            capture_output=True, text=True, check=False,
        )
        if done.returncode or not (out / "model.wasm").is_file():
            raise RuntimeError(f"rdc could not compile {name}:\n{done.stdout}{done.stderr}")

    (WORK / "models").mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(one, programs.items()))


def run_jobs(jobs: list[dict]) -> list[list[list[str]]]:
    """Run jobs in a few Node processes; results come back in job order."""

    def batch(k: int) -> list:
        path = WORK / "models" / f"jobs{k}.json"
        path.write_text(json.dumps({"rdc": str(RDC), "jobs": jobs[k::WORKERS]}))
        done = subprocess.run(
            ["node", str(HERE / "simulate.mjs"), str(path)], capture_output=True, text=True, check=True
        )
        return [json.loads(line) for line in done.stdout.splitlines()]

    with ThreadPoolExecutor(WORKERS) as pool:
        parts = list(pool.map(batch, range(WORKERS)))
    return [parts[i % WORKERS][i // WORKERS] for i in range(len(jobs))]


def initial(c: Condition) -> list[str]:
    rng = np.random.default_rng([c.seed, 1])
    n = c.size**2
    here = rng.random(n) < c.density
    if c.tissue == "contact":
        return ["n(0,0)" if h else "gap" for h in here]
    kinds = rng.choice(["src", "other", "rcv(0)"], n, p=[0.015, 0.285, 0.70])
    return [f"c(0,{k if h else 'gap'})" for k, h in zip(kinds, here)]


def states(c: Condition, sites: list[str]) -> np.ndarray:
    """State name per site, '' where there is no cell."""
    if c.tissue == "contact":
        return np.array([CONTACT.get(s, "") for s in sites])
    return np.array([PARACRINE.get(s[4:-1], "") for s in sites])


def simulate(conditions: list[Condition], times: tuple[float, ...] = (UNTIL,)) -> list[list[np.ndarray]]:
    """States per site at each time, for every condition."""
    programs = {
        f"{t}_{s}_{l}": f"signal({s}).\nloss({l}).\n" + (HERE / "models" / f"{t}.pl").read_text()
        for t, s, l in {(c.tissue, c.signal, c.loss) for c in conditions}
    }
    programs |= {
        f"null_{m}": f"mode({m}).\n" + (HERE / "models" / "null.pl").read_text()
        for m in {c.layout for c in conditions} - {"signalling"}
    }
    compile_models(programs)
    first = run_jobs([
        {"dir": str(WORK / "models" / f"{c.tissue}_{c.signal}_{c.loss}"), "width": c.size, "height": c.size, "seed": c.seed,
         "times": list(times), "initial": initial(c)} for c in conditions
    ])
    out = [[states(c, sites) for sites in run] for c, run in zip(conditions, first)]
    nulls = [i for i, c in enumerate(conditions) if c.layout != "signalling"]
    jobs, names = [], []
    for i in nulls:
        c, final = conditions[i], out[i][-1]
        cells = final != ""
        kinds = sorted(set(final[cells]))
        shuffled = final.copy()
        shuffled[cells] = np.random.default_rng([c.seed, 2]).permutation(final[cells])
        jobs.append({
            "dir": str(WORK / "models" / f"null_{c.layout}"), "width": c.size, "height": c.size, "seed": c.seed,
            "times": [CLONAL_UNTIL if c.layout == "clonal" else UNTIL],
            "initial": [f"t({kinds.index(s)})" if s else "gap" for s in shuffled],
        })
        names.append(kinds)
    for i, kinds, run in zip(nulls, names, run_jobs(jobs) if jobs else []):
        out[i] = [np.array([kinds[int(s[2])] if s != "gap" else "" for s in run[0]])]
    return out


# (ligand, receptor, target). The first group is planted, each in one tissue.
PAIRS = [
    ("DLL1", "NOTCH1", "HES1"),
    ("JAG1", "NOTCH1", "HES1"),
    ("TGFB1", "TGFBR2", "SERPINE1"),
    # Decoy whose ligand and receptor are expressed exactly like the planted pair, but
    # whose target never responds.
    ("TWINL", "TWINR", "TWINT"),
    # Decoys whose genes each fill their own patches, unrelated to one another.
    ("PATCHL1", "PATCHR1", "PATCHT1"),
    ("PATCHL2", "PATCHR2", "PATCHT2"),
    # Decoys with no pattern at all.
    ("FLATL1", "FLATR1", "FLATT1"),
    ("FLATL2", "FLATR2", "FLATT2"),
    ("FLATL3", "FLATR3", "FLATT3"),
]
HOP = 6.0  # spacing^2 per unit time, from models/paracrine.pl
PLANTED = {"contact": {"DLL1", "JAG1"}, "paracrine": {"TGFB1"}}
HOUSEKEEPING = [f"HK{i}" for i in range(1, 31)]
DISPERSION = 2.0  # negative binomial size: variance = mean + mean^2 / 2


def means(c: Condition, state: np.ndarray, xy: np.ndarray, rng: np.random.Generator) -> pd.DataFrame:
    """Mean count of each gene in each cell at depth 1."""
    n = len(state)
    is_ = lambda *names: np.isin(state, names)
    genes = {g: np.full(n, 1.0) for g in ("DLL1", "JAG1", "NOTCH1", "HES1", "HEY1", "TGFB1", "TGFBR2", "SERPINE1")}
    on = is_("responder_on", "sender_on")
    sender = is_("sender", "sender_on")
    if c.tissue == "contact":
        ligand = np.where(sender, 8.0, 0.5)
        # Every cell has the receptor, as in lateral inhibition; with feedback,
        # signalling raises it.
        receptor = np.where(on, 8.0, 3.0) if c.feedback else np.full(n, 4.0)
        genes |= {"DLL1": ligand, "JAG1": np.where(sender, 3.0, 1.0), "NOTCH1": receptor,
                  "HES1": np.where(on, 10.0, 1.0), "HEY1": np.where(on, 5.0, 0.5)}
    else:
        ligand = np.where(sender, 10.0, 0.3)
        has = is_("responder_on", "responder_off")
        receptor = np.where(has, 5.0, 0.3)
        if c.feedback:
            receptor = np.where(on, 8.0, np.where(has, 3.0, 0.3))
        genes |= {"TGFB1": ligand, "TGFBR2": receptor, "SERPINE1": np.where(on, 8.0, 0.7)}
    genes |= {"TWINL": ligand, "TWINR": receptor, "TWINT": np.full(n, 2.0)}
    cell = np.floor(xy).astype(int)
    for g in ("L1", "R1", "T1", "L2", "R2", "T2"):
        field = gaussian_filter(rng.normal(size=(c.size + 1, c.size + 1)), 3, mode="wrap")
        genes[f"PATCH{g}"] = np.where(field[cell[:, 0], cell[:, 1]] > np.quantile(field, 0.7), 6.0, 0.7)
    genes |= {f"FLAT{r}{i}": np.full(n, 2.0) for i in (1, 2, 3) for r in "LRT"}
    genes |= {g: np.full(n, m) for g, m in zip(HOUSEKEEPING, rng.lognormal(1.5, 0.7, len(HOUSEKEEPING)))}
    return pd.DataFrame(genes)


def expression(c: Condition, sites: np.ndarray) -> ad.AnnData:
    """Drop the gaps, jitter positions, and draw counts."""
    rng = np.random.default_rng([c.seed, 3])
    cells = sites != ""
    xy = positions(c.size, c.size)[cells]
    mu = means(c, sites[cells], xy, rng)
    size = rng.lognormal(0, 0.25, (len(mu), 1))  # cells differ in how much RNA is caught
    rate = mu.to_numpy() * size * c.depth
    counts = rng.poisson(rng.gamma(DISPERSION, rate / DISPERSION)).astype(np.float32)
    adata = ad.AnnData(
        counts,
        obs=pd.DataFrame({"state": pd.Categorical(sites[cells])}, index=[f"cell{i}" for i in np.flatnonzero(cells)]),
        var=pd.DataFrame(index=mu.columns),
    )
    adata.obsm["spatial"] = xy + rng.normal(0, 0.08, xy.shape)
    adata.uns["condition"] = {k: v for k, v in asdict(c).items()}
    return adata
