"""Validate ``family.clade_nodes``: PANTHER tree nodes used as clade selectors.

A clade node says "the proteins meant here are the ones below this node of the
family tree". Unlike ``ancestral_nodes`` it makes no claim that a function arose at
the node, so it needs no PAINT IBD. It is checked against the family tree of the
pinned PANTHER release (``ai_gene_review.etl.panther_trees``):

* each id is a well-formed ``PANTHER:PTN<digits>``, and a ``label``, when given, is
  the bare node id (a PTN has no name, so any other label is invented);
* the descriptor names a PANTHER family (in ``term`` or ``family_terms``), which
  says whose tree the node belongs to;
* each node is a node of one of those trees;
* every representative member that is a leaf of one of those trees sits below at
  least one of the descriptor's clade nodes (several nodes are read as a union).

A tree that cannot be loaded, or a descriptor none of whose representative members
is in the tree, only warns: the node is then not checked, never assumed wrong.

>>> tree = {"leaves": {"PTN3": {"uniprot": "P1"}}, "under": {"PTN1": ["PTN3"]}}
>>> use = CladeNodeUse("$.f.clade_nodes", ("PANTHER:PTN1",), frozenset({"PTHR1"}), frozenset({"P1"}))
>>> validate_clade_nodes([use], lambda family: tree)
([], [])
>>> use = CladeNodeUse("$.f.clade_nodes", ("PANTHER:PTN9",), frozenset({"PTHR1"}), frozenset({"P1"}))
>>> validate_clade_nodes([use], lambda family: tree)[0]
['$.f.clade_nodes: PANTHER:PTN9 is not a node of the PANTHER tree of PTHR1']
"""

from __future__ import annotations

import re
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from typing import Any

from ai_gene_review.etl.panther_trees import leaf_nodes_for, leaves_below

PTN_ID_RE = re.compile(r"^PANTHER:PTN\d+$")
PANTHER_FAMILY_RE = re.compile(r"^PANTHER:(PTHR\d+)(?::SF\d+)?$")

#: Returns the compact tree of a PANTHER family (see ``panther_trees.compact_tree``), or None.
TreeLoader = Callable[[str], dict[str, Any] | None]


@dataclass(frozen=True)
class CladeNodeUse:
    """The clade nodes of one family descriptor, with what they are checked against."""

    path: str
    ptn_curies: tuple[str, ...]
    #: PANTHER family ids (``PTHR<digits>``) named by the descriptor's ``term`` and ``family_terms``.
    families: frozenset[str]
    representative_accessions: frozenset[str]
    #: ``(curie, label)`` of the nodes whose label is not the bare node id.
    mislabelled: tuple[tuple[str, str], ...] = ()


def _term_id(descriptor: object) -> str:
    """The ``term.id`` of a descriptor, or '' when it has none."""
    term = descriptor.get("term") if isinstance(descriptor, dict) else None
    identifier = term.get("id") if isinstance(term, dict) else None
    return identifier if isinstance(identifier, str) else ""


def _as_list(value: object) -> list:
    """Return ``value`` as a list (None becomes empty, a scalar a singleton)."""
    if value is None:
        return []
    return value if isinstance(value, list) else [value]


