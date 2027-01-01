"""Preserve source evidence identifiers and share coarse evidence categories."""

from collections.abc import Iterable


# This is a reporting/policy category, NOT a GAF mapping or an assertion that
# combinatorial evidence is identical to EXP. Keep the source identifier in
# annotations, strict matching and exports. See docs/goa-evidence.md.
COMBINATORIAL_MANUAL_EVIDENCE = "ECO:0007744"
EXPERIMENTAL_EVIDENCE_CODES = frozenset({
    "EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP",
    COMBINATORIAL_MANUAL_EVIDENCE,
})
LITERATURE_EVIDENCE_CODES = (
    EXPERIMENTAL_EVIDENCE_CODES - {"HTP", "HDA", "HMP", "HGI", "HEP"}
) | {"TAS", "NAS"}


def source_evidence_code(go_code: str | None, eco_id: str | None = None) -> str:
    """Use a supplied GO shorthand, otherwise preserve the supplied ECO id."""
    return (go_code or "").strip() or (eco_id or "").strip()


def evidence_matches(code: str | None, accepted: Iterable[str]) -> bool:
    """Apply broad EXP policy to evidence with an experimental component.

    Exact configured ECO matches also work. This does not license an IDA/IMP
    inference or change an annotation's evidence identifier.
    """
    value = source_evidence_code(code)
    accepted = frozenset(accepted)
    return value in accepted or (
        value == COMBINATORIAL_MANUAL_EVIDENCE and "EXP" in accepted
    )


#: Declared ``support_role`` values that say a quote is not evidence for the
#: annotated term (or core function) it sits under.
NON_EVIDENCE_ROLES = frozenset({"CONSISTENT_WITH", "CONTRADICTS"})

#: Review actions that reject the annotated term as written: removing it, marking
#: it over-annotated, or correcting it (``MODIFY``, which includes sign and lateral
#: corrections such as positive -> negative regulation of X). On such a row a
#: quote that contradicts the term is the case for the verdict. On a refining
#: ``MODIFY`` (membrane -> plasma membrane) the term is true, so ``CONTRADICTS``
#: would be a curation mistake there; admitting ``MODIFY`` costs nothing.
REJECTING_ACTIONS = frozenset({"REMOVE", "MARK_AS_OVER_ANNOTATED", "MODIFY"})


def declared_support_role(item: object) -> str:
    """The declared ``support_role`` of a quote item; ``SUPPORTS`` when absent.

    >>> declared_support_role({"support_role": "CONTRADICTS"})
    'CONTRADICTS'
    >>> declared_support_role({"supporting_text": "q"})
    'SUPPORTS'
    >>> declared_support_role("PMID:1")
    'SUPPORTS'
    """
    return (item.get("support_role") if isinstance(item, dict) else None) or "SUPPORTS"


def counts_as_evidence(item: object, action: str | None, negated: bool = False) -> bool:
    """Whether a quote item is evidence for the review's verdict on its row.

    ``support_role`` is relative to the annotated term, never to the verdict. A
    ``SUPPORTS`` item is evidence (the default, so undeclared quotes always
    count); ``CONSISTENT_WITH`` never is. A ``CONTRADICTS`` item is evidence
    where the row's verdict stands against the term: the action rejects it
    (``REJECTING_ACTIONS``), or the row is a NOT annotation (*negated*) that
    the action keeps. Both together cancel out: removing a NOT row reinstates
    the term. *action* is None for a core function, which asserts its activity.

    >>> counts_as_evidence({}, "ACCEPT")
    True
    >>> counts_as_evidence({"support_role": "CONTRADICTS"}, "ACCEPT")
    False
    >>> counts_as_evidence({"support_role": "CONTRADICTS"}, "REMOVE")
    True
    >>> counts_as_evidence({"support_role": "CONTRADICTS"}, "MODIFY")
    True
    >>> counts_as_evidence({"support_role": "CONSISTENT_WITH"}, "REMOVE")
    False
    >>> counts_as_evidence({"support_role": "CONTRADICTS"}, "ACCEPT", negated=True)
    True
    >>> counts_as_evidence({"support_role": "CONTRADICTS"}, "REMOVE", negated=True)
    False
    """
    role = declared_support_role(item)
    if role == "SUPPORTS":
        return True
    return role == "CONTRADICTS" and (action in REJECTING_ACTIONS) != bool(negated)
