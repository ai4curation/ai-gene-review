#!/usr/bin/env python
"""Derived quality-control statistics for module documents.

This module computes the derived stats surfaced on rendered module pages:

1. ``run_data_qc`` -- LinkML recommended-field compliance (via ``linkml-data-qc``)
2. ``leaf_nodes_missing_representatives`` -- terminal nodes in concrete modules
   that do not ground to any concrete protein representative or concrete
   non-protein participant unless explicitly marked as intentionally
   distributed/open-ended
3. ``intentionally_ungrounded_leaf_nodes`` -- leaf nodes explicitly left
   distributed/open-ended after curator review
4. ``conformance_violations`` -- for every node declaring ``conforms_to`` a
   template motif, whether the bundle's tiers and connection topology match it
5. ``module_gene_review_summary`` -- for every ``UniProtKB`` grounding in a module,
   whether the gene has a review, whether that review is complete, and whether it
   has deep research
6. ``module_deep_research`` -- whether the module document as a whole has an
   associated deep-research report
7. ``function_conformance`` -- whether annoton molecular functions agree with
   gene reviews/core functions and curated family-level function assessments

The functions are deliberately pure (apart from the filesystem-scanning helpers)
so they can be unit-tested directly against the YAML documents in ``modules/``.
"""

from __future__ import annotations

import re
from functools import cache
from pathlib import Path
from typing import Any, Callable, Optional

from ai_gene_review.yaml_utils import as_list, safe_load

DEFAULT_SCHEMA_PATH = Path(__file__).parent / "schema" / "gene_review.yaml"

# Repository modules directory, used to resolve conformance `template` references.
DEFAULT_MODULES_DIR = Path("modules")

# A predicate (child_curie, parent_curie) -> bool answering "is child a subclass
# of parent?". Conformance tier matching uses it to accept a more specific term
# than the template's. Default is identity (exact-term) matching only.
SubclassPredicate = Callable[[str, str], bool]

# Selector descriptor term IDs that identify a concrete protein.
_UNIPROT_TERM_PREFIXES = ("UniProtKB:",)

# Concrete non-protein participants that intentionally have no UniProtKB entry.
_CONCRETE_NONPROTEIN_TERM_PREFIXES = ("FB:FBgn", "NCBIGene:")

# Action values that mean an annotation has not actually been adjudicated yet.
_UNREVIEWED_ACTIONS = {"PENDING", "UNDECIDED", "", None}


def base_accession(curie_or_id: Any) -> Optional[str]:
    """Return the bare UniProt accession for a curie or id, dropping isoform suffix.

    >>> base_accession("UniProtKB:Q9NPJ1")
    'Q9NPJ1'
    >>> base_accession("UniProtKB:P19544-1")
    'P19544'
    >>> base_accession("Q9NPJ1")
    'Q9NPJ1'
    >>> base_accession(None) is None
    True
    """
    if not curie_or_id:
        return None
    text = str(curie_or_id)
    if ":" in text:
        text = text.split(":", 1)[1]
    # Drop a UniProt isoform suffix (e.g. P19544-1 -> P19544).
    return text.split("-", 1)[0] or None


# ---------------------------------------------------------------------------
# Module tree traversal
# ---------------------------------------------------------------------------