def iter_clade_node_uses(obj: object, path: str = "$") -> Iterator[CladeNodeUse]:
    """Yield one :class:`CladeNodeUse` per descriptor that declares ``clade_nodes``.

    >>> family = {"term": {"id": "PANTHER:PTHR1:SF2"}, "family_terms": [{"id": "PANTHER:PTHR2"}],
    ...           "clade_nodes": [{"term": {"id": "PANTHER:PTN1"}}],
    ...           "representative_members": [{"term": {"id": "UniProtKB:P1-2"}}]}
    >>> use = next(iter_clade_node_uses({"family": family}))
    >>> use.path, use.ptn_curies, sorted(use.families), sorted(use.representative_accessions)
    ('$.family.clade_nodes', ('PANTHER:PTN1',), ['PTHR1', 'PTHR2'], ['P1'])
    """
    if isinstance(obj, dict):
        if isinstance(obj.get("clade_nodes"), list) and obj["clade_nodes"]:
            curies = [_term_id(obj), *(t.get("id", "") for t in _as_list(obj.get("family_terms")) if isinstance(t, dict))]
            families = frozenset(m.group(1) for c in curies if isinstance(c, str) and (m := PANTHER_FAMILY_RE.match(c)))
            accessions = frozenset(
                identifier.split(":", 1)[1].split("-")[0]
                for member in _as_list(obj.get("representative_members"))
                if (identifier := _term_id(member)).startswith("UniProtKB:")
            )
            yield CladeNodeUse(
                path=f"{path}.clade_nodes",
                ptn_curies=tuple(_term_id(node) or "<missing>" for node in obj["clade_nodes"]),
                mislabelled=tuple(
                    (_term_id(node), label)
                    for node in obj["clade_nodes"]
                    if isinstance(node, dict)
                    and isinstance(node.get("term"), dict)
                    and _term_id(node)
                    and (label := node["term"].get("label")) is not None
                    and label != _term_id(node).split(":", 1)[-1]
                ),
                families=families,
                representative_accessions=accessions,
            )
        for key, value in obj.items():
            yield from iter_clade_node_uses(value, f"{path}.{key}")
    elif isinstance(obj, list):
        for index, item in enumerate(obj):
            yield from iter_clade_node_uses(item, f"{path}[{index}]")


def validate_clade_nodes(uses: list[CladeNodeUse], load_tree: TreeLoader) -> tuple[list[str], list[str]]:
    """Check clade nodes against their family trees; returns ``(errors, warnings)``."""
    errors: list[str] = []
    warnings: list[str] = []
    for use in uses:
        errors.extend(
            f"{use.path}: the label of {curie} must be the bare node id, got {label!r}"
            for curie, label in use.mislabelled
        )
        malformed = [c for c in use.ptn_curies if not PTN_ID_RE.match(c)]
        if malformed:
            errors.extend(f"{use.path}: expected clade node id PANTHER:PTN<digits>, got {c}" for c in malformed)
            continue
        if not use.families:
            errors.append(
                f"{use.path}: the descriptor names no PANTHER family in term or family_terms, "
                "so the tree its clade nodes belong to is unknown"
            )
            continue
        trees = {family: tree for family in sorted(use.families) if (tree := load_tree(family)) is not None}
        missing = sorted(use.families - trees.keys())
        if missing:
            warnings.append(
                f"{use.path}: the PANTHER tree of {', '.join(missing)} is not available; "
                "clade nodes were not checked against it"
            )
        if not trees:
            continue
        named = ", ".join(trees)
        below: set[str] = set()
        unplaced = False
        for curie in use.ptn_curies:
            node = curie.split(":", 1)[1]
            found = [leaf for tree in trees.values() for leaf in leaves_below(tree, node)]
            if not found:
                unplaced = True
                if not missing:
                    errors.append(f"{use.path}: {curie} is not a node of the PANTHER tree of {named}")
            below.update(found)
        if unplaced:
            # The clade is not fully known, so its members cannot be judged against it.
            continue
        in_tree = {
            accession: {leaf for tree in trees.values() for leaf in leaf_nodes_for(tree, accession)}
            for accession in sorted(use.representative_accessions)
        }
        outside = [accession for accession, leaves in in_tree.items() if leaves and not leaves & below]
        for accession in outside:
            errors.append(
                f"{use.path}: representative member {accession} is in the tree of {named} "
                f"but below none of {', '.join(use.ptn_curies)}"
            )
        if use.representative_accessions and not any(in_tree.values()):
            warnings.append(
                f"{use.path}: no representative member is a leaf of the tree of {named}, "
                "so the clade was not checked against the members"
            )
    return errors, warnings
