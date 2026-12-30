"""Warn when a viral protein is given a cellular component GO restricts to cells.

GO restricts ``GO:0005622`` intracellular anatomical structure, and so ``GO:0005737``
cytoplasm, cytosol, the nucleus, every organelle and the terms below them, to
cellular organisms: each carries ``RO:0002162`` *in taxon* ``NCBITaxon:131567``
cellular organisms, directly or through an is_a/part_of ancestor. A virus is not a
cellular organism, so "this viral protein is in the cytoplasm" violates GO's own
axiom. GO states where a viral protein is with the host-cell terms under
``GO:0018995`` host cellular component: ``GO:0030430`` host cell cytoplasm,
``GO:0044164`` host cell cytosol, ``GO:0042025`` host cell nucleus and so on. The
policy is in ``projects/CYTOPLASM.md`` ("Viruses").

This is a deterministic rule: the lineage is the first ``OC`` line of the UniProt
record beside the review, and the restriction is GO's own taxon constraint. The GO
lookup is built only for a viral review, and it is verified when built
(:func:`verify_lookup`): if the GO snapshot no longer restricts cytoplasm or names
its host-cell counterpart, validation fails instead of passing every row.

What is flagged (WARNING, ``check_type: viral_host_terms``), for viral entries only,
on cellular-component terms restricted to cellular organisms:

* an ``ACCEPT``, ``KEEP_AS_NON_CORE``, ``NEW`` or ``TOO_GENERAL`` row that is not
  ``NOT``-qualified (``MODIFY`` the row to the host-cell term: it is the same
  localization stated the way GO states it for a virus; ``REMOVE`` or
  ``MARK_AS_OVER_ANNOTATED`` instead if the localization itself is not supported);
* a ``MODIFY`` replacement, a ``core_functions`` location or an
  ``isoform_specific_terms`` entry naming such a term.

The suggested host-cell term is found by GO's systematic naming: the term labelled
"host cell <label>" (or "host <label>") under ``GO:0018995``. When there is none,
the warning points to that branch without naming a term.

Only the cellular-component aspect is checked. Molecular-function and
biological-process terms carry taxon constraints too, but viral processes have
their own branch of GO and are out of scope here.

The audit entry point (``python -m ai_gene_review.validation.viral_host_terms``,
``just viral-host-audit``) lists every hit across the corpus.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Union

from ai_gene_review.validation.cytoplasm_policy import (
    ASSERTING_ACTIONS,
    _action,
    _annotations,
    _core_functions,
    _isoform_term_ids,
    _load_yaml,
    _location_ids,
    _replacement_ids,
    _term_id,
    domain_for_review,
)

CHECK_TYPE = "viral_host_terms"
VIRUSES = "Viruses"
CELLULAR_ORGANISMS = "NCBITaxon:131567"
IN_TAXON = "RO:0002162"
CELLULAR_COMPONENT = "GO:0005575"
HOST_CELLULAR_COMPONENT = "GO:0018995"


@dataclass(frozen=True)
class ViralLookup:
    """What the check needs from GO, as two functions so tests need no database.

    ``cellular_only(term)`` is true for a cellular-component term that GO restricts
    to cellular organisms; ``host_counterpart(term)`` is the matching host-cell term,
    or ``None``.
    """

    cellular_only: Callable[[str], bool]
    host_counterpart: Callable[[str], Optional[str]]


@dataclass(frozen=True)
class ViralFinding:
    """One place a viral review uses a term restricted to cellular organisms."""

    path: str
    term_id: str
    where: str
    action: str
    counterpart: Optional[str]


def find_viral_host_findings(
    data: Dict[str, Any], domain: Optional[str], lookup: ViralLookup
) -> Iterator[ViralFinding]:
    """Yield every cellular-only cellular-component term a viral review keeps or proposes.

    >>> lookup = ViralLookup(lambda t: t == "GO:0005737",
    ...                      {"GO:0005737": "GO:0030430"}.get)
    >>> doc = {"existing_annotations": [
    ...     {"term": {"id": "GO:0005737"}, "review": {"action": "ACCEPT"}},
    ...     {"term": {"id": "GO:0005737"}, "review": {"action": "REMOVE"}}]}
    >>> [(f.path, f.counterpart) for f in find_viral_host_findings(doc, "Viruses", lookup)]
    [('existing_annotations[0].review.action', 'GO:0030430')]
    >>> list(find_viral_host_findings(doc, "Eukaryota", lookup))
    []
    """
    if domain != VIRUSES:
        return
    for index, annotation in enumerate(_annotations(data)):
        if annotation.get("negated"):
            continue
        action = _action(annotation) or ""
        term_id = _term_id(annotation)
        if action in ASSERTING_ACTIONS and term_id and lookup.cellular_only(term_id):
            yield ViralFinding(
                f"existing_annotations[{index}].review.action",
                term_id,
                "ROW",
                action,
                lookup.host_counterpart(term_id),
            )
        for repl_index, repl in enumerate(_replacement_ids(annotation)):
            if lookup.cellular_only(repl):
                yield ViralFinding(
                    f"existing_annotations[{index}].review"
                    f".proposed_replacement_terms[{repl_index}]",
                    repl,
                    "REPLACEMENT",
                    action,
                    lookup.host_counterpart(repl),
                )
    for index, core_function in enumerate(_core_functions(data)):
        for loc_index, term_id in enumerate(_location_ids(core_function)):
            if lookup.cellular_only(term_id):
                yield ViralFinding(
                    f"core_functions[{index}].locations[{loc_index}]",
                    term_id,
                    "CORE_LOCATION",
                    "",
                    lookup.host_counterpart(term_id),
                )
    for iso_index, term_index, term_id in _isoform_term_ids(data):
        if lookup.cellular_only(term_id):
            yield ViralFinding(
                f"functional_isoforms[{iso_index}].isoform_specific_terms[{term_index}]",
                term_id,
                "ISOFORM_TERM",
                "",
                lookup.host_counterpart(term_id),
            )


def _message(finding: ViralFinding) -> tuple[str, str]:
    """Warning message and suggestion for one finding."""
    target = (
        finding.counterpart
        or f"the matching term under {HOST_CELLULAR_COMPONENT} host cellular component"
    )
    message = (
        f"{finding.term_id} is restricted by GO to cellular organisms ({IN_TAXON} "
        f"{CELLULAR_ORGANISMS}), and this is a viral protein: GO states its location "
        f"as {target}"
    )
    if finding.where == "ROW" and finding.action != "NEW":
        suggestion = (
            f"MODIFY to {target}: the same localization, stated in GO's host-cell "
            "terms. If the localization itself is not supported, use REMOVE or "
            "MARK_AS_OVER_ANNOTATED instead. See projects/CYTOPLASM.md."
        )
    else:
        suggestion = f"Use {target} instead. See projects/CYTOPLASM.md."
    return message, suggestion


def check_viral_host_terms(
    data: Dict[str, Any],
    report: Any,
    yaml_file: Optional[Path],
    lookup: Optional[Union[ViralLookup, Callable[[], ViralLookup]]],
) -> None:
    """Add a ``viral_host_terms`` warning for each finding in a viral review.

    *lookup* may be a factory such as :func:`go_viral_lookup`. It is called only once
    the review is known to be viral, so validating any other review never builds it.
    """
    from ai_gene_review.validation.validation_report import ValidationSeverity

    if yaml_file is None or lookup is None:
        return
    domain = domain_for_review(Path(yaml_file))
    if domain != VIRUSES:
        return
    resolved = lookup if isinstance(lookup, ViralLookup) else lookup()
    for finding in find_viral_host_findings(data, domain, resolved):
        message, suggestion = _message(finding)
        report.add_issue(
            ValidationSeverity.WARNING,
            message,
            path=finding.path,
            suggestion=suggestion,
            validation_category="BestPractices",
            check_type=CHECK_TYPE,
        )


#: A known case the lookup must get right: cytoplasm is cells-only, and its host-cell
#: counterpart is host cell cytoplasm.
PROBE = ("GO:0005737", "GO:0030430")


def verify_lookup(lookup: ViralLookup) -> ViralLookup:
    """Return *lookup* if it gets :data:`PROBE` right; raise otherwise.

    The check rests on GO's ``RO:0002162`` axioms and its "host cell" naming. If a
    GO snapshot stopped exposing either, every viral row would pass silently, a
    confident and entirely false result. This fails loudly instead, in the manner of
    ``action_consistency.GoAncestors.load``.

    >>> sound = ViralLookup(lambda t: t == "GO:0005737", {"GO:0005737": "GO:0030430"}.get)
    >>> verify_lookup(sound) is sound
    True
    """
    term, host_term = PROBE
    if not lookup.cellular_only(term):
        raise RuntimeError(
            f"viral host-term lookup is broken: GO no longer restricts {term} to "
            f"cellular organisms ({IN_TAXON} {CELLULAR_ORGANISMS})"
        )
    if lookup.host_counterpart(term) != host_term:
        raise RuntimeError(
            f"viral host-term lookup is broken: the host-cell counterpart of {term} "
            f"is {lookup.host_counterpart(term)}, not {host_term}"
        )
    return lookup


@lru_cache(maxsize=1)
def go_viral_lookup() -> ViralLookup:
    """The shared lookup over the local GO sqlite (oaklib), cached per process.

    Verified against :data:`PROBE` before it is returned.
    """
    from ai_gene_review.validation.decomposition import _go_adapter

    adapter = _go_adapter()
    part_of_or_is_a = ["rdfs:subClassOf", "BFO:0000050"]
    restricted: Dict[str, bool] = {}

    def cellular_only(term_id: str) -> bool:
        if term_id not in restricted:
            lineage = {term_id} | set(
                adapter.ancestors(term_id, predicates=part_of_or_is_a, reflexive=False)
            )
            restricted[term_id] = CELLULAR_COMPONENT in lineage and any(
                obj == CELLULAR_ORGANISMS
                for _subj, pred, obj in adapter.relationships(
                    list(lineage), predicates=[IN_TAXON]
                )
            )
        return restricted[term_id]

    by_label: Dict[str, str] = {}
    for host_term in adapter.descendants(
        HOST_CELLULAR_COMPONENT, predicates=part_of_or_is_a, reflexive=False
    ):
        label = adapter.label(host_term)
        if label:
            by_label.setdefault(label.lower(), host_term)

    def host_counterpart(term_id: str) -> Optional[str]:
        label = (adapter.label(term_id) or "").lower()
        return by_label.get(f"host cell {label}") or by_label.get(f"host {label}")

    return verify_lookup(ViralLookup(cellular_only, host_counterpart))


AUDIT_HEADER = ["file", "path", "where", "action", "term_id", "host_counterpart"]


def audit(paths: List[Path], lookup: ViralLookup) -> Iterator[List[str]]:
    """TSV rows (header first) of every finding across the given reviews."""
    yield AUDIT_HEADER
    for path in paths:
        domain = domain_for_review(path)
        if domain != VIRUSES:
            continue
        data = _load_yaml(path)
        for f in find_viral_host_findings(data, domain, lookup):
            yield [str(path), f.path, f.where, f.action, f.term_id, f.counterpart or ""]


def main(argv: Optional[List[str]] = None) -> None:
    """Write the corpus-wide audit TSV (default ``reports/viral-host-terms.tsv``)."""
    import argparse
    import csv

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "paths", nargs="*", type=Path, help="review YAMLs (default: all)"
    )
    parser.add_argument(
        "-o", "--output", type=Path, default=Path("reports/viral-host-terms.tsv")
    )
    args = parser.parse_args(argv)
    paths = args.paths or sorted(Path("genes").glob("*/*/*-ai-review.yaml"))
    rows = list(audit(paths, go_viral_lookup()))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as fh:
        csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(rows)
    print(f"{len(rows) - 1} findings -> {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
