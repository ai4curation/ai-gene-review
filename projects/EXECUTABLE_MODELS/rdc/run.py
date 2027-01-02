"""Prototype: run ai-gene-review models on rdc, a reaction-diffusion compiler.

rdc (https://github.com/ihh/rdc) is an external tool. ``install`` clones a pinned
revision into the git-ignored ``.cache/``; nothing from it is committed here.
It needs SWI-Prolog (``swipl``) and Node.js on the PATH.

    uv run python projects/EXECUTABLE_MODELS/rdc/run.py install
    uv run python projects/EXECUTABLE_MODELS/rdc/run.py run
    uv run python projects/EXECUTABLE_MODELS/rdc/run.py demo   # a page to open in a browser
"""

from __future__ import annotations

import json
import shutil
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import typer
import yaml

from ai_gene_review.module_boolean import BooleanModel, _parse, _tokenize, module_to_boolean
from ai_gene_review.module_dynamics import _removed, _settings, attractors, boolean_models

REV = "7ba49fd657039c66b96acda088a994eef1d803b7"
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
RDC = REPO / ".cache" / "rdc" / REV
WORK = REPO / ".cache" / "rdc" / "work"
WORKERS = 6

NETWORK_MODULES = ("p38_cascade", "erk_cascade", "jak_stat_signaling")
RELAY_MODULE = "dicty_extracellular_camp_relay"
ELEMENTS = (
    "car1_activity",
    "galpha2_activity",
    "crac_activity",
    "aca_activity",
    "pdsa_activity",
    "rega_activity_relay",
)
# What switches an activated cell off. The total rate is the same, so the wild
# type is the same model in both; only a regA null can tell them apart.
WIRINGS = {
    "module": {"rega": 1.0, "receptor": 0.0},
    "module_plus_receptor_adaptation": {"rega": 0.5, "receptor": 0.5},
}
SEEDS = range(1, 11)
FIELD = {"kind": "field", "width": 96, "height": 48, "density": 1.0,
         "stimuli": [0, 60], "until": 120, "interval": 0.5}

# Only for the browser demo: resting cells rarely fire on their own, so that waves
# start without painting. The experiments use a stimulus and do not have this rule.
DEMO_FIRING = "c(N, rest) => c(N, on) @ 1.6e-5.  % DEMO ONLY: starts waves\n"
DEMO_RELAY = {
    "relay_wild_type": ("cAMP relay: wild type", "module", set()),
    "relay_rega_null": ("cAMP relay: regA removed", "module", {"rega_activity_relay"}),
    "relay_rega_null_second_switch": (
        "cAMP relay: regA removed, second off-switch added",
        "module_plus_receptor_adaptation", {"rega_activity_relay"}),
}
DEMO_P38 = {
    "p38_stress": ("p38: stress", "sustained_stress"),
    "p38_mkp1_removed": ("p38: stress, MKP-1 removed", "mkp1_lost"),
    "p38_mkk_blocked": ("p38: stress, MKK3/6 blocked", "map2k_inhibited"),
}

app = typer.Typer(help=__doc__)


def goal(tree: Any, column: dict[str, str], value: bool = True) -> str:
    """A bnet parse tree as an rdc condition that holds when the tree equals ``value``.

    >>> goal(_parse(_tokenize("a & !(b | c)")), {"a": "A", "b": "B", "c": "C"})
    '( A =:= 1 , ( B =:= 0 , C =:= 0 ) )'
    >>> goal(_parse(_tokenize("a & !b")), {"a": "A", "b": "B"}, value=False)
    '( A =:= 0 ; B =:= 1 )'
    """
    if tree[0] == "var":
        return f"{column[tree[1]]} =:= {int(value)}"
    if tree[0] == "not":
        return goal(tree[1], column, not value)
    joiner = " , " if (tree[0] == "and") == value else " ; "
    return "( " + joiner.join(goal(t, column, value) for t in tree[1]) + " )"


