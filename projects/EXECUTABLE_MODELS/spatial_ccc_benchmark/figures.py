"""Draw tissues.png and recovery.png from the results files."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import yaml
from simulate import HERE, Condition, decay_length, expression, simulate

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, MUTED, GRID = "#191919", "#666666", "#e6e6e6"
SENDER, ON, OFF, OTHER = ORANGE, BLUE, "#cce3fd", "#efefef"
STATE = {
    "sender": SENDER, "sender_on": SENDER, "responder_on": ON,
    "neither": OFF, "responder_off": OFF, "other": OTHER,
}
METHOD = {
    "liana_target_shift": ("Ligand vs target gene (LIANA+)", BLUE, "o"),
    "ligrec": ("Cell-type test, no positions (squidpy)", ORANGE, "s"),
    "liana_receptor_shift": ("Ligand vs receptor (LIANA+)", AQUA, "^"),
}
TISSUE = {"contact": ("Contact (Notch-Delta)", "DLL1"), "paracrine": ("Diffusing ligand", "TGFB1")}


def clean(ax) -> None:
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#bbbbbb")
    ax.tick_params(colors=MUTED, labelsize=8, length=0)
    ax.grid(axis="y", color=GRID, linewidth=0.7)
    ax.set_axisbelow(True)


def tissues() -> None:
    columns = {"signalling": "Signalling", "mixed": "No signalling, mixed", "clonal": "No signalling, patches"}
    sites = iter(simulate([Condition(t, m) for t in TISSUE for m in columns]))
    fig, axes = plt.subplots(2, 3, figsize=(9, 6.1))
    for row, (tissue, (title, _)) in zip(axes, TISSUE.items()):
        for ax, (layout, heading) in zip(row, columns.items()):
            a = expression(Condition(tissue, layout), next(sites)[-1])
            ax.scatter(*a.obsm["spatial"].T, c=[STATE[s] for s in a.obs["state"]], s=13, linewidths=0)
            ax.set_aspect("equal")
            ax.axis("off")
            if tissue == "contact":
                ax.set_title(heading, fontsize=10, color=INK)
        row[0].text(-0.04, 0.5, title, transform=row[0].transAxes, rotation=90, va="center", ha="right", fontsize=10, color=INK)
    marks = [plt.Line2D([], [], marker="o", ls="", color=c, markersize=7) for c in (SENDER, ON, OFF, OTHER)]
    fig.legend(marks, ["sender", "target gene on", "target gene off", "cannot respond"],
               loc="lower center", ncol=4, frameon=False, fontsize=9, labelcolor=INK)
    fig.tight_layout(rect=(0.01, 0.045, 1, 1))
    fig.savefig(HERE / "tissues.png", dpi=100)


def recovery() -> None:
    rows = yaml.safe_load((HERE / "results.yaml").read_text())["results"]

    def find(tissue: str, **changed) -> dict:
        return next(r for r in rows if r["condition"] == {"tissue": tissue} | changed)

    axes_ = {"signal": ("Signal strength", (0, 0.02, 0.05, 0.1, 0.2, 0.5, 1)),
             "depth": ("Counts per cell (1 = full)", (0.05, 0.1, 0.2, 0.5, 1)),
             "density": ("Share of sites with a cell", (0.2, 0.35, 0.5, 0.7, 0.95))}
    default = {"signal": 1, "depth": 1, "density": 0.95}
    fig, axes = plt.subplots(2, 4, figsize=(12.5, 6))
    for row, (tissue, (title, ligand)) in zip(axes, TISSUE.items()):
        for ax, (key, (name, values)) in zip(row, axes_.items()):
            for method, (_, colour, marker) in METHOD.items():
                y = [find(tissue, **({} if v == default[key] else {key: v}))["share_called"][method][ligand] for v in values]
                ax.plot(range(len(values)), y, color=colour, marker=marker, lw=2, ms=6, mec="white", mew=1)
            ax.set_xticks(range(len(values)), [f"{v:g}" for v in values])
            ax.set_ylim(-0.05, 1.08)
            clean(ax)
            if tissue == "paracrine":
                ax.set_xlabel(name, fontsize=9, color=INK)
        row[0].set_ylabel(f"{title}\nshare of runs finding {ligand}", fontsize=9, color=INK)
        ax = row[3]
        big = find(tissue, size=96)
        for values, colour, marker, text in (
            (big["true_excess_of_responders_by_distance"], MUTED, "D", "truth (cell states)"),
            (big["ligand_target_score_by_distance"], BLUE, "o", "recovered (gene counts)"),
        ):
            v = np.array(values) / values[0]
            ax.plot(range(1, 9), v, color=colour, marker=marker, lw=2, ms=6, mec="white", mew=1, label=text)
        ax.axhline(0, color="#999999", lw=0.8)
        clean(ax)
        ax.set_ylabel("signal relative to distance 1", fontsize=9, color=INK)
        if tissue == "contact":
            ax.legend(frameon=False, fontsize=8, labelcolor=INK)
        else:
            ax.set_xlabel("Distance from sender (cells)", fontsize=9, color=INK)
    axes[0][0].set_title("Weaker signal", fontsize=10, color=INK)
    axes[0][1].set_title("Fewer counts", fontsize=10, color=INK)
    axes[0][2].set_title("Sparser cells", fontsize=10, color=INK)
    axes[0][3].set_title("Range (tissue of 96 x 96)", fontsize=10, color=INK)
    marks = [plt.Line2D([], [], color=c, marker=m, lw=2, ms=6, mec="white") for _, c, m in METHOD.values()]
    fig.legend(marks, [t for t, _, _ in METHOD.values()], loc="lower center", ncol=3, frameon=False, fontsize=9, labelcolor=INK)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(HERE / "recovery.png", dpi=120)


def load(name: str) -> list[dict]:
    return yaml.safe_load((HERE / name).read_text())["results"]


def pick(rows: list[dict], condition: dict) -> dict:
    return next(r for r in rows if r["condition"] == condition)


MODELS = {
    "Contact signal": [{"tissue": "contact"}],
    "Diffusing signal": [{"tissue": "paracrine"}],
    "No signal, mixed": [{"tissue": t, "layout": "mixed"} for t in TISSUE],
    "No signal, patches": [{"tissue": t, "layout": "clonal"} for t in TISSUE],
}
TESTS = {  # name: (file, before, after)
    "Ligand vs target gene (LIANA+)": ("results.yaml", "liana_target", "liana_target_shift"),
    "Ligand vs receptor (LIANA+)": ("results.yaml", "liana_receptor", "liana_receptor_shift"),
    "MISTy, touching cells": ("misty.yaml", "juxta", "juxta_shift"),
    "MISTy, cells further out": ("misty.yaml", "para", "para_shift"),
}


def patch_rates() -> dict[str, dict[str, tuple[float, float]]]:
    """Share of patch decoys reported, before and after, for each test and model."""
    return {
        test: {
            model: tuple(
                float(np.mean([pick(load(file), c)["share_called"][m]["own_patches"] for c in cs])) for m in (before, after))
            for model, cs in MODELS.items()
        } for test, (file, before, after) in TESTS.items()
    }


def nulls() -> None:
    """Patch decoys reported before and after the patch-preserving null."""
    rates = patch_rates()
    fig, axes = plt.subplots(1, 4, figsize=(12.5, 2.9), sharey=True, sharex=True)
    top = max(max(v) for r in rates.values() for v in r.values())
    for ax, model in zip(axes, MODELS):
        for y, r in enumerate(rates.values()):
            before, after = r[model]
            ax.plot([before, after], [y, y], color="#bbbbbb", lw=2, zorder=1)
            ax.scatter(before, y, s=70, color=ORANGE, marker="s", edgecolors="white", zorder=2)
            ax.scatter(after, y, s=70, color=BLUE, edgecolors="white", zorder=3)
        ax.set_title(model, fontsize=10, color=INK)
        ax.set_yticks(range(len(rates)), list(rates))
        ax.set_ylim(len(rates) - 0.5, -0.5)
        ax.set_xlim(-0.03, top + 0.05)
        ax.xaxis.set_major_formatter(lambda v, _: f"{v:.0%}")
        clean(ax)
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", color=GRID, linewidth=0.7)
    fig.supxlabel("Share of patch decoys falsely reported", fontsize=9, color=INK, y=0.13)
    marks = [plt.Line2D([], [], marker=m, ls="", color=c, markersize=8) for m, c in (("s", ORANGE), ("o", BLUE))]
    fig.legend(marks, ["single cells shuffled", "whole tissue shifted"], loc="lower center", ncol=2, frameon=False, fontsize=9, labelcolor=INK)
    fig.tight_layout(rect=(0, 0.13, 1, 1))
    fig.savefig(HERE / "nulls.png", dpi=120)


def sweeps() -> None:
    """How often each tool finds the planted pair as the signal weakens or its range changes."""
    tools = {
        "Ligand vs target (LIANA+)": ("results.yaml", "liana_target_shift", BLUE, "o"),
        "MISTy, touching cells": ("misty.yaml", "juxta_shift", ORANGE, "s"),
        "MISTy, cells further out": ("misty.yaml", "para_shift", AQUA, "^"),
        "COMMOT vs target gene (3 runs)": ("commot.yaml", "shift", "#f2a600", "D"),
    }
    strengths = (0, 0.02, 0.05, 0.1, 0.2, 0.5, 1)
    losses = (2.0, 1.0, 0.5, 0.125)
    panels = [
        ("Contact: signal strength", [{"tissue": "contact"} | ({} if v == 1 else {"signal": float(v)}) for v in strengths], strengths, "DLL1"),
        ("Diffusing: signal strength", [{"tissue": "paracrine"} | ({} if v == 1 else {"signal": float(v)}) for v in strengths], strengths, "TGFB1"),
        ("Diffusing: range (cells)", [{"tissue": "paracrine"} | ({} if v == 0.5 else {"loss": v}) for v in losses],
         [round(decay_length(v), 1) for v in losses], "TGFB1"),
    ]
    fig, axes = plt.subplots(1, 3, figsize=(12.5, 3.9))
    for ax, (title, wanted, names, ligand) in zip(axes, panels):
        for text, (file, method, colour, marker) in tools.items():
            rows = load(file)
            # COMMOT was also run told the wrong range; the first row is the right one.
            y = [next((r["share_called"][method][ligand] for r in rows if r["condition"] == c), None) for c in wanted]
            at = [i for i, v in enumerate(y) if v is not None]
            ax.plot(at, [y[i] for i in at], color=colour, marker=marker, lw=2, ms=7, mec="white", mew=1, label=text)
        ax.set_xticks(range(len(names)), [f"{v:g}" for v in names])
        ax.set_ylim(-0.05, 1.08)
        ax.set_title(title, fontsize=10, color=INK)
        clean(ax)
    axes[0].set_ylabel("share of runs finding the planted pair", fontsize=9, color=INK)
    fig.legend(*axes[0].get_legend_handles_labels(), loc="lower center", ncol=4, frameon=False, fontsize=9, labelcolor=INK)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(HERE / "sweeps.png", dpi=120)


def draw() -> None:
    tissues()
    recovery()
    nulls()
    sweeps()
