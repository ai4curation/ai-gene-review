"""Group modules under Gene Ontology categories for the module index.

Modules have no curated hierarchy of their own. This derives one from the GO
terms on each module's root node, so it follows the ontology and needs no
upkeep when a module is added. Nothing is written back to the module files.

Categories are the generic GO slim plus a few broader terms (``EXTRA_CATEGORIES``)
that catch processes the slim leaves out. A module belongs to every category that
is one of its terms or an is-a/part-of ancestor of one, and is labelled with the
most specific of those.

Each module is grouped on one basis. Biological process is used when the root
node has any process term. Otherwise (mostly protein complexes) cellular
component is used. A module with neither is reported as unplaced, never guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Iterable, Mapping

from ai_gene_review.module_process_conformance import (
    BIOLOGICAL_PROCESS,
    OakGoProcessGraph,
    TermSetLookup,
    _go_ids,
)

CELLULAR_COMPONENT = "GO:0005575"
MOLECULAR_FUNCTION = "GO:0003674"
SLIM = "goslim_generic"

# Broad terms added to the slim. They hold modules whose process has no slim
# category and give the slim categories parents to nest under.
# The labels are GO's own; an integration test checks each against its id.
EXTRA_CATEGORIES = {
    "GO:0008152": "metabolic process",
    "GO:0044281": "small molecule metabolic process",
    "GO:0043170": "macromolecule metabolic process",
    "GO:0009308": "amine metabolic process",
    "GO:0016043": "cellular component organization",
    "GO:0006810": "transport",
    "GO:0051179": "localization",
    "GO:0050896": "response to stimulus",
    "GO:0006950": "response to stress",
    "GO:0042221": "response to chemical",
    "GO:0065007": "biological regulation",
    "GO:0042592": "homeostatic process",
    "GO:0032502": "developmental process",
    "GO:0032501": "multicellular organismal process",
    "GO:0044419": "biological process involved in interspecies interaction between organisms",
    "GO:0016032": "viral process",
    "GO:0032991": "protein-containing complex",
    "GO:1902494": "catalytic complex",
    "GO:0098796": "membrane protein complex",
    "GO:1990351": "transporter complex",
    "GO:0005667": "transcription regulator complex",
    "GO:0016020": "membrane",
    "GO:0042995": "cell projection",
}


@dataclass
class Placement:
    """Where one module sits. ``basis`` is a root GO id, or None when unplaced."""

    basis: str | None
    categories: frozenset[str] = frozenset()
    most_specific: list[str] = field(default_factory=list)


@dataclass
class CategoryNode:
    """A category in the display tree, counting each module below it once."""

    id: str
    label: str
    count: int
    children: list[CategoryNode] = field(default_factory=list)


@dataclass
class Projection:
    """The placement of every module, and the category trees that hold them."""

    placements: dict[str, Placement]
    trees: list[CategoryNode]
    labels: dict[str, str]
    unknown_terms: dict[str, list[str]]

    @property
    def unplaced(self) -> int:
        """Number of modules with neither a process nor a component term."""
        return sum(p.basis is None for p in self.placements.values())


def root_go_terms(data: Mapping[str, Any]) -> list[str]:
    """GO ids on a module document's root node.

    >>> root_go_terms({"module": {"concepts": [{"term": {"id": "GO:1"}}, {}]}})
    ['GO:1']
    """
    module = data.get("module")
    return _go_ids(module.get("concepts")) if isinstance(module, dict) else []


def most_specific(terms: Iterable[str], ancestors: TermSetLookup) -> frozenset[str]:
    """Drop every term that is an ancestor of another in the set.

    >>> up = {"GO:kinase": frozenset({"GO:signal"})}
    >>> sorted(most_specific(["GO:signal", "GO:kinase", "GO:x"], lambda t: up.get(t, frozenset())))
    ['GO:kinase', 'GO:x']
    """
    kept = frozenset(terms)
    return kept - frozenset().union(*(ancestors(t) for t in kept))


def project_modules(
    terms_by_module: Mapping[str, list[str]],
    categories: Iterable[str],
    ancestors: TermSetLookup,
    label: Callable[[str], str | None],
) -> Projection:
    """Place each module under the categories its root GO terms fall in."""
    roots = (BIOLOGICAL_PROCESS, CELLULAR_COMPONENT)
    # Some slim functions are part_of a process; they are not process categories.
    category_set = frozenset(
        c
        for c in categories
        if c not in roots and MOLECULAR_FUNCTION not in ancestors(c) | {c}
    )
    by_root = {
        root: {c for c in category_set if root in ancestors(c)} for root in roots
    }

    placements: dict[str, Placement] = {}
    unknown: dict[str, list[str]] = {}
    for key, terms in terms_by_module.items():
        # An obsolete term still has a label but no ancestors, so it cannot place.
        missing = [t for t in terms if (label(t) or "obsolete ").startswith("obsolete ")]
        if missing:
            unknown[key] = missing
        lineages = [ancestors(t) | {t} for t in terms]
        placement = Placement(basis=None)
        for root in roots:
            below = [lineage for lineage in lineages if root in lineage]
            if not below:
                continue
            found = frozenset().union(*below) & by_root[root]
            specific = most_specific(found, ancestors)
            placement = Placement(
                basis=root,
                categories=found | {root},
                most_specific=sorted(specific, key=lambda c: label(c) or c),
            )
            break
        placements[key] = placement

    def build(category: str, pool: set[str]) -> CategoryNode:
        below = {c for c in pool if category in ancestors(c)}
        direct = {c for c in below if not (ancestors(c) & below)}
        return CategoryNode(
            id=category,
            label=label(category) or category,
            count=sum(category in p.categories for p in placements.values()),
            children=sorted(
                (build(c, below) for c in direct), key=lambda n: (-n.count, n.label)
            ),
        )

    # An empty process category is a gap in coverage. An empty component is not:
    # its modules may simply be grouped by process, so it is left out.
    occupied = frozenset().union(*(p.categories for p in placements.values()))
    return Projection(
        placements=placements,
        trees=[
            build(BIOLOGICAL_PROCESS, by_root[BIOLOGICAL_PROCESS]),
            build(CELLULAR_COMPONENT, by_root[CELLULAR_COMPONENT] & occupied),
        ],
        labels={c: label(c) or c for c in category_set | set(roots)},
        unknown_terms=unknown,
    )


def project_with_oak(
    terms_by_module: Mapping[str, list[str]], go: OakGoProcessGraph
) -> tuple[Projection | None, str | None]:
    """Project over the GO snapshot; return ``(None, reason)`` if it is unusable.

    The ontology is not opened when no module carries a GO term.
    """
    if not any(terms_by_module.values()):
        return None, None
    slim = go.subset_members(SLIM)
    if not slim:
        return None, go.failure or f"GO snapshot has no {SLIM} members."
    projection = project_modules(
        terms_by_module, slim | EXTRA_CATEGORIES.keys(), go.ancestors, go.label
    )
    # A lookup that failed part-way leaves an incomplete grouping; do not show it.
    return (None, go.failure) if go.failure else (projection, None)
