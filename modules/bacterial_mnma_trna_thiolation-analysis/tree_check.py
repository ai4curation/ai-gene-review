"""List the PANTHER tree leaves under every PAINT node of the Tus relay / MnmA families.

Run from anywhere inside the checkout:

    uv run python modules/bacterial_mnma_trna_thiolation-analysis/tree_check.py [PTHR...]
    uv run python modules/bacterial_mnma_trna_thiolation-analysis/tree_check.py --restamp

With no arguments it checks the six module families in ``DEFAULT_FAMILIES``. Writes
``tree-check.txt`` next to this script. Trees are loaded with
``ai_gene_review.etl.panther_trees.load_family`` (the cached compact reference-genome
tree under ``.cache/panther_trees/<release>/`` or the PANTHER treeinfo service). PAINT
rows come from each family's ``<PTHR>-paint.tsv``. Nothing is hard-coded: every line is
derived from the tree and the PAINT table. The output opens with the pinned PANTHER
release and, per family, the PAINT snapshot date(s), because node ids and leaf sets are
release-specific. Each family gets a leaf inventory and a list of every internal node
with the leaves it covers, so a narrower clade (for example a target for a moved IBD)
can be cited from this output. A family with no PAINT table says so explicitly.
``--restamp`` rewrites only the release header and PAINT lines of an existing output,
for when the PANTHER service cannot be reached. It refuses unless every family has a cached
tree for the pinned release; ``--restamp --force`` skips that check after a manual one.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

from ai_gene_review.etl.panther_families import PANTHER_RELEASE
from ai_gene_review.etl.panther_trees import leaves_below, load_family

DEFAULT_FAMILIES = ["PTHR33279", "PTHR34874", "PTHR38780", "PTHR37526", "PTHR37010", "PTHR11933"]
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PANTHER = REPO / "interpro" / "panther"
OUT = HERE / "tree-check.txt"


def fmt(info: dict) -> str:
    return f"UniProtKB:{info['uniprot']} {info['symbol']} [{info['organism']}] {info['subfamily']}"


def read_paint(fam: str) -> list[dict] | None:
    paint = PANTHER / fam / f"{fam}-paint.tsv"
    if not paint.exists():
        return None
    with paint.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def header(families: list[str]) -> str:
    return (f"# PANTHER release {PANTHER_RELEASE} reference trees (ai_gene_review.etl.panther_families"
            f".PANTHER_RELEASE); families: {', '.join(families)}")


def paint_line(fam: str, rows: list[dict] | None) -> str:
    if rows is None:
        return f"  no PAINT rows for {fam}: interpro/panther/{fam}/{fam}-paint.tsv does not exist"
    dates = sorted({r["date"] for r in rows if r.get("date")})
    return f"  PAINT snapshot date(s) for {fam}: {', '.join(dates) or 'none recorded'}"


def family_lines(fam: str) -> list[str]:
    tree = load_family(fam, cache_dir=REPO / ".cache" / "panther_trees")
    if tree is None:
        return [f"{fam}: tree could not be loaded"]
    rows = read_paint(fam)
    leaves = tree["leaves"]
    sfc = Counter(v["subfamily"] for v in leaves.values())
    lines = [f"== {fam}: {len(leaves)} reference-tree leaves; subfamilies "
             + ", ".join(f"{k}={v}" for k, v in sorted(sfc.items())), paint_line(fam, rows)]
    for leaf in sorted(leaves, key=lambda x: (leaves[x]["subfamily"], leaves[x]["organism"])):
        lines.append(f"  leaf {leaf}: {fmt(leaves[leaf])}")
    for node, below in sorted(tree["under"].items(), key=lambda kv: (-len(kv[1]), kv[0])):
        members = ", ".join(f"{leaves[x]['symbol']} [{leaves[x]['organism']}]" for x in sorted(below))
        lines.append(f"  clade {node}: {len(below)} leaves: {members}")
    seen: set[str] = set()
    for r in rows or []:
        node = r["node"]
        if node in seen:
            continue
        seen.add(node)
        terms = "; ".join(f"{x['go_id']} {x['evidence']}{' NOT' if x['negated'] == 'true' else ''}"
                          for x in rows if x["node"] == node)
        clade = leaves_below(tree, node)
        lines.append(f"  node {node} ({terms}): {len(clade)} leaves")
        for leaf in sorted(clade):
            lines.append(f"    {fmt(leaves[leaf])}")
    return lines


def restamp() -> list[str]:
    """Refresh the release header and PAINT lines of an existing output without refetching trees.

    ``load_family`` only ever returns a tree served for the pinned release, so an output it
    produced is a release-``PANTHER_RELEASE`` output. Tree lines are kept as they are.
    """
    old = OUT.read_text(encoding="utf-8").splitlines()
    body = [x for x in old if not x.startswith("# PANTHER release ")
            and not x.startswith("  PAINT snapshot date(s) for ")
            and not x.startswith("  no PAINT rows for ")]
    families = [x.split()[1].rstrip(":") for x in body if x.startswith("== ")]
    cache = REPO / ".cache" / "panther_trees" / PANTHER_RELEASE
    missing = [f for f in families if not (cache / f"{f}.json.gz").exists()]
    if missing and "--force" not in sys.argv:
        raise SystemExit(
            f"--restamp: no release-{PANTHER_RELEASE} cached tree for {', '.join(missing)} under {cache}; "
            "the release of the existing tree lines cannot be confirmed (pass --force only after checking it)")
    lines = [header(families)]
    for x in body:
        lines.append(x)
        if x.startswith("== "):
            fam = x.split()[1].rstrip(":")
            lines.append(paint_line(fam, read_paint(fam)))
    return lines


def main(argv: list[str]) -> None:
    if argv[:1] == ["--restamp"]:
        lines = restamp()
    else:
        families = argv or DEFAULT_FAMILIES
        lines = [header(families)]
        for fam in families:
            lines.extend(family_lines(fam))
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main(sys.argv[1:])
