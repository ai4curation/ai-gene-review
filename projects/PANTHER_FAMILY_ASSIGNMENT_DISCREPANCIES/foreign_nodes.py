"""List what still relies on PAINT nodes filed under the wrong PANTHER family.

PAINT slices used to be built from InterPro member lists, so some hold rows on nodes of
another family's tree (#11413). ``just fetch-panther-paint`` now takes a family's nodes from
PANTHER's own node table, but a slice that a review, module or quote relies on cannot be
rebuilt until that file is corrected. This lists those files. It never edits them.

Work through a family by moving or dropping what is listed under it, then run
``just fetch-panther-paint <FAMILY>`` and this script again; the entry disappears.

Usage (from the repository root):
    uv run python projects/PANTHER_FAMILY_ASSIGNMENT_DISCREPANCIES/foreign_nodes.py
"""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path
from typing import Any, Iterator

import yaml

from ai_gene_review.etl.panther_families import paint_cache_dir
from ai_gene_review.etl.panther_paint import invert_family_nodes, load_node_tables

ROOT = Path(__file__).resolve().parents[2]
PANTHER = ROOT / "interpro" / "panther"
OUT = Path(__file__).with_name("foreign-nodes.yaml")
CITING_DIRS = ("genes", "modules", "interpro", "gocams", "rules", "projects")
SLICE_RE = re.compile(r"(PTHR\d+)-(?:paint\.tsv|tree-nodes\.yaml)")
Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def load(path: Path) -> Any:
    return yaml.load(path.read_text(), Loader=Loader) or {}


def dicts(node: Any) -> Iterator[dict[str, Any]]:
    """Every mapping in a YAML document, at any depth."""
    for item, _ in sourced(node):
        yield item


def sourced(node: Any, source: str = "") -> Iterator[tuple[dict[str, Any], str]]:
    """Every mapping with the source it cites: its own, or the enclosing reference's ``id``."""
    if isinstance(node, dict):
        source = str(node.get("reference_id") or node.get("source_id") or node.get("id") or source)
        yield node, source
        for value in node.values():
            yield from sourced(value, source)
    elif isinstance(node, list):
        for value in node:
            yield from sourced(value, source)


def squash(text: str) -> str:
    return " ".join(text.split())


def ptn(term_id: Any) -> str:
    return str(term_id or "").split(":")[-1]


def assessments(family: str) -> list[dict[str, Any]]:
    path = PANTHER / family / f"{family}-review.yaml"
    return (load(path).get("node_assessments") or []) if path.exists() else []


def main() -> None:
    family_nodes, _ = load_node_tables(paint_cache_dir(ROOT / ".cache" / "panther"))
    home = {node: next(iter(fams)) for node, fams in invert_family_nodes(family_nodes).items()}

    foreign: dict[str, set[str]] = {}
    own_text: dict[str, str] = {}  # what is left of each such slice; "" when nothing is
    for path in sorted(PANTHER.glob("PTHR*/PTHR*-paint.tsv")):
        family = path.parent.name
        header, *rows = path.read_text().splitlines()
        own = [row for row in rows if home[row.split("\t")[1]] == family]
        if len(own) < len(rows):
            foreign[family] = {row.split("\t")[1] for row in rows} - {row.split("\t")[1] for row in own}
            own_text[family] = squash("\n".join([header, *own])) if own else ""

    cited_by: dict[str, set[str]] = defaultdict(set)
    for directory in CITING_DIRS:
        for path in sorted((ROOT / directory).rglob("*.yaml")):
            if path == OUT or not set(SLICE_RE.findall(text := path.read_text())) & set(foreign):
                continue
            for item, source in sourced(yaml.load(text, Loader=Loader)):
                match = SLICE_RE.search(source)
                if not match or match[1] not in foreign:
                    continue
                left = own_text[match[1]]
                quote = squash(str(item.get("supporting_text") or ""))
                # A slice left empty is deleted, so every citation of it breaks. Otherwise
                # only a quote from paint.tsv that the family's own rows do not contain does.
                if not left or (match[0].endswith(".tsv") and quote not in left):
                    cited_by[match[1]].add(str(path.relative_to(ROOT)))

    families = []
    for family, nodes in sorted(foreign.items()):
        judged = []
        for item in assessments(family):
            node = ptn(item.get("node_id"))
            if node not in nodes:
                continue
            term = item.get("asserted_term") or {}
            twins = [
                other.get("assessment") for other in assessments(home[node])
                if ptn(other.get("node_id")) == node
                and (other.get("asserted_term") or {}).get("id") == term.get("id")
            ]
            judged.append({
                "node": node,
                "belongs_to": home[node],
                "term": {"id": term.get("id"), "label": term.get("label")},
                "assessment": item.get("assessment"),
                **({"has_proposed_action": True} if item.get("proposed_action") else {}),
                **({"assessment_in_home_review": twins[0]} if twins else {}),
            })
        own_review = f"interpro/panther/{family}/{family}-review.yaml"
        others = sorted(cited_by[family] - ({own_review} if judged else set()))
        families.append({
            "family": family,
            "foreign_nodes": {n: home[n] for n in sorted(nodes)},
            **({"all_rows_foreign": True} if not own_text[family] else {}),
            **({"node_assessments": judged} if judged else {}),
            **({"quoted_by": others} if others else {}),
        })

    modules = []
    for path in sorted((ROOT / "modules").rglob("*.yaml")):
        for item in dicts(load(path)):
            declared = re.search(r"PTHR\d+", str((item.get("term") or {}).get("id")))
            for ancestor in item.get("ancestral_nodes") or []:
                node = ptn((ancestor.get("term") or {}).get("id"))
                if declared and node in home and home[node] != declared[0]:
                    modules.append({
                        "module": str(path.relative_to(ROOT)),
                        "participant": item.get("preferred_term"),
                        "declared_family": declared[0],
                        "node": node,
                        "belongs_to": home[node],
                    })

    header = (
        "# PAINT nodes filed under a family whose PANTHER tree does not contain them, and the\n"
        "# files that rely on them. Generated by foreign_nodes.py; do not edit.\n"
    )
    document = {"families": families, "module_nodes": modules}
    OUT.write_text(header + yaml.safe_dump(document, sort_keys=False, allow_unicode=True, width=100))
    count = sum(len(f.get("node_assessments", [])) for f in families)
    print(
        f"{len(families)} slices with foreign rows; {count} node assessments in "
        f"{sum('node_assessments' in f for f in families)} family reviews; "
        f"{len(modules)} module nodes in {len({m['module'] for m in modules})} modules"
    )


if __name__ == "__main__":
    main()
