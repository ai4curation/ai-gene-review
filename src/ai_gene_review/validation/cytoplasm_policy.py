"""Warn when a eukaryotic review treats ``GO:0005737`` cytoplasm as a core location.

GO defines cytoplasm as "The contents of a cell excluding the plasma membrane and
nucleus, but including other subcellular structures." In a eukaryote that takes in
the cytosol and every organelle, so the term says little more than "not nuclear, not
extracellular". It is true of almost every protein that is neither nuclear nor
secreted, it is what a naive predictor outputs (the ``LOCALIZATION_DEFAULT`` error
type), and when an author writes "cytoplasmic" they usually mean cytosolic. The
policy is ``projects/CYTOPLASM.md``. In short:

* **Eukaryotes.** Cytoplasm never names where a core activity happens, so a row is
  never ``ACCEPT`` (which marks the core function) and ``core_functions.locations``
  never names it. A row whose term is entailed by a more specific location the review
  asserts (cytosol, an organelle, a granule, the cell cortex) is ``TOO_GENERAL``. This
  is the "membrane (which membrane?)" case of the 2026-11-14 ruling. A row whose own
  evidence resolves a sub-location is ``MODIFY``. Otherwise it is ``KEEP_AS_NON_CORE``.
  A ``NEW`` cytoplasm row adds a claim that carries almost no information, and so does
  a ``MODIFY`` whose replacement is cytoplasm: a wrong specific location is corrected
  laterally, to the location that is right, not up to cytoplasm, and a location the
  row's own evidence does not establish is ``MARK_AS_OVER_ANNOTATED``.
* **Prokaryotes.** With no organelles, cytoplasm is the main localisation contrast
  (with membrane, periplasm and the outside) and is informative. The normal rules
  apply, and like a root organelle term it is never ``TOO_GENERAL``.
* **Viruses** are covered by ``viral_host_terms``: GO restricts cytoplasm to cellular
  organisms, so a viral protein's location is ``GO:0030430`` host cell cytoplasm.
  Entries whose lineage cannot be read are out of scope.

What is flagged (WARNING, ``check_type: cytoplasm_policy``), for eukaryotic entries
only, judged from the ``OC`` lineage of the UniProt record beside the review:

* an ``ACCEPT`` or ``NEW`` row on ``GO:0005737`` that is not ``NOT``-qualified;
* a ``MODIFY`` row whose ``proposed_replacement_terms`` names ``GO:0005737``, which
  is as much an author-supplied cytoplasm assertion as a ``NEW`` row;
* ``GO:0005737`` in ``core_functions[].locations``;
* ``GO:0005737`` in ``functional_isoforms[].isoform_specific_terms``. An isoform-specific
  location usually says that one form is outside an organelle the others are in
  (MECR's cMECR is not mitochondrial), and cytoplasm, which contains the organelle,
  cannot say that;
* a ``TOO_GENERAL`` row on ``GO:0005737`` whose more specific locations are asserted
  only with a weaker qualifier (an ``is_active_in`` row beside ``located_in``
  cytosol), so nothing in the review entails it. The policy's first release gave
  qualifier-blind advice that produced rows like this.

Severity is WARNING. Thousands of merged rows predate the policy, and it applies to
new and revisited reviews rather than condemning those. ``just validate`` runs per
gene, so an author sees only their own.

The audit entry point (``python -m ai_gene_review.validation.cytoplasm_policy``,
``just cytoplasm-audit``) lists every row the policy would change across the corpus,
including three categories the validator leaves alone because they need judgement:
``MODIFY`` on a propagated eukaryotic row, whose evidence stops at cytoplasm by
construction; eukaryotic ``TOO_GENERAL`` rows with nothing under cytoplasm asserted
at all, which ``action_consistency`` already warns on; and prokaryotic
``TOO_GENERAL`` rows, since cytoplasm is informative there.

Entailment follows the conventions of ``action_consistency``. A row on one isoform is
not made ``TOO_GENERAL`` by a row on a different isoform. A qualifier must be entailed
as well as the term: ``is_active_in`` and ``part_of`` entail ``located_in``, but
``located_in`` cytosol does not entail ``is_active_in`` cytoplasm. A core-function
location counts as ``is_active_in``, since the schema defines it as where the gene
product functions.
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, FrozenSet, Iterator, List, Optional, Tuple

from ai_gene_review.validation.action_consistency import _qualifier_entails

CYTOPLASM = "GO:0005737"
CYTOPLASM_LABEL = "cytoplasm"
CHECK_TYPE = "cytoplasm_policy"

EUKARYOTA = "Eukaryota"
PROKARYOTES = frozenset({"Bacteria", "Archaea"})

#: Evidence codes whose source is itself a cytoplasm annotation, keyword or mapping
#: (a PAINT node, a UniProt subcellular location, an ortholog's row, a signature).
#: A MODIFY on one of these has no evidence of its own for the deeper term.
PROPAGATED_EVIDENCE = frozenset(
    {"IBA", "IBD", "IEA", "ISS", "ISO", "ISA", "ISM", "IGC", "RCA"}
)

#: Actions under which a row's term stays asserted as true.
ASSERTING_ACTIONS = frozenset({"ACCEPT", "KEEP_AS_NON_CORE", "NEW", "TOO_GENERAL"})

#: The qualifier a core-function location carries. The schema defines
#: ``CoreFunction.locations`` as where the gene product functions, which is
#: ``is_active_in`` (and so also ``located_in``).
CORE_LOCATION_QUALIFIER = "is_active_in"

#: An asserted location: ``(term id, qualifier or None)``.
Assertion = Tuple[str, Optional[str]]

#: Maps a term id to its strict is_a/part_of ancestors.
Ancestors = Callable[[str], FrozenSet[str]]

_OC_RE = re.compile(r"^OC   ([A-Za-z]+)", re.M)


def uniprot_domain(uniprot_text: str) -> Optional[str]:
    """The top-level lineage name from a UniProt flat file's first ``OC`` line.

    >>> uniprot_domain("ID   X\\nOC   Eukaryota; Metazoa; Chordata;\\n")
    'Eukaryota'
    >>> uniprot_domain("OC   Bacteria; Pseudomonadota.\\n")
    'Bacteria'
    >>> uniprot_domain("ID   X\\n") is None
    True
    """
    match = _OC_RE.search(uniprot_text)
    return match.group(1) if match else None


def domain_for_review(yaml_file: Path) -> Optional[str]:
    """Lineage domain from the UniProt record beside a review (None if none).

    Reads only up to the first ``OC`` line, which comes near the top of the record,
    so a corpus-wide pass does not read every record in full.
    """
    records = sorted(Path(yaml_file).parent.glob("*-uniprot.txt"))
    if not records:
        return None
    with records[0].open(errors="replace") as fh:
        for line in fh:
            if line.startswith("OC   "):
                return uniprot_domain(line)
            if line.startswith("SQ   "):
                break
    return None


def _term_id(annotation: Dict[str, Any]) -> Optional[str]:
    term = annotation.get("term")
    return term.get("id") if isinstance(term, dict) else None


def _action(annotation: Dict[str, Any]) -> Optional[str]:
    review = annotation.get("review")
    if not isinstance(review, dict):
        return None
    action = review.get("action")
    return action if isinstance(action, str) else None


def _annotations(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    rows = data.get("existing_annotations")
    return [r for r in rows if isinstance(r, dict)] if isinstance(rows, list) else []


def _core_functions(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    rows = data.get("core_functions")
    return [r for r in rows if isinstance(r, dict)] if isinstance(rows, list) else []


def _location_ids(core_function: Dict[str, Any]) -> List[str]:
    locations = core_function.get("locations")
    if not isinstance(locations, list):
        return []
    return [
        str(loc["id"])
        for loc in locations
        if isinstance(loc, dict) and isinstance(loc.get("id"), str)
    ]


def _replacement_ids(annotation: Dict[str, Any]) -> List[str]:
    """Ids a MODIFY row proposes in place of its term (empty for other actions)."""
    if _action(annotation) != "MODIFY":
        return []
    review = annotation.get("review") or {}
    replacements = review.get("proposed_replacement_terms")
    if not isinstance(replacements, list):
        return []
    return [
        str(repl["id"])
        for repl in replacements
        if isinstance(repl, dict) and isinstance(repl.get("id"), str)
    ]


def _comparable(isoform: Optional[str], annotation: Dict[str, Any]) -> bool:
    """Whether *annotation* can entail a row on *isoform*.

    Rows on two different isoforms make independent claims, as in
    ``action_consistency._comparable``; a row with no isoform applies to every one.

    >>> _comparable("P1-1", {"isoform": "P1-2"})
    False
    >>> _comparable("P1-1", {}), _comparable(None, {"isoform": "P1-2"})
    (True, True)
    """
    other = annotation.get("isoform")
    return not (isoform and other and isoform != other)


def _isoform_term_ids(data: Dict[str, Any]) -> List[Tuple[int, int, str]]:
    """``(isoform index, term index, id)`` for every ``isoform_specific_terms`` entry."""
    isoforms = data.get("functional_isoforms")
    if not isinstance(isoforms, list):
        return []
    found = []
    for iso_index, isoform in enumerate(isoforms):
        terms = (
            isoform.get("isoform_specific_terms") if isinstance(isoform, dict) else None
        )
        if not isinstance(terms, list):
            continue
        for term_index, term in enumerate(terms):
            if isinstance(term, dict) and isinstance(term.get("id"), str):
                found.append((iso_index, term_index, str(term["id"])))
    return found


def asserted_locations(
    data: Dict[str, Any],
    skip_index: Optional[int] = None,
    isoform: Optional[str] = None,
) -> List[Assertion]:
    """``(term id, qualifier)`` pairs the review asserts as true, besides row *skip_index*.

    Rows kept under an asserting action, with their qualifier; the replacements a
    MODIFY proposes, which keep the row's qualifier; and the core-function locations,
    as :data:`CORE_LOCATION_QUALIFIER`. ``NOT`` rows assert nothing positive, and with
    *isoform* set, rows on a different isoform are left out.

    >>> doc = {"existing_annotations": [
    ...     {"term": {"id": "GO:0005737"}, "qualifier": "located_in",
    ...      "review": {"action": "ACCEPT"}},
    ...     {"term": {"id": "GO:0005634"}, "review": {"action": "REMOVE"}},
    ...     {"term": {"id": "GO:0005739"}, "qualifier": "located_in",
    ...      "review": {"action": "MODIFY",
    ...                 "proposed_replacement_terms": [{"id": "GO:0005759"}]}}],
    ...  "core_functions": [{"locations": [{"id": "GO:0005829"}]}]}
    >>> asserted_locations(doc, skip_index=0)
    [('GO:0005759', 'located_in'), ('GO:0005829', 'is_active_in')]
    """
    found: List[Assertion] = []
    for index, annotation in enumerate(_annotations(data)):
        if (
            index == skip_index
            or annotation.get("negated")
            or not _comparable(isoform, annotation)
        ):
            continue
        qualifier = annotation.get("qualifier")
        term_id = _term_id(annotation)
        if _action(annotation) in ASSERTING_ACTIONS and term_id:
            found.append((term_id, qualifier))
        found.extend((repl, qualifier) for repl in _replacement_ids(annotation))
    for core_function in _core_functions(data):
        found.extend(
            (loc, CORE_LOCATION_QUALIFIER) for loc in _location_ids(core_function)
        )
    return found


def asserted_terms(
    data: Dict[str, Any],
    skip_index: Optional[int] = None,
    isoform: Optional[str] = None,
) -> set[str]:
    """Term ids of :func:`asserted_locations`, whatever their qualifier."""
    return {term for term, _ in asserted_locations(data, skip_index, isoform)}


def split_entailing(
    data: Dict[str, Any],
    skip_index: Optional[int],
    ancestors: Ancestors,
    isoform: Optional[str] = None,
    qualifier: Optional[str] = None,
) -> Tuple[List[str], List[str]]:
    """Asserted locations under cytoplasm, split by whether they entail the row.

    Returns ``(entailing, weaker)``. A term entails a cytoplasm row with *qualifier*
    when some assertion of it carries a qualifier that entails *qualifier*
    (``action_consistency._qualifier_entails``); a term asserted under cytoplasm only
    with weaker qualifiers is in ``weaker``. Cytoskeleton, microtubule, centrosome,
    ribosome and nucleoid are in neither: GO does not place them under cytoplasm,
    because they also occur in the nucleus or in organelles.

    >>> parents = {"GO:0005829": frozenset({"GO:0005737"})}
    >>> lookup = lambda t: parents.get(t, frozenset())
    >>> doc = {"existing_annotations": [
    ...     {"term": {"id": "GO:0005829"}, "qualifier": "located_in",
    ...      "review": {"action": "ACCEPT"}}]}
    >>> split_entailing(doc, None, lookup, qualifier="located_in")
    (['GO:0005829'], [])
    >>> split_entailing(doc, None, lookup, qualifier="is_active_in")
    ([], ['GO:0005829'])
    """
    entailing: set[str] = set()
    under: set[str] = set()
    target = {"qualifier": qualifier}
    for term, term_qualifier in asserted_locations(data, skip_index, isoform):
        if term == CYTOPLASM or CYTOPLASM not in ancestors(term):
            continue
        under.add(term)
        if _qualifier_entails({"qualifier": term_qualifier}, target):
            entailing.add(term)
    return sorted(entailing), sorted(under - entailing)


def entailing_terms(
    data: Dict[str, Any],
    skip_index: Optional[int],
    ancestors: Ancestors,
    isoform: Optional[str] = None,
    qualifier: Optional[str] = None,
) -> List[str]:
    """Asserted terms that make a cytoplasm row ``TOO_GENERAL`` (see :func:`split_entailing`)."""
    return split_entailing(data, skip_index, ancestors, isoform, qualifier)[0]


@dataclass(frozen=True)
class CytoplasmFinding:
    """One row or core-function location the policy would change."""

    category: str
    path: str
    action: str
    evidence_type: str
    reference: str
    entailing: tuple[str, ...]
    term_id: str = CYTOPLASM
    qualifier: str = ""
    weaker: tuple[str, ...] = ()


#: Categories that ``just validate`` reports; the rest are audit-only.
WARNED_CATEGORIES = frozenset(
    {
        "EUK_ACCEPT",
        "EUK_NEW",
        "EUK_MODIFY_TO_CYTOPLASM",
        "EUK_CORE_LOCATION",
        "EUK_ISOFORM_TERM",
        "EUK_TOO_GENERAL_WEAKER",
    }
)


def find_cytoplasm_findings(
    data: Dict[str, Any],
    domain: Optional[str],
    ancestors: Optional[Ancestors] = None,
) -> Iterator[CytoplasmFinding]:
    """Yield every place the cytoplasm policy would change in one review.

    Categories, eukaryotes:

    * ``EUK_ACCEPT``, ``EUK_NEW``: an ACCEPT or NEW cytoplasm row (warned);
    * ``EUK_MODIFY_TO_CYTOPLASM``: a MODIFY whose replacement is cytoplasm (warned);
    * ``EUK_CORE_LOCATION``: cytoplasm in ``core_functions.locations`` (warned);
    * ``EUK_ISOFORM_TERM``: cytoplasm in ``isoform_specific_terms`` (warned);
    * ``EUK_MODIFY_PROPAGATED``: MODIFY on a propagated row, whose evidence stops at
      cytoplasm (use TOO_GENERAL, or KEEP_AS_NON_CORE plus a NEW row for the
      specific location on its own evidence);
    * ``EUK_TOO_GENERAL_WEAKER``: TOO_GENERAL, but the locations under cytoplasm are
      asserted only with a weaker qualifier (warned; needs *ancestors*);
    * ``EUK_TOO_GENERAL_UNENTAILED``: TOO_GENERAL with nothing under cytoplasm
      asserted at all (needs *ancestors*).

    Prokaryotes: ``PROK_TOO_GENERAL``, since cytoplasm is informative there.

    >>> doc = {"existing_annotations": [
    ...     {"term": {"id": "GO:0005737"}, "evidence_type": "IBA",
    ...      "review": {"action": "ACCEPT"}}]}
    >>> [f.category for f in find_cytoplasm_findings(doc, "Eukaryota")]
    ['EUK_ACCEPT']
    >>> list(find_cytoplasm_findings(doc, "Bacteria"))
    []
    """
    eukaryote = domain == EUKARYOTA
    prokaryote = domain in PROKARYOTES
    if not (eukaryote or prokaryote):
        return
    for index, annotation in enumerate(_annotations(data)):
        if _term_id(annotation) != CYTOPLASM or annotation.get("negated"):
            continue
        action = _action(annotation) or ""
        evidence = str(annotation.get("evidence_type") or "")
        reference = str(annotation.get("original_reference_id") or "")
        path = f"existing_annotations[{index}]"
        qualifier = str(annotation.get("qualifier") or "")
        category: Optional[str] = None
        entailing: tuple[str, ...] = ()
        weaker: tuple[str, ...] = ()
        if ancestors is not None and (eukaryote or action == "TOO_GENERAL"):
            found, below = split_entailing(
                data, index, ancestors, annotation.get("isoform"), qualifier or None
            )
            entailing, weaker = tuple(found), tuple(below)
        if prokaryote:
            if action == "TOO_GENERAL":
                category = "PROK_TOO_GENERAL"
        elif action == "ACCEPT":
            category = "EUK_ACCEPT"
        elif action == "NEW":
            category = "EUK_NEW"
        elif action == "MODIFY" and evidence in PROPAGATED_EVIDENCE:
            category = "EUK_MODIFY_PROPAGATED"
        elif action == "TOO_GENERAL" and ancestors is not None and not entailing:
            category = (
                "EUK_TOO_GENERAL_WEAKER" if weaker else "EUK_TOO_GENERAL_UNENTAILED"
            )
        if category:
            yield CytoplasmFinding(
                category,
                f"{path}.review.action",
                action,
                evidence,
                reference,
                entailing,
                qualifier=qualifier,
                weaker=weaker,
            )
    if not eukaryote:
        return
    for index, annotation in enumerate(_annotations(data)):
        if annotation.get("negated"):
            continue
        for repl_index, repl_id in enumerate(_replacement_ids(annotation)):
            if repl_id != CYTOPLASM:
                continue
            qualifier = str(annotation.get("qualifier") or "")
            entailing = ()
            if ancestors is not None:
                entailing = tuple(
                    entailing_terms(
                        data,
                        index,
                        ancestors,
                        annotation.get("isoform"),
                        qualifier or None,
                    )
                )
            yield CytoplasmFinding(
                "EUK_MODIFY_TO_CYTOPLASM",
                f"existing_annotations[{index}].review"
                f".proposed_replacement_terms[{repl_index}]",
                "MODIFY",
                str(annotation.get("evidence_type") or ""),
                str(annotation.get("original_reference_id") or ""),
                entailing,
                _term_id(annotation) or "",
                qualifier,
            )
    for iso_index, term_index, term_id in _isoform_term_ids(data):
        if term_id == CYTOPLASM:
            yield CytoplasmFinding(
                "EUK_ISOFORM_TERM",
                f"functional_isoforms[{iso_index}].isoform_specific_terms[{term_index}]",
                "ISOFORM_SPECIFIC",
                "",
                "",
                (),
            )
    for index, core_function in enumerate(_core_functions(data)):
        for loc_index, term_id in enumerate(_location_ids(core_function)):
            if term_id == CYTOPLASM:
                yield CytoplasmFinding(
                    "EUK_CORE_LOCATION",
                    f"core_functions[{index}].locations[{loc_index}]",
                    "CORE_FUNCTION",
                    "",
                    "",
                    (),
                )


def mentions_cytoplasm(data: Dict[str, Any]) -> bool:
    """Whether any row, replacement, core location or isoform term uses cytoplasm.

    Lets the validator skip reading the UniProt record for most reviews.

    >>> mentions_cytoplasm({"core_functions": [{"locations": [{"id": "GO:0005737"}]}]})
    True
    >>> mentions_cytoplasm({"existing_annotations": [{"term": {"id": "GO:0005829"},
    ...     "review": {"action": "MODIFY",
    ...                "proposed_replacement_terms": [{"id": "GO:0005737"}]}}]})
    True
    >>> mentions_cytoplasm({"existing_annotations": [{"term": {"id": "GO:0005829"}}]})
    False
    """
    return (
        any(_term_id(a) == CYTOPLASM for a in _annotations(data))
        or any(CYTOPLASM in _replacement_ids(a) for a in _annotations(data))
        or any(CYTOPLASM in _location_ids(c) for c in _core_functions(data))
        or any(term_id == CYTOPLASM for _, _, term_id in _isoform_term_ids(data))
    )


def _row_advice(finding: CytoplasmFinding, ontology_checked: bool) -> str:
    """What to do instead, given what the review already asserts."""
    if finding.entailing:
        return (
            f"The review already asserts {', '.join(finding.entailing)}, which entails "
            "cytoplasm, so use TOO_GENERAL."
        )
    tail = (
        "Nothing the review asserts entails cytoplasm, so"
        if ontology_checked
        else "Otherwise"
    )
    weaker = ""
    if finding.weaker:
        weaker = (
            f"The review asserts {', '.join(finding.weaker)}, but not with a qualifier "
            f"that entails this row's {finding.qualifier}, so that does not make it "
            "TOO_GENERAL. "
        )
    return (
        f"{weaker}Use MODIFY if this row's own evidence resolves where in the cytoplasm "
        "the protein is (cytosol for diffuse staining or a high-speed supernatant; the "
        f"organelle or granule a marker identifies). {tail} use KEEP_AS_NON_CORE, and "
        "add a NEW row for a specific location only on evidence of its own."
    )


def _message(finding: CytoplasmFinding, ontology_checked: bool) -> tuple[str, str]:
    """Warning message and suggestion for a warned finding."""
    if finding.category == "EUK_CORE_LOCATION":
        return (
            "core_functions names GO:0005737 cytoplasm as a location: in a eukaryote "
            "cytoplasm includes the organelles, so it does not say where the activity "
            "happens",
            "Name the compartment where the activity is shown to happen (GO:0005829 "
            "cytosol, an organelle or its sub-compartment), or omit the location. See "
            "projects/CYTOPLASM.md.",
        )
    if finding.category == "EUK_NEW":
        return (
            "NEW GO:0005737 cytoplasm row on a eukaryotic protein: the term includes "
            "every organelle and adds almost no information",
            "Propose the specific location the evidence supports (GO:0005829 cytosol, "
            "an organelle, a granule), or drop the row. See projects/CYTOPLASM.md.",
        )
    if finding.category == "EUK_MODIFY_TO_CYTOPLASM":
        already = ""
        if finding.entailing:
            already = (
                f"The review already asserts {', '.join(finding.entailing)}, so the "
                "cytoplasm replacement adds nothing. "
            )
        return (
            f"MODIFY replaces {finding.term_id} with GO:0005737 cytoplasm on a "
            "eukaryotic protein: the replacement asserts cytoplasm just as a NEW row "
            "would, and the term includes every organelle",
            f"{already}If the specific location is wrong, correct it laterally to the "
            "location that is right (a membrane, the organelle, cytosol), not up to "
            "cytoplasm. If it is right but peripheral, keep the original term as "
            "KEEP_AS_NON_CORE. If this row's own evidence does not establish it, use "
            "MARK_AS_OVER_ANNOTATED. See projects/CYTOPLASM.md.",
        )
    if finding.category == "EUK_ISOFORM_TERM":
        return (
            "functional_isoforms names GO:0005737 cytoplasm as an isoform-specific term "
            "on a eukaryotic protein: cytoplasm contains every organelle, so it cannot "
            "say that this form is outside one",
            "Name the compartment the evidence supports for this form (GO:0005829 "
            "cytosol for diffuse staining or a high-speed supernatant), or omit the "
            "term. See projects/CYTOPLASM.md.",
        )
    if finding.category == "EUK_TOO_GENERAL_WEAKER":
        return (
            f"GO:0005737 cytoplasm ({finding.qualifier}) is TOO_GENERAL, but the review "
            f"asserts {', '.join(finding.weaker)} only with a qualifier that does not "
            f"entail {finding.qualifier}, so nothing makes this row redundant",
            "Use KEEP_AS_NON_CORE, or MODIFY to the specific location with this row's "
            "qualifier if the row's own evidence supports it (a propagated row's does "
            "not). See projects/CYTOPLASM.md.",
        )
    return (
        "GO:0005737 cytoplasm is ACCEPTed (core) on a eukaryotic protein: cytoplasm "
        "includes every organelle, so it never names where a core activity happens",
        _row_advice(finding, ontology_checked) + " See projects/CYTOPLASM.md.",
    )


def check_cytoplasm_policy(
    data: Dict[str, Any],
    report: Any,
    yaml_file: Optional[Path],
    ancestors: Optional[Ancestors] = None,
) -> None:
    """Add a ``cytoplasm_policy`` warning for each warned finding in *data*."""
    from ai_gene_review.validation.validation_report import ValidationSeverity

    if yaml_file is None or not mentions_cytoplasm(data):
        return
    domain = domain_for_review(Path(yaml_file))
    for finding in find_cytoplasm_findings(data, domain, ancestors):
        if finding.category not in WARNED_CATEGORIES:
            continue
        message, suggestion = _message(finding, ancestors is not None)
        report.add_issue(
            ValidationSeverity.WARNING,
            message,
            path=finding.path,
            suggestion=suggestion,
            validation_category="BestPractices",
            check_type=CHECK_TYPE,
        )


def _load_yaml(path: Path) -> Dict[str, Any]:
    import yaml

    loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
    with path.open() as fh:
        return yaml.load(fh, Loader=loader) or {}


AUDIT_HEADER = [
    "file",
    "domain",
    "category",
    "path",
    "term_id",
    "action",
    "evidence_type",
    "original_reference_id",
    "qualifier",
    "entailing_terms",
    "weaker_qualifier_terms",
]


def audit(
    paths: List[Path], ancestors: Optional[Ancestors]
) -> tuple[List[List[str]], Counter, Counter]:
    """Findings as TSV rows (header first), plus two tallies for the summary.

    The first tally counts every non-NOT cytoplasm row by ``(domain, action)``, the
    second counts findings by category. Reviews whose lineage cannot be read are
    tallied under ``unknown`` and produce no findings.
    """
    rows: List[List[str]] = [AUDIT_HEADER]
    by_action: Counter = Counter()
    by_category: Counter = Counter()
    for path in paths:
        text = path.read_text(errors="replace")
        if CYTOPLASM not in text:
            continue
        data = _load_yaml(path)
        domain = domain_for_review(path) or "unknown"
        for annotation in _annotations(data):
            if _term_id(annotation) == CYTOPLASM and not annotation.get("negated"):
                by_action[(domain, _action(annotation) or "none")] += 1
        for f in find_cytoplasm_findings(data, domain, ancestors):
            by_category[f.category] += 1
            rows.append(
                [
                    str(path),
                    domain,
                    f.category,
                    f.path,
                    f.term_id,
                    f.action,
                    f.evidence_type,
                    f.reference,
                    f.qualifier,
                    ",".join(f.entailing),
                    ",".join(f.weaker),
                ]
            )
    return rows, by_action, by_category


def main(argv: Optional[List[str]] = None) -> None:
    """Write the corpus-wide audit TSV (default ``reports/cytoplasm-policy.tsv``)."""
    import argparse
    import csv

    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "paths", nargs="*", type=Path, help="review YAMLs (default: all)"
    )
    parser.add_argument(
        "-o", "--output", type=Path, default=Path("reports/cytoplasm-policy.tsv")
    )
    parser.add_argument(
        "--no-ontology",
        action="store_true",
        help="skip the GO hierarchy (no TOO_GENERAL entailment check)",
    )
    args = parser.parse_args(argv)
    paths = args.paths or sorted(Path("genes").glob("*/*/*-ai-review.yaml"))
    ancestors: Optional[Ancestors] = None
    if not args.no_ontology:
        from ai_gene_review.validation.action_consistency import go_ancestors

        ancestors = go_ancestors().load()
    rows, by_action, by_category = audit(paths, ancestors)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as fh:
        csv.writer(fh, delimiter="\t", lineterminator="\n").writerows(rows)

    print(f"cytoplasm (GO:0005737) rows in {len(paths)} reviews:", file=sys.stderr)
    # Always show "unknown", so a zero there says the columns are exhaustive.
    domains = sorted({d for d, _ in by_action} | {"unknown"})
    actions = sorted(
        {a for _, a in by_action},
        key=lambda a: -sum(by_action[(d, a)] for d in domains),
    )
    print("  " + "\t".join(["action", *domains]), file=sys.stderr)
    for action in actions:
        cells = [str(by_action[(d, action)]) for d in domains]
        print("  " + "\t".join([action, *cells]), file=sys.stderr)
    print("findings by category:", file=sys.stderr)
    for category, count in sorted(by_category.items()):
        flag = " (warned)" if category in WARNED_CATEGORIES else ""
        print(f"  {category}\t{count}{flag}", file=sys.stderr)
    print(f"{len(rows) - 1} findings -> {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
