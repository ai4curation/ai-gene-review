"""Build a static browser demo: the models running live in rdc's viewer, and the results."""

from __future__ import annotations

import json
import re
import shutil
from dataclasses import asdict, replace
from pathlib import Path

import yaml
from bench import LOSS, SWEEPS, TOUCHING, core, label
from simulate import (
    CACHE,
    HERE,
    PLANTED,
    RDC,
    WORK,
    Condition,
    compile_models,
    decay_length,
    expression,
    simulate,
)

SITE = CACHE / "spatial_ccc" / "demo"
GENES = {"contact": ("DLL1", "NOTCH1", "HES1"), "paracrine": ("TGFB1", "TGFBR2", "SERPINE1")}

# The viewer starts from init/2 weights, so each live model gets the benchmark's mix of
# cells. The last number is the viewer's speed setting (40 is one time unit a second).
# The colours only change the display: green shows free ligand.
LIGAND = """
color(c(N, A), C) :- member(A, [rcv(0), other, gap]), N > 0,
    nth1(N, ['#c9f0e3','#a3e4cf','#7cd7ba','#55caa6','#2fbc92','#12a67d','#008a66'], C).
palette(c(7, src)). palette(c(0, rcv(0))). palette(c(0, gap)).
"""
NULL_INIT = "init(t(0), 17). init(t(1), 20). init(t(2), 63). init(gap, 5).\n"
LIVE = {
    "contact": ("contact", "signal(1.0).\n", "init(n(0, 0), 95). init(gap, 5).\npalette(n(1, 0)). palette(gap).\n", 40),
    "diffusing": (
        "paracrine", "signal(1.0).\nloss(0.5).\n" + LIGAND,
        "init(c(0, src), 15). init(c(0, other), 285). init(c(0, rcv(0)), 700). init(c(0, gap), 50).\n", 40,
    ),
    "no_signal_mixed": ("null", "mode(mixed).\n", NULL_INIT, 40),
    "no_signal_patches": ("null", "mode(clonal).\n", NULL_INIT, 34),
}


def live_program(model: str, before: str, after: str) -> str:
    """A benchmark model with display facts in front and its starting mix replaced."""
    source = (HERE / "models" / f"{model}.pl").read_text()
    body, found = re.subn(r"(?m)^init\(.*\n", "", source)
    if found != 1:
        raise ValueError(f"expected one init line in {model}.pl, found {found}")
    return before + body + after


def shown() -> list[Condition]:
    """One tissue for each control and for each step of a sweep."""
    out = core()
    for t in PLANTED:
        out += [replace(Condition(t), **{k: v}) for k in ("signal", "depth", "density") for v in SWEEPS[k]]
    return out + [Condition("paracrine", loss=v) for v in LOSS]


def tissues() -> list[dict]:
    results = [
        (prefix, row) for prefix, name in (("", "results"), ("misty_", "misty"), ("commot_", "commot"))
        for row in reversed(yaml.safe_load((HERE / f"{name}.yaml").read_text())["results"])
    ]  # reversed, so that COMMOT told the true range wins over COMMOT told the wrong one
    conditions = shown()
    out = []
    for c, sites in zip(conditions, simulate(conditions)):
        a = expression(c, sites[-1])
        names = sorted(set(a.obs["state"]))
        called = {f"{prefix}{m}": v for prefix, row in results if row["condition"] == label(c) for m, v in row["share_called"].items()}
        out.append({
            **asdict(c), "states": names, "state": [names.index(s) for s in a.obs["state"]],
            "xy": [round(float(v), 2) for v in a.obsm["spatial"].ravel()],
            "counts": {g: a[:, g].X.ravel().astype(int).tolist() for g in GENES[c.tissue]},
            "called": called,
            "range": round(TOUCHING if c.tissue == "contact" else decay_length(c.loss), 1),
        })
    return out


def build() -> Path:
    """Write the site; everything in it is copied or generated."""
    if SITE.exists():
        shutil.rmtree(SITE)
    # docs/img and index.html are for the viewer's own Home link.
    for part in ("viewer", "runtime", "docs/img"):
        shutil.copytree(RDC / part, SITE / "rdc" / part)
    shutil.copy(RDC / "index.html", SITE / "rdc" / "index.html")
    compile_models({f"live_{n}": live_program(m, a, z) for n, (m, a, z, _) in LIVE.items()})
    local = SITE / "rdc" / "viewer" / "models" / "local"
    for n in LIVE:
        shutil.copytree(WORK / "models" / f"live_{n}", local / n)
        shutil.copy(WORK / "models" / f"live_{n}.pl", local / n / "source.pl")
    (local / "index.json").write_text(json.dumps([
        {"name": f"local/{n}", "title": f"Benchmark: {n.replace('_', ' ')}", "pace": "time", "speed": speed, "size": 64,
         "source": f"models/local/{n}.pl", "sourceUrl": f"models/local/{n}/source.pl"}
        for n, (*_, speed) in LIVE.items()
    ]))
    (SITE / "data.json").write_text(json.dumps(tissues(), separators=(",", ":")))
    shutil.copy(HERE / "demo.html", SITE / "index.html")
    for name in ("tissues.png", "nulls.png", "sweeps.png", "recovery.png"):
        shutil.copy(HERE / name, SITE / name)
    return SITE