def network_program(model: BooleanModel, fixed: dict[str, bool]) -> str:
    """A Boolean network as rdc rules: one site is one cell holding every variable.

    Each step moves to the value its rule gives at rate 1, which is the
    asynchronous update with random waiting times. Fixed steps have no rules.

    >>> bn = BooleanModel(["a", "b"], {"b": "!a"})
    >>> print(network_program(bn, {}))
    cell(s(V0, V1)) :- bit(V0), bit(V1).
    bit(0). bit(1).
    s(V0, 0) => s(V0, 1) @ 1.0 :- V0 =:= 0.  % b
    s(V0, 1) => s(V0, 0) @ 1.0 :- V0 =:= 1.  % b
    """
    names = [f"V{i}" for i in range(len(model.variables))]
    column = dict(zip(model.variables, names))
    lines = [
        f"cell(s({', '.join(names)})) :- {', '.join(f'bit({n})' for n in names)}.",
        "bit(0). bit(1).",
    ]
    for i, var in enumerate(model.variables):
        if var in fixed or var not in model.rules:
            continue
        tree = _parse(_tokenize(model.rules[var]))
        for new in (1, 0):
            old = list(names)
            after = list(names)
            old[i], after[i] = str(1 - new), str(new)
            lines.append(
                f"s({', '.join(old)}) => s({', '.join(after)}) @ 1.0 :- "
                f"{goal(tree, column, bool(new))}.  % {var}"
            )
    return "\n".join(lines)


def relay_program(knocked_out: set[str], resets: dict[str, float]) -> str:
    """The cAMP relay model with a scenario's facts in front."""
    unknown = knocked_out - set(ELEMENTS)
    if unknown:
        raise ValueError(f"not in the relay model: {sorted(unknown)}")
    # `none` keeps the predicate defined when everything is knocked out.
    facts = [f"active({e})." for e in (*ELEMENTS, "none") if e not in knocked_out]
    rega = 0.0 if "rega_activity_relay" in knocked_out else resets["rega"]
    facts += [f"rega_reset({rega}).", f"receptor_reset({resets['receptor']})."]
    return "\n".join(facts) + "\n" + (HERE / "camp_relay.pl").read_text()


def compile_models(programs: dict[str, str]) -> None:
    """Compile each program."""
    WORK.mkdir(parents=True, exist_ok=True)

    def one(item: tuple[str, str]) -> None:
        name, text = item
        source = WORK / f"{name}.pl"
        source.write_text(text + "\n")
        done = subprocess.run(
            ["swipl", str(RDC / "rdc.pl"), "--", str(source), str(WORK / name)],
            capture_output=True, text=True,
        )
        if done.returncode or not (WORK / name / "model.wasm").is_file():
            raise RuntimeError(f"rdc could not compile {name}:\n{done.stdout}{done.stderr}")

    with ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(one, programs.items()))