def iter_nodes(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return every module node, including the root and all nested descendants.

    Nodes are reachable via ``parts[].node`` and ``variant_sets[].variants[]``.
    """
    nodes: list[dict[str, Any]] = []

    def walk(node: Any) -> None:
        if not isinstance(node, dict):
            return
        nodes.append(node)
        for part in as_list(node.get("parts")):
            if isinstance(part, dict):
                walk(part.get("node"))
        for variant_set in as_list(node.get("variant_sets")):
            if isinstance(variant_set, dict):
                for variant in as_list(variant_set.get("variants")):
                    walk(variant)

    walk(data.get("module"))
    return nodes


def is_leaf_node(node: dict[str, Any]) -> bool:
    """Return True when a node has no child parts, no variant sets and no module_ref.

    A ``module_ref`` node is not terminal: the referenced module supplies its
    content (and its grounding).

    >>> is_leaf_node({"id": "a"})
    True
    >>> is_leaf_node({"id": "a", "parts": [{"node": {"id": "b"}}]})
    False
    >>> is_leaf_node({"id": "a", "module_ref": "mitophagy"})
    False
    """
    return (
        not as_list(node.get("parts"))
        and not as_list(node.get("variant_sets"))
        and not node.get("module_ref")
    )


def is_intentionally_ungrounded_node(node: dict[str, Any]) -> bool:
    """Return True when a terminal node deliberately has no representative.

    >>> is_intentionally_ungrounded_node({"intentionally_ungrounded": True})
    True
    >>> is_intentionally_ungrounded_node({})
    False
    """
    return bool(node.get("intentionally_ungrounded"))


def module_scope(data: dict[str, Any]) -> Optional[str]:
    """Return the normalized module scope, if declared."""
    scope = data.get("scope")
    if scope is None and isinstance(data.get("module"), dict):
        scope = data["module"].get("scope")
    if scope is None:
        return None
    return str(scope).strip().upper() or None


def is_abstract_module(data: dict[str, Any]) -> bool:
    """Return True when the document declares an abstract module/template."""
    return module_scope(data) == "ABSTRACT"


def _is_uniprot_term_id(term_id: str) -> bool:
    """Return True when a term id is a concrete UniProtKB protein accession."""
    return term_id.startswith(_UNIPROT_TERM_PREFIXES)


def _is_concrete_nonprotein_term_id(term_id: str) -> bool:
    """Return True when a term id can ground a concrete non-protein participant."""
    return term_id.startswith(_CONCRETE_NONPROTEIN_TERM_PREFIXES)


def _selector_groundings(
    selector: Any, term_id_filter: Callable[[str], bool]
) -> list[dict[str, Any]]:
    """Return concrete selector groundings accepted by ``term_id_filter``.

    Only concrete participant descriptors are scanned: ``gene``/
    ``gene_product``, ``ortholog_of``/``homolog_of`` anchors,
    ``protein_complex`` active units that resolve the same way, and a
    ``family``'s ``representative_members``. The ``family.term`` itself is not a
    representative grounding; it can be a PANTHER, RFAM, or other family-level
    identifier.
    """
    if not isinstance(selector, dict):
        return []

    groundings: list[dict[str, Any]] = []

    def add_descriptor(descriptor: Any) -> None:
        if not isinstance(descriptor, dict):
            return
        term = descriptor.get("term")
        term_id = term.get("id") if isinstance(term, dict) else None
        if not isinstance(term_id, str) or not term_id_filter(term_id):
            return
        label = (
            descriptor.get("preferred_term")
            or (term.get("label") if isinstance(term, dict) else None)
            or term_id
        )
        groundings.append({"id": term_id, "label": label})

    # Concrete participants and concrete homology anchors.
    for slot in ("gene", "gene_product", "ortholog_of", "homolog_of"):
        descriptor = selector.get(slot)
        if isinstance(descriptor, dict):
            add_descriptor(descriptor)

    # Protein complex: drill into active units.
    complex_descriptor = selector.get("protein_complex")
    if isinstance(complex_descriptor, dict):
        for unit in as_list(complex_descriptor.get("active_units")):
            if isinstance(unit, dict):
                groundings.extend(
                    _selector_groundings(unit.get("participant"), term_id_filter)
                )

    # Family: representative members are the concrete examples.
    family = selector.get("family")
    if isinstance(family, dict):
        for member in as_list(family.get("representative_members")):
            add_descriptor(member)

    return groundings


def _selector_representative_groundings(selector: Any) -> list[dict[str, Any]]:
    """Return concrete UniProtKB protein groundings for a selector.

    This deliberately excludes descriptors that only name a protein in free
    text. Abstract selectors (``FAMILY`` with no ``representative_members``,
    ``ANY_WITH_FUNCTION``, etc.) also return [].
    """
    return _selector_groundings(selector, _is_uniprot_term_id)


def _selector_concrete_nonprotein_groundings(selector: Any) -> list[dict[str, Any]]:
    """Return concrete non-protein groundings for a selector.

    ncRNAs and other non-protein participants intentionally have no UniProtKB
    accession. When such a role carries a concrete gene identifier (for example
    an NCBIGene id for bacterial SRP RNA or an FBgn id for a Drosophila ncRNA),
    the leaf is fully specified and should not be reported as a missing protein
    representative.
    """
    return _selector_groundings(selector, _is_concrete_nonprotein_term_id)


def node_representative_groundings(node: dict[str, Any]) -> list[dict[str, Any]]:
    """Return all concrete UniProtKB protein groundings in a node's annotons."""
    groundings: list[dict[str, Any]] = []
    for annoton in as_list(node.get("annotons")):
        if isinstance(annoton, dict):
            groundings.extend(
                _selector_representative_groundings(annoton.get("participant"))
            )
    return groundings


def node_concrete_nonprotein_groundings(
    node: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return all concrete non-protein groundings in a node's annotons."""
    groundings: list[dict[str, Any]] = []
    for annoton in as_list(node.get("annotons")):
        if isinstance(annoton, dict):
            groundings.extend(
                _selector_concrete_nonprotein_groundings(annoton.get("participant"))
            )
    return groundings


def _leaf_grounding_summary(node: dict[str, Any]) -> dict[str, Any]:
    selector_types = sorted(
        {
            str(annoton.get("participant", {}).get("selector_type"))
            for annoton in as_list(node.get("annotons"))
            if isinstance(annoton, dict)
            and isinstance(annoton.get("participant"), dict)
        }
    )
    return {
        "id": node.get("id"),
        "label": node.get("label") or node.get("id"),
        "annoton_count": len(as_list(node.get("annotons"))),
        "selector_types": selector_types,
    }


def intentionally_ungrounded_leaf_nodes(
    data: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return terminal nodes deliberately left without concrete groundings."""
    if is_abstract_module(data):
        return []

    flagged: list[dict[str, Any]] = []
    for node in iter_nodes(data):
        if not is_leaf_node(node):
            continue
        if not as_list(node.get("annotons")):
            continue
        if is_intentionally_ungrounded_node(node):
            flagged.append(_leaf_grounding_summary(node))
    return flagged


def leaf_nodes_missing_representatives(
    data: dict[str, Any],
) -> list[dict[str, Any]]:
    """Return leaves lacking a representative protein or non-protein grounding.

    A leaf node (no parts, no variant sets) is flagged when none of its annotons'
    participants resolve to a concrete grounding -- e.g. abstract ``FAMILY`` or
    ``ANY_WITH_FUNCTION`` selectors with no ``representative_members``.
    UniProtKB grounds proteins; concrete non-protein gene ids ground ncRNAs and
    similar participants that cannot carry UniProtKB accessions. Documents
    declared as ``scope: ABSTRACT`` are reusable motifs and skip this
    completeness check. Individual leaf nodes marked ``intentionally_ungrounded``
    are also skipped when a concrete module needs a distributed or open-ended
    role instead of a false single exemplar. Annoton-less leaf nodes are process
    or outcome endpoints, not participant roles, so they are outside this check.
    """
    if is_abstract_module(data):
        return []

    flagged: list[dict[str, Any]] = []
    for node in iter_nodes(data):
        if not is_leaf_node(node):
            continue
        if not as_list(node.get("annotons")):
            continue
        if is_intentionally_ungrounded_node(node):
            continue
        has_protein_grounding = bool(node_representative_groundings(node))
        has_nonprotein_grounding = bool(node_concrete_nonprotein_groundings(node))
        if not has_protein_grounding and not has_nonprotein_grounding:
            flagged.append(_leaf_grounding_summary(node))
    return flagged


def collect_uniprot_groundings(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Return unique ``UniProtKB`` groundings (base accession) referenced anywhere.

    Recursively scans the whole document for ``term`` dicts whose id is a
    ``UniProtKB`` curie, so it captures concrete subunits, representative members,
    and active units alike. Deduplicated on base accession.
    """
    found: dict[str, dict[str, Any]] = {}

    def walk(obj: Any, label_hint: Optional[str] = None) -> None:
        if isinstance(obj, dict):
            term = obj.get("term")
            term_id = term.get("id") if isinstance(term, dict) else None
            if isinstance(term_id, str) and term_id.startswith(_UNIPROT_TERM_PREFIXES):
                acc = base_accession(term_id)
                if acc and acc not in found:
                    found[acc] = {
                        "accession": acc,
                        "curie": term_id,
                        "label": (
                            obj.get("preferred_term")
                            or (term.get("label") if isinstance(term, dict) else None)
                            or term_id
                        ),
                    }
            for value in obj.values():
                walk(value)
        elif isinstance(obj, list):
            for item in obj:
                walk(item)

    walk(data.get("module"))
    return [found[key] for key in sorted(found)]


# ---------------------------------------------------------------------------
# Conformance checking
# ---------------------------------------------------------------------------


def _node_function_term_id(node: dict[str, Any]) -> Optional[str]:
    """Return the representative molecular-function term id of a tier node.

    Prefers a declared ``function`` role; falls back to the participant's
    ``required_function`` selector. Returns the first such term id found across
    the node's annotons.
    """
    for annoton in as_list(node.get("annotons")):
        if not isinstance(annoton, dict):
            continue
        for holder_key in ("function",):
            holder = annoton.get(holder_key)
            if isinstance(holder, dict):
                term = holder.get("term")
                if isinstance(term, dict) and isinstance(term.get("id"), str):
                    return term["id"]
        participant = annoton.get("participant")
        if isinstance(participant, dict):
            required = participant.get("required_function")
            if isinstance(required, dict):
                term = required.get("term")
                if isinstance(term, dict) and isinstance(term.get("id"), str):
                    return term["id"]
    return None


def node_tier_terms(node: dict[str, Any]) -> list[dict[str, Any]]:
    """Return the ordered child steps of a node as tier descriptors.

    Each entry is ``{"id", "role", "function_id"}`` for one ``parts[].node``,
    ordered by the part ``order`` (parts without an explicit order keep their
    document order, sorted after ordered ones).
    """
    parts = [p for p in as_list(node.get("parts")) if isinstance(p, dict)]

    def sort_key(item: tuple[int, dict[str, Any]]) -> tuple[int, int]:
        index, part = item
        order = part.get("order")
        return (0, order) if isinstance(order, int) else (1, index)

    tiers: list[dict[str, Any]] = []
    for _, part in sorted(enumerate(parts), key=sort_key):
        child = part.get("node")
        if not isinstance(child, dict):
            continue
        tiers.append(
            {
                "id": child.get("id"),
                "role": part.get("role"),
                "function_id": _node_function_term_id(child),
            }
        )
    return tiers


def _normalized_edges(node: dict[str, Any]) -> set[tuple[int, int, str]]:
    """Return a node's internal connections as positional ``(i, j, type)`` edges.

    Child-step ids are indexed by tier order, so the topology can be compared
    across a template and a conforming bundle independently of id naming.
    Connections that reference ids outside the node's own child steps are
    ignored (they wire the bundle to its surroundings, not the motif).
    """
    tiers = node_tier_terms(node)
    index = {t["id"]: i for i, t in enumerate(tiers) if t["id"] is not None}
    edges: set[tuple[int, int, str]] = set()
    for connection in as_list(node.get("connections")):
        if not isinstance(connection, dict):
            continue
        source = connection.get("source")
        target = connection.get("target")
        if source in index and target in index:
            edges.add(
                (index[source], index[target], str(connection.get("connection_type")))
            )
    return edges


def resolve_template_node(
    template_ref: str,
    modules_dir: Path = DEFAULT_MODULES_DIR,
) -> Optional[dict[str, Any]]:
    """Resolve a conformance ``template`` (or a ``module_ref``) to its module node.

    The reference is ``<stem>`` (the module file ``<stem>.yaml``, whose root
    ``module`` node is the motif) or ``<stem>#<node_id>`` to select a nested
    node. Returns ``None`` if the file or node cannot be found.
    """
    stem, _, node_id = template_ref.partition("#")
    path = Path(modules_dir) / f"{stem}.yaml"
    if not path.exists():
        return None
    data = safe_load(path.read_text(encoding="utf-8")) or {}
    if not node_id:
        module = data.get("module")
        return module if isinstance(module, dict) else None
    for node in iter_nodes(data):
        if node.get("id") == node_id:
            return node
    return None


def _terms_match(
    child_id: Optional[str],
    parent_id: Optional[str],
    subclass_of: Optional[SubclassPredicate],
) -> bool:
    """Return True when ``child_id`` equals or is a subclass of ``parent_id``."""
    if child_id is not None and child_id == parent_id:
        return True
    if subclass_of and child_id and parent_id and subclass_of(child_id, parent_id):
        return True
    return False


def _check_one_conformance(
    node: dict[str, Any],
    conformance: dict[str, Any],
    modules_dir: Path,
    subclass_of: Optional[SubclassPredicate],
) -> list[dict[str, Any]]:
    """Check a single ``conforms_to`` entry on a node, returning violations.

    Severity policy keyed on the declared ``status``:

    - ``EXACT`` (or unset): structural mismatches are ``error``.
    - ``WITH_DEVIATIONS``: structural mismatches are downgraded to ``info``
      (they are expected, explained by ``deviations``); a ``warning`` is raised
      if ``WITH_DEVIATIONS`` is declared with no deviations listed.
    - ``EXTENDS``: the node must contain every template tier (by term, in order)
      and may add more; only missing tiers are reported, as ``error``.
    """
    node_id = node.get("id")
    template_ref = str(conformance.get("template"))
    status = (conformance.get("status") or "EXACT").upper()
    deviations = as_list(conformance.get("deviations"))

    def violation(message: str, severity: str) -> dict[str, Any]:
        return {
            "node_id": node_id,
            "template": template_ref,
            "status": status,
            "severity": severity,
            "message": message,
        }

    template_node = resolve_template_node(template_ref, modules_dir)
    if template_node is None:
        return [violation(f"conformance template '{template_ref}' not found", "error")]

    expected = node_tier_terms(template_node)
    actual = node_tier_terms(node)

    # Severity for structural mismatches depends on the declared status.
    mismatch_severity = "info" if status == "WITH_DEVIATIONS" else "error"
    violations: list[dict[str, Any]] = []

    if status == "WITH_DEVIATIONS" and not deviations:
        violations.append(
            violation("status WITH_DEVIATIONS but no deviations listed", "warning")
        )

    if status == "EXTENDS":
        # Template tiers must appear, in order, as a subsequence of the node's.
        actual_terms = [a["function_id"] for a in actual]
        cursor = 0
        for tier in expected:
            match_at = None
            for j in range(cursor, len(actual_terms)):
                if _terms_match(actual_terms[j], tier["function_id"], subclass_of):
                    match_at = j
                    break
            if match_at is None:
                violations.append(
                    violation(
                        f"EXTENDS: template tier {tier['function_id']} "
                        "missing from the bundle",
                        "error",
                    )
                )
            else:
                cursor = match_at + 1
        return violations

    # EXACT / WITH_DEVIATIONS: counts, per-tier terms, and topology must match.
    if len(actual) != len(expected):
        violations.append(
            violation(
                f"tier count {len(actual)} does not match template "
                f"{len(expected)} ({template_ref})",
                mismatch_severity,
            )
        )
    for position, (exp, act) in enumerate(zip(expected, actual), start=1):
        if not _terms_match(act["function_id"], exp["function_id"], subclass_of):
            violations.append(
                violation(
                    f"tier {position} function {act['function_id']} does not "
                    f"match template {exp['function_id']}",
                    mismatch_severity,
                )
            )
    if _normalized_edges(node) != _normalized_edges(template_node):
        violations.append(
            violation(
                "connection topology does not match the template motif",
                mismatch_severity,
            )
        )
    return violations


def conformance_violations(
    data: dict[str, Any],
    modules_dir: Path = DEFAULT_MODULES_DIR,
    subclass_of: Optional[SubclassPredicate] = None,
) -> list[dict[str, Any]]:
    """Return all conformance violations across a module document.

    Walks every node, and for each ``conforms_to`` entry resolves the template
    motif and verifies the node's tiers and topology against it. An empty list
    means every declared conformance holds.
    """
    violations: list[dict[str, Any]] = []
    for node in iter_nodes(data):
        for conformance in as_list(node.get("conforms_to")):
            if isinstance(conformance, dict):
                violations.extend(
                    _check_one_conformance(
                        node, conformance, Path(modules_dir), subclass_of
                    )
                )
    return violations


# A reference node is a pure stand-in for the module it names.
_MODULE_REF_EXCLUSIVE_SLOTS = ("annotons", "parts", "variant_sets")


def module_ref_cycle(
    module_ref: str,
    modules_dir: Path = DEFAULT_MODULES_DIR,
    chain: tuple[str, ...] = (),
) -> Optional[list[str]]:
    """Return the reference chain closing a cycle through ``module_ref``, if any.

    ``chain`` holds the references already being expanded (seed it with the
    referencing document's own file stem). References that do not resolve are
    not followed; they are reported against the document that makes them.
    """
    if module_ref in chain:
        return [*chain, module_ref]
    target = resolve_template_node(module_ref, modules_dir)
    if target is None:
        return None
    for node in iter_nodes({"module": target}):
        nested = node.get("module_ref")
        if nested:
            cycle = module_ref_cycle(str(nested), modules_dir, (*chain, module_ref))
            if cycle:
                return cycle
    return None


def module_ref_violations(
    data: dict[str, Any],
    modules_dir: Path = DEFAULT_MODULES_DIR,
    self_stem: Optional[str] = None,
) -> list[dict[str, Any]]:
    """Return ``module_ref`` problems across a module document.

    Each referencing node must resolve, must not carry its own annotons, parts
    or variant sets, and must not lead back to itself through other
    references. ``self_stem`` (the document's file stem) lets a reference back
    to this document be recognised as a cycle.

    >>> module_ref_violations({"module": {"id": "u", "parts": [
    ...     {"node": {"id": "x", "module_ref": "no_such_module"}}]}})[0]["message"]
    "module_ref 'no_such_module' not found"
    """
    violations: list[dict[str, Any]] = []
    for node in iter_nodes(data):
        module_ref = node.get("module_ref")
        if not module_ref:
            continue
        module_ref = str(module_ref)

        def violation(message: str) -> dict[str, Any]:
            return {
                "node_id": node.get("id"),
                "module_ref": module_ref,
                "message": message,
                "severity": "error",
            }

        for slot in _MODULE_REF_EXCLUSIVE_SLOTS:
            if as_list(node.get(slot)):
                violations.append(violation(
                    f"module_ref node also carries {slot}; a reference node "
                    "must be a pure stand-in for the referenced module"
                ))
        if resolve_template_node(module_ref, Path(modules_dir)) is None:
            violations.append(violation(f"module_ref '{module_ref}' not found"))
            continue
        seed = (self_stem,) if self_stem else ()
        cycle = module_ref_cycle(module_ref, Path(modules_dir), seed)
        if cycle:
            violations.append(violation("module_ref cycle: " + " -> ".join(cycle)))
    return violations


# ---------------------------------------------------------------------------
# Gene-review index and join
# ---------------------------------------------------------------------------

_ID_RE = re.compile(r"^id:\s*(\S+)\s*$")
_SYMBOL_RE = re.compile(r"^gene_symbol:\s*(\S+)\s*$")


def _read_review_header(path: Path) -> tuple[Optional[str], Optional[str]]:
    """Cheaply read the top-level ``id`` and ``gene_symbol`` of a review file."""
    review_id: Optional[str] = None
    symbol: Optional[str] = None
    with path.open(encoding="utf-8") as handle:
        for _, line in zip(range(40), handle):
            if review_id is None:
                match = _ID_RE.match(line)
                if match:
                    review_id = match.group(1)
            if symbol is None:
                match = _SYMBOL_RE.match(line)
                if match:
                    symbol = match.group(1)
            if review_id is not None and symbol is not None:
                break
    return review_id, symbol


def index_gene_reviews(genes_dir: Path = Path("genes")) -> dict[str, Path]:
    """Map base UniProt accession -> gene review YAML path.

    Scans ``genes/<org>/<gene>/<gene>-ai-review.yaml`` and reads only each file's
    header, so the index is cheap to build even across thousands of genes.
    """
    index: dict[str, Path] = {}
    if not genes_dir.exists():
        return index
    for path in genes_dir.glob("*/*/*-ai-review.yaml"):
        review_id, _ = _read_review_header(path)
        acc = base_accession(review_id)
        if acc:
            index.setdefault(acc, path)
    return index


def review_completeness(review_path: Path) -> dict[str, Any]:
    """Summarize annotation-review completeness and deep-research presence."""
    data = safe_load(review_path.read_text(encoding="utf-8")) or {}
    annotations = as_list(data.get("existing_annotations"))
    total = len(annotations)
    reviewed = 0
    for annotation in annotations:
        if not isinstance(annotation, dict):
            continue
        review = annotation.get("review")
        if isinstance(review, dict):
            action = review.get("action")
        else:
            action = annotation.get("action")
        if action not in _UNREVIEWED_ACTIONS:
            reviewed += 1

    gene_dir = review_path.parent
    deep_research = sorted(
        md.name
        for md in gene_dir.glob("*-deep-research*.md")
        if md.is_file()
        and not md.name.endswith("-citations.md")
        and not md.name.endswith(".citations.md")
    )

    return {
        "symbol": data.get("gene_symbol"),
        "total_annotations": total,
        "reviewed_annotations": reviewed,
        "complete": total > 0 and reviewed == total,
        "has_deep_research": bool(deep_research),
        "deep_research_files": deep_research,
    }


def module_gene_review_summary(
    data: dict[str, Any],
    gene_index: Optional[dict[str, Path]] = None,
    genes_dir: Path = Path("genes"),
) -> dict[str, Any]:
    """Join a module's UniProt groundings against the gene-review corpus.

    Returns per-gene rows (review present? complete? deep research?) plus
    aggregate counts used by the module page.
    """
    if gene_index is None:
        gene_index = index_gene_reviews(genes_dir)

    rows: list[dict[str, Any]] = []
    for grounding in collect_uniprot_groundings(data):
        acc = grounding["accession"]
        review_path = gene_index.get(acc)
        row: dict[str, Any] = {
            "accession": acc,
            "curie": grounding["curie"],
            "label": grounding["label"],
            "has_review": review_path is not None,
            "symbol": None,
            "complete": False,
            "has_deep_research": False,
            "total_annotations": 0,
            "reviewed_annotations": 0,
            "review_href": None,
        }
        if review_path is not None:
            completeness = review_completeness(review_path)
            row.update(
                {
                    "symbol": completeness["symbol"],
                    "complete": completeness["complete"],
                    "has_deep_research": completeness["has_deep_research"],
                    "total_annotations": completeness["total_annotations"],
                    "reviewed_annotations": completeness["reviewed_annotations"],
                    "review_path": review_path.as_posix(),
                }
            )
        rows.append(row)

    rows.sort(key=lambda item: (item["symbol"] or item["accession"]).lower())
    total = len(rows)
    return {
        "genes": rows,
        "total_genes": total,
        "with_review": sum(1 for row in rows if row["has_review"]),
        "without_review": sum(1 for row in rows if not row["has_review"]),
        "complete_reviews": sum(1 for row in rows if row["complete"]),
        "with_deep_research": sum(1 for row in rows if row["has_deep_research"]),
        "without_deep_research": sum(
            1 for row in rows if row["has_review"] and not row["has_deep_research"]
        ),
    }


# ---------------------------------------------------------------------------
# Module-level deep research
# ---------------------------------------------------------------------------


def module_deep_research(yaml_path: Path) -> dict[str, Any]:
    """Detect a module-level deep-research report next to the module YAML.

    Looks for ``<stem>-deep-research*.md`` siblings (e.g.
    ``photosynthesis-deep-research-falcon.md``) and infers their providers.
    """
    stem = yaml_path.stem
    parent = yaml_path.parent
    files = sorted(
        md
        for md in parent.glob(f"{stem}-deep-research*.md")
        if md.is_file()
        and not md.name.endswith("-citations.md")
        and not md.name.endswith(".citations.md")
    )
    providers: list[dict[str, Any]] = []
    marker = "-deep-research-"
    for md in files:
        report_stem = md.name.removesuffix(".md")
        provider = report_stem.rsplit(marker, 1)[-1] if marker in report_stem else None
        providers.append({"file": md.name, "provider": provider or None})
    return {"has_deep_research": bool(files), "reports": providers}


# ---------------------------------------------------------------------------
# Reaction chaining (advisory): does an upstream reaction's product feed the
# downstream reaction's substrate? GO molecular-function terms are already
# mapped to RHEA, so the substrate (chain-length) specificity and the balanced
# equation can be pulled from the GO->RHEA mapping. This is a SOFT check: it
# never raises errors, and a curator can acknowledge a real break with a
# ``chaining_status`` override on the connection.
# ---------------------------------------------------------------------------

# Resolver answering "GO MF curie -> list of RHEA curies" (from the GO ontology).
MFToReactions = Callable[[str], list[str]]
# Resolver answering "RHEA curie -> balanced-equation label" (from RHEA).
ReactionEquation = Callable[[str], Optional[str]]

# Chain-length / saturation qualifiers stripped so naming variants of the same
# intermediate collapse (a "medium-chain (2E)-enoyl-CoA" and a "very-long-chain
# (2E)-enoyl-CoA" are the same intermediate for chaining purposes); the
# chain-length specificity itself is reported from the raw equation.
_CHAIN_QUALIFIERS = (
    "very-long-chain",
    "long-chain",
    "medium-chain",
    "short-chain",
    "2,3-saturated",
    "4-saturated",
)


def _strip_article(token: str) -> str:
    """Drop a leading article and stoichiometric coefficient from a participant.

    >>> _strip_article("a (2E)-enoyl-CoA")
    '(2E)-enoyl-CoA'
    >>> _strip_article("2 acetyl-CoA")
    'acetyl-CoA'
    """
    token = re.sub(r"^(a|an)\s+", "", token.strip())
    token = re.sub(r"^\d+\s+", "", token)
    return token.strip()


def normalize_species(token: str) -> str:
    """Canonicalize a reaction participant name for cross-reaction comparison.

    Strips chain-length/saturation qualifiers and ``fatty``, then reduces to
    alphanumerics so naming variants of the *same* intermediate collapse while
    genuinely different species stay distinct.

    >>> normalize_species("a long-chain (3S)-3-hydroxy fatty acyl-CoA")
    '3s3hydroxyacylcoa'
    >>> normalize_species("a (3S)-3-hydroxyacyl-CoA")
    '3s3hydroxyacylcoa'
    >>> normalize_species("a (2E)-enoyl-CoA") == normalize_species("a (3E)-enoyl-CoA")
    False
    """
    t = _strip_article(token).lower()
    for qualifier in _CHAIN_QUALIFIERS:
        t = t.replace(qualifier, "")
    t = t.replace("fatty", "")
    return re.sub(r"[^a-z0-9]", "", t)


def parse_equation(equation: str) -> tuple[list[str], list[str]]:
    """Split a RHEA ``L = R`` equation into (left, right) participant lists.

    >>> parse_equation("a (3S)-3-hydroxyacyl-CoA + NAD(+) = a 3-oxoacyl-CoA + NADH")
    (['(3S)-3-hydroxyacyl-CoA', 'NAD(+)'], ['3-oxoacyl-CoA', 'NADH'])
    >>> parse_equation("no equals sign")
    ([], [])
    """
    if "=" not in equation:
        return [], []
    left, right = equation.split("=", 1)
    lhs = [_strip_article(x) for x in left.split(" + ") if x.strip()]
    rhs = [_strip_article(x) for x in right.split(" + ") if x.strip()]
    return lhs, rhs


def coa_species(participants: list[str]) -> set[str]:
    """Normalized CoA-bearing species (the carbon carriers threading the spiral).

    >>> sorted(coa_species(["a (2E)-enoyl-CoA", "H2O", "NAD(+)"]))
    ['2eenoylcoa']
    """
    return {normalize_species(p) for p in participants if "coa" in p.lower()}


def _pick_representative_reaction(
    rhea_ids: list[str], reaction_equation: ReactionEquation
) -> Optional[str]:
    """Pick a representative class-level reaction from a GO MF's RHEA set.

    Prefer a reaction whose equation uses a generic ``acyl-CoA`` class over
    chain-specific instances; among candidates, the lowest-numbered (RHEA
    master) reaction.
    """
    if not rhea_ids:
        return None
    generic = [
        r for r in rhea_ids if "acyl-coa" in (reaction_equation(r) or "").lower()
    ]
    pool = generic or rhea_ids
    return sorted(pool, key=lambda r: int(r.split(":")[1]))[0]


def _iter_reaction_annotons(data: dict[str, Any]):
    """Yield ``(step_id, order, annoton)`` for every reaction annoton, in order.

    Walks ``parts -> node -> (annotons | variant_sets -> variants -> annotons)``.
    """
    module = data.get("module", {})
    for part in sorted(as_list(module.get("parts")), key=lambda p: p.get("order", 0)):
        node = part.get("node", {})
        step_id = node.get("id")
        order = part.get("order")
        for ann in as_list(node.get("annotons")):
            yield step_id, order, ann
        for vs in as_list(node.get("variant_sets")):
            for variant in as_list(vs.get("variants")):
                for ann in as_list(variant.get("annotons")):
                    yield step_id, order, ann


def _step_coa_species(
    data: dict[str, Any],
    mf_to_reactions: MFToReactions,
    reaction_equation: ReactionEquation,
    needed_steps: Optional[set[str]] = None,
) -> dict[str, set[str]]:
    """Map each step id to the union of CoA species across its reaction annotons.

    Both sides of each representative RHEA master equation are included, because
    RHEA writes reactions in a single canonical direction.
    """
    species: dict[str, set[str]] = {}
    for step_id, _order, ann in _iter_reaction_annotons(data):
        if needed_steps is not None and step_id not in needed_steps:
            continue
        term = (ann.get("function") or {}).get("term") or {}
        go_id = term.get("id")
        if not go_id:
            continue
        rep = _pick_representative_reaction(mf_to_reactions(go_id), reaction_equation)
        if rep is None:
            continue
        equation = reaction_equation(rep)
        if not equation:
            continue
        lhs, rhs = parse_equation(equation)
        species.setdefault(step_id, set()).update(coa_species(lhs) | coa_species(rhs))
    return species


def _default_chaining_resolvers() -> Optional[tuple[MFToReactions, ReactionEquation]]:
    """Build OAK-backed resolvers from the local GO and RHEA databases.

    Returns ``None`` if OAK or the ontology databases are unavailable, so the
    chaining check degrades to "not checked" rather than crashing a render.
    """
    try:  # external system: ontology DBs may be unavailable
        from oaklib import get_adapter

        go = get_adapter("sqlite:obo:go")
        rhea = get_adapter("sqlite:obo:rhea")
    except Exception:  # noqa: BLE001 - external system
        return None

    def mf_to_reactions(go_id: str) -> list[str]:
        try:  # external system
            return [
                str(m.object_id)
                for m in go.sssom_mappings([go_id])
                if str(m.object_id).startswith("RHEA:")
            ]
        except Exception:  # noqa: BLE001
            return []

    def reaction_equation(rhea_id: str) -> Optional[str]:
        try:  # external system
            return rhea.label(rhea_id)
        except Exception:  # noqa: BLE001
            return None

    return mf_to_reactions, reaction_equation


def reaction_chaining_findings(
    data: dict[str, Any],
    mf_to_reactions: Optional[MFToReactions] = None,
    reaction_equation: Optional[ReactionEquation] = None,
) -> list[dict[str, Any]]:
    """Advisory check: does each ``PRECEDES`` edge chain product -> substrate?

    For every ``PRECEDES`` connection, compares the CoA-bearing species of the
    source and target reactions (resolved GO MF -> RHEA -> equation). Returns one
    finding per connection. **This never errors**; severities are ``info`` or
    ``warning`` only, and a ``chaining_status`` override on the connection
    suppresses a warning for a known gap.

    Resolvers are injectable for testing; by default they are built from the
    local OAK GO/RHEA databases. If resolvers are unavailable, returns ``[]``.

    >>> data = {
    ...   "module": {
    ...     "parts": [
    ...       {"order": 1, "node": {"id": "s1", "annotons": [
    ...         {"function": {"term": {"id": "GO:1"}}}]}},
    ...       {"order": 2, "node": {"id": "s2", "annotons": [
    ...         {"function": {"term": {"id": "GO:2"}}}]}},
    ...     ],
    ...     "connections": [
    ...       {"source": "s1", "target": "s2", "connection_type": "PRECEDES"}],
    ...   }
    ... }
    >>> eqs = {"R:1": "a acyl-CoA = a (2E)-enoyl-CoA",
    ...        "R:2": "a (2E)-enoyl-CoA + H2O = a (3S)-3-hydroxyacyl-CoA"}
    >>> mf = {"GO:1": ["R:1"], "GO:2": ["R:2"]}
    >>> f = reaction_chaining_findings(data, lambda g: mf[g], lambda r: eqs[r])
    >>> f[0]["severity"], sorted(f[0]["shared"])
    ('info', ['2eenoylcoa'])
    """
    module = data.get("module", {})
    connections = [
        conn for conn in as_list(module.get("connections"))
        if conn.get("connection_type") == "PRECEDES"
    ]
    if not connections:
        return []
    if mf_to_reactions is None or reaction_equation is None:
        resolvers = _default_chaining_resolvers()
        if resolvers is None:
            return []
        mf_to_reactions, reaction_equation = resolvers

    needed_steps = {conn.get(key) for conn in connections for key in ("source", "target")}
    species = _step_coa_species(data, mf_to_reactions, reaction_equation, needed_steps)
    order_of = {
        part.get("node", {}).get("id"): part.get("order")
        for part in as_list(module.get("parts"))
    }

    findings: list[dict[str, Any]] = []
    for conn in connections:
        src, tgt = conn.get("source"), conn.get("target")
        override = conn.get("chaining_status")
        note = conn.get("chaining_note")
        src_species = species.get(src, set())
        tgt_species = species.get(tgt, set())
        shared = sorted(src_species & tgt_species)

        finding: dict[str, Any] = {
            "source": src,
            "target": tgt,
            "source_order": order_of.get(src),
            "target_order": order_of.get(tgt),
            "shared": shared,
            "override": override,
            "note": note,
        }

        if not src_species or not tgt_species:
            # One side has no resolvable RHEA reaction (no GO->RHEA mapping, or
            # the ontology DBs are unavailable): we cannot judge continuity.
            finding["severity"] = "info"
            finding["status"] = "NOT_CHECKED"
            finding["message"] = (
                f"{src} -> {tgt}: could not resolve a RHEA reaction for one side "
                f"(no GO->RHEA mapping); chaining not checked."
            )
        elif shared:
            finding["severity"] = "info"
            finding["status"] = override or "VERIFIED"
            finding["message"] = f"{src} -> {tgt}: shared intermediate(s) {shared}."
        elif override:
            # Any explicit curator adjudication suppresses the advisory warning;
            # the enum value (KNOWLEDGE_GAP / MAPPING_GAP / NOT_APPLICABLE /
            # VERIFIED / UNVERIFIED) and chaining_note record *why*. The string
            # check cannot see ChEBI class subsumption (e.g. acetoacetyl-CoA is a
            # 3-oxoacyl-CoA), so a curator VERIFIED is trusted over the matcher.
            finding["severity"] = "info"
            finding["status"] = override
            suffix = f" {note}" if note else ""
            finding["message"] = (
                f"{src} -> {tgt}: no shared CoA intermediate found by string match, "
                f"acknowledged as {override}.{suffix}"
            )
        else:
            finding["severity"] = "warning"
            finding["status"] = "UNVERIFIED"
            finding["message"] = (
                f"{src} -> {tgt}: no shared CoA intermediate between the reactions. "
                f"If this is correct (or a known gap), set chaining_status "
                f"(VERIFIED / KNOWLEDGE_GAP / MAPPING_GAP / NOT_APPLICABLE) with a "
                f"chaining_note."
            )
        findings.append(finding)
    return findings


# ---------------------------------------------------------------------------
# linkml-data-qc compliance
# ---------------------------------------------------------------------------


def _describes_feedback(text: str) -> bool:
    """True if some sentence asserts (rather than denies) feedback or induction.

    >>> _describes_feedback("Phosphatases dephosphorylate ERK, many ERK-induced as feedback.")
    True
    >>> _describes_feedback("Modelled as an input rather than a JNK-driven feedback; DUSP1 is induced by p38, not JNK.")
    False
    >>> _describes_feedback("Terminates signaling.")
    False
    """
    for sentence in re.split(r"(?<=[.;])\s+", text.lower()):
        if not re.search(
            r"\bfeedback\b|\binduced\b|\binduces\b|\binduction\b", sentence
        ):
            continue
        if re.search(
            r"\bnot\b|\brather than\b|\bno\b|\bnever\b|\bexternal input\b", sentence
        ):
            continue
        return True
    return False


def feedback_loop_findings(data: dict[str, Any]) -> list[dict[str, Any]]:
    """Advisory check: is a negative regulator that the module calls a feedback wired as one?

    A module often describes a phosphatase or inhibitor step as "induced by the
    pathway itself as negative feedback" while the YAML gives that step a
    ``NEGATIVELY_REGULATES`` edge but **no incoming edge**. Read as a Boolean
    network (see projects/BOOLEAN_MODELS.md) such a step is a free input, the
    loop is cut, and the dynamics change qualitatively (a switch instead of a
    pulse). This check flags every ``NEGATIVELY_REGULATES`` source with no incoming
    ``CAUSES``/``PROVIDES_INPUT_FOR``/``PRECEDES``/``POSITIVELY_REGULATES`` edge whose
    ``description``/``notes``/``label``/``role`` text mentions feedback or induction.
    **This never errors**: severity is ``warning`` (loop cut) or ``info`` (loop
    closed, or the regulator is not described as feedback).

    >>> data = {"module": {"id": "m",
    ...   "parts": [{"role": "negative feedback", "node": {"id": "dusp",
    ...              "description": "phosphatase induced as feedback"}},
    ...             {"node": {"id": "erk"}}],
    ...   "connections": [{"source": "dusp", "target": "erk",
    ...                    "connection_type": "NEGATIVELY_REGULATES"}]}}
    >>> [(f["source"], f["severity"]) for f in feedback_loop_findings(data)]
    [('dusp', 'warning')]
    >>> data["module"]["connections"].append(
    ...     {"source": "erk", "target": "dusp", "connection_type": "CAUSES"})
    >>> [(f["source"], f["severity"]) for f in feedback_loop_findings(data)]
    [('dusp', 'info')]
    """
    module = data.get("module")
    if not isinstance(module, dict):
        return []
    activating = {
        "CAUSES",
        "PROVIDES_INPUT_FOR",
        "PRECEDES",
        "POSITIVELY_REGULATES",
        "HAS_INPUT",
    }
    # element id -> text that describes it (node/annoton text plus the enclosing part role)
    text_for: dict[str, str] = {}

    def walk(node: dict[str, Any], role: str = "") -> None:
        nid = str(node.get("id") or "")
        bits = [
            role,
            str(node.get("label") or ""),
            str(node.get("description") or ""),
            str(node.get("notes") or ""),
        ]
        if nid:
            text_for[nid] = " ".join(bits)
        for annoton in as_list(node.get("annotons")):
            if isinstance(annoton, dict) and annoton.get("id"):
                text_for[str(annoton["id"])] = " ".join(
                    [
                        str(annoton.get("label") or ""),
                        str(annoton.get("role_description") or ""),
                        str(annoton.get("notes") or ""),
                    ]
                )
        for part in as_list(node.get("parts")):
            child = part.get("node") if isinstance(part, dict) else None
            if isinstance(child, dict):
                walk(child, str(part.get("role") or ""))
        for vs in as_list(node.get("variant_sets")):
            for variant in as_list(vs.get("variants")) if isinstance(vs, dict) else []:
                if isinstance(variant, dict):
                    walk(variant)

    walk(module)
    # descendants: a container regulator counts as closed when any element inside it
    # (e.g. the SOCS step inside a "negative regulation" bundle) has an upstream edge
    descendants: dict[str, set[str]] = {}

    def collect(node: dict[str, Any]) -> set[str]:
        ids: set[str] = set()
        for annoton in as_list(node.get("annotons")):
            if isinstance(annoton, dict) and annoton.get("id"):
                ids.add(str(annoton["id"]))
        children = [
            p.get("node") for p in as_list(node.get("parts")) if isinstance(p, dict)
        ]
        for vs in as_list(node.get("variant_sets")):
            children.extend(as_list(vs.get("variants")) if isinstance(vs, dict) else [])
        for child in children:
            if isinstance(child, dict) and child.get("id"):
                ids.add(str(child["id"]))
                ids |= collect(child)
        if node.get("id"):
            descendants[str(node["id"])] = ids
        return ids

    collect(module)
    connections = [
        c
        for n in iter_nodes(data)
        for c in as_list(n.get("connections"))
        if isinstance(c, dict)
    ]
    incoming_act: dict[str, list[str]] = {}
    for c in connections:
        if c.get("connection_type") in activating:
            incoming_act.setdefault(str(c.get("target")), []).append(
                str(c.get("source"))
            )
    for element, inner in descendants.items():
        for child in inner:
            for src in incoming_act.get(child, []):
                if src not in inner:
                    incoming_act.setdefault(element, []).append(f"{src} (via {child})")
    findings: list[dict[str, Any]] = []
    seen: set[str] = set()
    for c in connections:
        if c.get("connection_type") != "NEGATIVELY_REGULATES":
            continue
        source = str(c.get("source"))
        if source in seen:
            continue
        seen.add(source)
        described_as_feedback = _describes_feedback(text_for.get(source, ""))
        closed = bool(incoming_act.get(source))
        if closed:
            severity, status = "info", "closed"
            message = f"{source} is regulated by {', '.join(incoming_act[source])}: feedback loop closed"
        elif described_as_feedback:
            severity, status = "warning", "cut"
            message = (
                f"{source} is described as feedback/induced but has no incoming activating edge: "
                "the loop is cut (it reads as a free input in a Boolean translation)"
            )
        else:
            severity, status = "info", "input"
            message = f"{source} is a negative regulator with no upstream edge (not described as feedback)"
        findings.append(
            {
                "source": source,
                "target": str(c.get("target")),
                "status": status,
                "severity": severity,
                "message": message,
            }
        )
    return findings


@cache
def compliance_analyzer(schema_path: Path) -> Any:
    """Share one ``linkml-data-qc`` analyzer per schema across modules.

    Each analyzer parses the schema into a new ``SchemaView``, and ``SchemaView``
    methods are ``lru_cache``-decorated without a size limit, so no instance is
    ever freed. Building one per document leaks about 10 MB each time. Reuse is
    safe because ``analyze_file`` keeps no per-file state, only schema lookups.
    """
    from linkml_data_qc.analyzer import ComplianceAnalyzer  # type: ignore[import-untyped]

    return ComplianceAnalyzer(str(schema_path))


def run_data_qc(
    yaml_path: Path,
    schema_path: Path = DEFAULT_SCHEMA_PATH,
    target_class: str = "ModuleReview",
) -> dict[str, Any]:
    """Run ``linkml-data-qc`` recommended-field analysis for a module document.

    Returns the global/weighted compliance percentages plus a list of recommended
    slots that are populated below 100% (``missing``).
    """
    report = compliance_analyzer(schema_path).analyze_file(str(yaml_path), target_class)

    missing: list[dict[str, Any]] = []
    for path_score in report.path_scores:
        for slot_score in path_score.slot_scores:
            if slot_score.populated < slot_score.total:
                missing.append(
                    {
                        "path": path_score.path,
                        "slot": slot_score.slot_name,
                        "populated": slot_score.populated,
                        "total": slot_score.total,
                        "percentage": round(slot_score.percentage, 1),
                    }
                )
    return {
        "global_compliance": round(report.global_compliance, 1),
        "weighted_compliance": round(report.weighted_compliance, 1),
        "recommended_slots": sorted(report.recommended_slots),
        "missing": missing,
    }


def collect_module_qc(
    yaml_path: Path,
    data: dict[str, Any],
    schema_path: Path = DEFAULT_SCHEMA_PATH,
    gene_index: Optional[dict[str, Path]] = None,
    genes_dir: Path = Path("genes"),
) -> dict[str, Any]:
    """Collect all derived QC stats for a module document in one structure."""
    from ai_gene_review.module_function_conformance import module_function_conformance

    if gene_index is None:
        gene_index = index_gene_reviews(genes_dir)
    try:
        data_qc = run_data_qc(yaml_path, schema_path=schema_path)
    except Exception as error:  # external tool: degrade gracefully, never crash render
        data_qc = {"error": str(error)}

    return {
        "data_qc": data_qc,
        "leaf_nodes_missing_representatives": leaf_nodes_missing_representatives(data),
        "intentionally_ungrounded_leaf_nodes": intentionally_ungrounded_leaf_nodes(
            data
        ),
        "conformance_violations": conformance_violations(
            data, modules_dir=yaml_path.parent
        ),
        "module_ref_violations": module_ref_violations(
            data, modules_dir=yaml_path.parent, self_stem=yaml_path.stem
        ),
        "reaction_chaining": reaction_chaining_findings(data),
        "feedback_loops": feedback_loop_findings(data),
        "gene_reviews": module_gene_review_summary(
            data, gene_index=gene_index, genes_dir=genes_dir
        ),
        "module_deep_research": module_deep_research(yaml_path),
        "function_conformance": module_function_conformance(
            data, gene_index=gene_index, genes_dir=genes_dir
        ),
    }