def simulate(jobs: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Run jobs across a few Node processes; results come back in job order."""

    def batch(k: int) -> list[dict[str, Any]]:
        path = WORK / f"jobs{k}.json"
        path.write_text(json.dumps({"rdc": str(RDC), "jobs": jobs[k::WORKERS]}))
        done = subprocess.run(
            ["node", str(HERE / "simulate.mjs"), str(path)],
            capture_output=True, text=True, check=True,
        )
        return [json.loads(line) for line in done.stdout.splitlines()]

    with ThreadPoolExecutor(WORKERS) as pool:
        parts = list(pool.map(batch, range(WORKERS)))
    return [parts[i % WORKERS][i // WORKERS] for i in range(len(jobs))]


def load_module(name: str) -> dict[str, Any]:
    return yaml.safe_load((REPO / "modules" / f"{name}.yaml").read_text())


def run_networks() -> list[dict[str, Any]]:
    """Every curated scenario of the Boolean modules, on rdc, against the exact attractors."""
    cases, programs, jobs = [], {}, []
    for name in NETWORK_MODULES:
        doc = load_module(name)
        for scenario in boolean_models(doc)[0]["scenarios"]:
            model = module_to_boolean(doc, removed_connections=_removed(scenario))
            fixed = _settings(scenario)
            key = f"{name}__{scenario['id']}"
            programs[key] = network_program(model, fixed)
            jobs.append({
                "kind": "network", "dir": str(WORK / key), "width": 48, "height": 48,
                "seed": 1, "burnin": 100, "samples": 40, "interval": 2,
                "initial": [int(fixed[v]) if v in fixed else None for v in model.variables],
            })
            cases.append((name, scenario, model, fixed))
    compile_models(programs)
    rows = []
    for (name, scenario, model, fixed), out in zip(cases, simulate(jobs)):
        seen: dict[int, int] = {}
        for text, count in out["states"].items():
            bits = [int(b) for b in text[2:-1].split(",")]
            seen[sum(b << i for i, b in enumerate(bits))] = count
        exact = {s for a in attractors(model, fixed) for s in a.states}
        total = sum(seen.values())
        on = {
            v: sum(c for s, c in seen.items() if s >> i & 1) / total
            for i, v in enumerate(model.variables)
        }
        ok = (
            set(seen) <= exact
            and all(on[e] == 1 for e in scenario.get("expected_active") or [])
            and all(on[e] == 0 for e in scenario.get("expected_inactive") or [])
            and all(0 < on[e] < 1 for e in scenario.get("expected_oscillating") or [])
        )
        rows.append({
            "module": name, "scenario": scenario["id"], "agrees": ok,
            "attractor_states": len(exact), "attractor_states_seen": len(exact & set(seen)),
            "other_states_seen": len(set(seen) - exact),
            "fraction_of_cells_on": {
                e: round(on[e], 3) for e in scenario.get("expected_oscillating") or []
            },
        })
    return rows


def behaviour(series: list[list[float]]) -> str:
    """What cells on the far side did after the first stimulus reached them.

    The words are those of the scenario slots: ``inactive`` (never fired),
    ``active`` (nearly all locked on at the end) or ``oscillating`` (fired and
    went off again, whether once per stimulus or continually).

    >>> behaviour([[t, 0.0, 0.0] for t in range(120)])
    'inactive'
    >>> behaviour([[t, float(t % 60 == 20), 0.0] for t in range(120)])
    'oscillating'
    >>> behaviour([[t, float(t > 20), 0.0] for t in range(120)])
    'active'
    """
    on = [row[1] for row in series]
    if max(on) < 0.1:
        return "inactive"
    return "active" if min(on[-len(on) // 12:]) > 0.9 else "oscillating"


def settles(series: list[list[float]]) -> bool:
    """Whether the far side is quiet just before the second stimulus and at the end.

    >>> settles([[t, float(t % 60 == 20), 0.0] for t in range(120)])
    True
    >>> settles([[t, 0.1, 0.0] for t in range(120)])
    False
    """
    return all(
        max(on for t, on, _ in series if end - 10 <= t < end) < 0.02 for end in (60, 120)
    )


def run_relay() -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    """The spatial scenarios under both wirings, a density sweep, and figure panels."""
    scenarios = yaml.safe_load((HERE / "camp_relay.yaml").read_text())["scenarios"]
    programs, jobs, cases = {}, [], []
    for wiring, resets in WIRINGS.items():
        for sc in scenarios:
            off = {e for e, active in _settings(sc).items() if not active}
            key = f"relay__{wiring}__{sc['id']}"
            programs[key] = relay_program(off, resets)
            cases.append((wiring, sc))
            jobs += [{**FIELD, "dir": str(WORK / key), "seed": s} for s in SEEDS]
    wild = str(WORK / "relay__module__wild_type")
    densities = [d / 10 for d in range(1, 11)]
    jobs += [{**FIELD, "dir": wild, "seed": s, "density": d, "until": 60, "stimuli": [0]}
             for d in densities for s in SEEDS]
    panels = [
        ("Wild type", "module", "wild_type", 1.0),
        ("acaA null", "module", "acaa_null", 1.0),
        ("pdsA null", "module", "pdsa_null", 1.0),
        ("regA null, our reading\nof the module", "module", "rega_null", 1.0),
        ("regA null, receptor\nadaptation added", "module_plus_receptor_adaptation", "rega_null", 1.0),
        ("Wild type,\n30% of sites filled", "module", "wild_type", 0.3),
    ]
    jobs += [{**FIELD, "dir": str(WORK / f"relay__{w}__{s}"), "seed": 1, "density": d,
              "until": 40, "stimuli": [0], "snapshots": [1, 5, 10, 20, 40]}
             for _, w, s, d in panels]
    compile_models(programs)
    out = simulate(jobs)
    n = len(SEEDS)
    rows = []
    for i, (wiring, sc) in enumerate(cases):
        runs = [o["series"] for o in out[i * n:(i + 1) * n]]
        got = [behaviour(r) for r in runs]
        expected = next(
            (k for k in ("active", "inactive", "oscillating") if sc.get(f"expected_{k}")), None
        )
        rows.append({
            "wiring": wiring, "scenario": sc["id"], "expected": expected,
            "observed": {k: got.count(k) for k in sorted(set(got))},
            "agrees": None if expected is None else got.count(expected) == n,
            "runs_that_settle_between_stimuli": sum(settles(r) for r in runs),
            "camp_left_at_end_0_to_7": round(sum(r[-1][2] for r in runs) / n, 2),
        })
    start = len(cases) * n
    sweep = [
        {"density": d, "runs_reaching_far_side": sum(
            max(on for _, on, _ in o["series"]) >= 0.1
            for o in out[start + k * n:start + (k + 1) * n]), "runs": n}
        for k, d in enumerate(densities)
    ]
    start += len(densities) * n
    figure = [{"title": p[0], "snapshots": o["snapshots"]} for p, o in zip(panels, out[start:])]
    return rows, sweep, figure


def draw(panels: list[dict[str, Any]], path: Path) -> None:
    """Snapshots over time, one row per panel."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np

    colours = {"none": (0.93, 0.93, 0.93), "on": (0.89, 0.29, 0.10), "ref": (0.35, 0.55, 0.75)}

    def colour(text: str) -> tuple[float, ...]:
        camp, cell = text[2:-1].split(",", 1)
        kind = cell.strip().split("(")[0]
        if kind == "rest":
            shade = int(camp) / 7
            return (1 - 0.55 * shade, 1 - 0.25 * shade, 1 - 0.65 * shade)
        return colours[kind]

    columns = len(panels[0]["snapshots"])
    fig, axes = plt.subplots(len(panels), columns, figsize=(11, 1.15 * len(panels) + 0.6))
    for row, panel in zip(axes, panels):
        row[0].set_ylabel(panel["title"], rotation=0, ha="right", va="center", fontsize=9)
        for ax, snap in zip(row, panel["snapshots"]):
            image = np.array([colour(c) for c in snap["cells"]])
            ax.imshow(image.reshape(FIELD["height"], FIELD["width"], 3), interpolation="nearest")
            ax.set_xticks([])
            ax.set_yticks([])
    for ax, snap in zip(axes[0], panels[0]["snapshots"]):
        ax.set_title(f"time {snap['t']}", fontsize=9)
    fig.text(0.5, 0.01, "orange: making cAMP    blue: recovering    green: resting cell, "
             "darker with more cAMP    white: resting, no cAMP    grey: no cell",
             ha="center", fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(path, dpi=110)


@app.command()
def install() -> None:
    """Clone rdc at the pinned revision into .cache/ (nothing is built)."""
    if not RDC.is_dir():
        subprocess.run(["git", "clone", "--quiet", "https://github.com/ihh/rdc", str(RDC)], check=True)
    subprocess.run(["git", "-C", str(RDC), "checkout", "--quiet", REV], check=True)
    typer.echo(f"rdc {REV[:7]} at {RDC}")


@app.command()
def run() -> None:
    """Run both experiments; write results.yaml and waves.png beside this file."""
    networks = run_networks()
    relay_module = module_to_boolean(load_module(RELAY_MODULE))
    relay, sweep, panels = run_relay()
    results = {
        "rdc_revision": REV,
        "boolean_scenarios": networks,
        "relay_as_boolean_network": {
            f"camp_degradation_{'on' if value else 'off'}": [
                {"kind": a.kind, "on": a.always_on}
                for a in attractors(relay_module, {"camp_degradation": value})
            ]
            for value in (True, False)
        },
        "relay_scenarios": relay,
        "relay_density_sweep": sweep,
    }
    (HERE / "results.yaml").write_text(
        "# Written by run.py; do not edit.\n" + yaml.safe_dump(results, sort_keys=False)
    )
    draw(panels, HERE / "waves.png")
    typer.echo(f"Boolean scenarios agreeing: {sum(r['agrees'] for r in networks)}/{len(networks)}")
    for row in relay:
        typer.echo(f"{row['wiring']:32} {row['scenario']:10} expected {row['expected']} "
                   f"got {row['observed']}, settles {row['runs_that_settle_between_stimuli']}, "
                   f"cAMP {row['camp_left_at_end_0_to_7']}")
    typer.echo("Density: " + ", ".join(
        f"{s['density']}: {s['runs_reaching_far_side']}/{s['runs']}" for s in sweep))


def p38_demo_program(scenario_id: str) -> str:
    """A curated p38 scenario as rdc rules, with colours and an all-off start."""
    doc = load_module("p38_cascade")
    scenario = next(s for s in boolean_models(doc)[0]["scenarios"] if s["id"] == scenario_id)
    model = module_to_boolean(doc, removed_connections=_removed(scenario))
    fixed = _settings(scenario)
    start = ", ".join(str(int(fixed.get(v, False))) for v in model.variables)
    lines = [f"% State: s({', '.join(model.variables)})", network_program(model, fixed)]
    for p38, mkp1, colour in ((1, 0, "#ffd166"), (1, 1, "#e07a5f"),
                              (0, 1, "#2a6f97"), (0, 0, "#0d1b2a")):
        shown = {"p38_mapk": str(p38), "p38_negative_regulation": str(mkp1)}
        state = ", ".join(shown.get(v, "_") for v in model.variables)
        lines.append(f"color(s({state}), '{colour}').")
    return "\n".join([*lines, f"init(s({start}), 1)."])


@app.command()
def demo(
    out: Path = typer.Option(
        Path.home() / ".cache" / "aigr-rdc-demo", help="Folder to build (it is replaced)."
    ),
    port: int = typer.Option(8070, help="Port shown in the serve command."),
) -> None:
    """Build a self-contained browser demo: rdc's viewer, our models and a guide page."""
    programs = {
        name: relay_program(off, WIRINGS[wiring]) + DEMO_FIRING
        for name, (_, wiring, off) in DEMO_RELAY.items()
    }
    programs |= {name: p38_demo_program(sid) for name, (_, sid) in DEMO_P38.items()}
    compile_models(programs)
    marker = out / ".aigr-rdc-demo"
    if out.exists():
        if not marker.is_file():
            raise typer.BadParameter(f"{out} exists and was not made by this command")
        shutil.rmtree(out)
    for part in ("viewer", "runtime"):
        shutil.copytree(RDC / part, out / part, ignore=shutil.ignore_patterns("local"))
    marker.touch()
    catalogue = []
    for name in programs:
        folder = out / "viewer" / "models" / "local" / name
        folder.mkdir(parents=True)
        for built in ("model.wasm", "model.json"):
            shutil.copy(WORK / name / built, folder)
        shutil.copy(WORK / f"{name}.pl", folder / "source.pl")
        relay = name in DEMO_RELAY
        catalogue.append({
            "name": f"local/{name}", "title": (DEMO_RELAY if relay else DEMO_P38)[name][0],
            "pace": "time", "speed": 42 if relay else 38,
            "source": f"models/local/{name}.pl", "sourceUrl": f"models/local/{name}/source.pl",
        })
    (out / "viewer" / "models" / "local" / "index.json").write_text(json.dumps(catalogue, indent=1))
    shutil.copy(HERE / "demo.html", out / "index.html")
    typer.echo(f"Built {out}. Serve it with:")
    typer.echo(f"python3 -m http.server {port} --bind 127.0.0.1 --directory {out}")


if __name__ == "__main__":
    app()
