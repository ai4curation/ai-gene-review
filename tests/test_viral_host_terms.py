"""Tests for the viral host-cell term check (``viral_host_terms`` warnings).

GO restricts intracellular cellular-component terms to cellular organisms, so a viral
protein's location is stated with the host-cell terms (``projects/CYTOPLASM.md``).
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import pytest

from ai_gene_review.validation.viral_host_terms import (
    CHECK_TYPE,
    ViralLookup,
    check_viral_host_terms,
    find_viral_host_findings,
    verify_lookup,
)
from ai_gene_review.validation.validation_report import ValidationReport

CYTOPLASM = "GO:0005737"
HOST_CYTOPLASM = "GO:0030430"
NUCLEUS = "GO:0005634"
HOST_NUCLEUS = "GO:0042025"
VIRION_MEMBRANE = "GO:0055036"
CELLULAR_ONLY_NO_HOST_TERM = "GO:9999991"

#: A fixed lookup mirroring the real GO, so the logic is tested without the database.
LOOKUP = ViralLookup(
    cellular_only=lambda t: t in {CYTOPLASM, NUCLEUS, CELLULAR_ONLY_NO_HOST_TERM},
    host_counterpart={CYTOPLASM: HOST_CYTOPLASM, NUCLEUS: HOST_NUCLEUS}.get,
)


def row(term_id: str, action: str, **extra: Any) -> Dict[str, Any]:
    """A minimal existing-annotation row."""
    review = {"action": action, **extra.pop("review", {})}
    return {"term": {"id": term_id}, "evidence_type": "IDA", "review": review, **extra}


def findings(data: Dict[str, Any], domain: str = "Viruses") -> list:
    return list(find_viral_host_findings(data, domain, LOOKUP))


@pytest.mark.parametrize("action", ["ACCEPT", "KEEP_AS_NON_CORE", "NEW", "TOO_GENERAL"])
def test_kept_or_proposed_rows_are_flagged(action):
    (finding,) = findings({"existing_annotations": [row(CYTOPLASM, action)]})
    assert (finding.where, finding.counterpart) == ("ROW", HOST_CYTOPLASM)


@pytest.mark.parametrize("action", ["REMOVE", "MARK_AS_OVER_ANNOTATED", "UNDECIDED"])
def test_rejected_rows_are_not_flagged(action):
    assert findings({"existing_annotations": [row(CYTOPLASM, action)]}) == []


def test_modify_to_the_host_term_is_the_fix():
    """The row's own term is cellular-only, but its MODIFY already lands on the host term."""
    data = {
        "existing_annotations": [
            row(
                CYTOPLASM,
                "MODIFY",
                review={"proposed_replacement_terms": [{"id": HOST_CYTOPLASM}]},
            )
        ]
    }
    assert findings(data) == []


def test_a_cellular_only_replacement_is_flagged():
    data = {
        "existing_annotations": [
            row(
                HOST_NUCLEUS,
                "MODIFY",
                review={"proposed_replacement_terms": [{"id": NUCLEUS}]},
            )
        ]
    }
    (finding,) = findings(data)
    assert finding.where == "REPLACEMENT"
    assert finding.counterpart == HOST_NUCLEUS


def test_not_rows_core_locations_and_isoform_terms():
    data = {
        "existing_annotations": [row(CYTOPLASM, "ACCEPT", negated=True)],
        "core_functions": [{"locations": [{"id": NUCLEUS}, {"id": VIRION_MEMBRANE}]}],
        "functional_isoforms": [{"isoform_specific_terms": [{"id": CYTOPLASM}]}],
    }
    assert [(f.where, f.path) for f in findings(data)] == [
        ("CORE_LOCATION", "core_functions[0].locations[0]"),
        ("ISOFORM_TERM", "functional_isoforms[0].isoform_specific_terms[0]"),
    ]


@pytest.mark.parametrize("domain", ["Eukaryota", "Bacteria", "Archaea", None])
def test_only_viral_entries_are_checked(domain):
    assert findings({"existing_annotations": [row(CYTOPLASM, "ACCEPT")]}, domain) == []


def write_review(folder: Path, oc_line: str) -> Path:
    """A gene folder holding a review path and a UniProt record with *oc_line*."""
    folder.mkdir(parents=True)
    (folder / "X-uniprot.txt").write_text(
        f"ID   X_VIRUS\n{oc_line}\nOX   NCBI_TaxID=1;\n"
    )
    return folder / "X-ai-review.yaml"


def test_validator_warns_and_names_the_host_term(tmp_path):
    review = write_review(tmp_path / "V", "OC   Viruses; Riboviria; Orthornavirae;")
    data = {
        "existing_annotations": [
            row(CYTOPLASM, "ACCEPT"),
            row(CYTOPLASM, "NEW"),
            row(CELLULAR_ONLY_NO_HOST_TERM, "ACCEPT"),
        ]
    }
    report = ValidationReport(file_path=review, is_valid=True)
    check_viral_host_terms(data, report, review, LOOKUP)
    kept, proposed, no_host = [i for i in report.issues if i.check_type == CHECK_TYPE]
    assert HOST_CYTOPLASM in kept.message
    # A GOA row is corrected by MODIFY; a reviewer's own NEW row just uses the term.
    assert f"MODIFY to {HOST_CYTOPLASM}" in kept.suggestion
    assert proposed.suggestion.startswith(f"Use {HOST_CYTOPLASM} instead")
    assert "GO:0018995" in no_host.message
    assert report.is_valid


def test_validator_is_silent_without_the_ontology(tmp_path):
    review = write_review(tmp_path / "W", "OC   Viruses; Riboviria;")
    report = ValidationReport(file_path=review, is_valid=True)
    check_viral_host_terms(
        {"existing_annotations": [row(CYTOPLASM, "NEW")]}, report, review, None
    )
    assert not [i for i in report.issues if i.check_type == CHECK_TYPE]


def never_built() -> ViralLookup:
    """A lookup factory that fails the test if the check builds it."""
    raise AssertionError("the GO lookup was built for a non-viral review")


@pytest.mark.parametrize("oc_line", ["OC   Eukaryota; Metazoa;", "OC   Bacteria;"])
def test_the_go_lookup_is_built_only_for_viral_reviews(tmp_path, oc_line):
    """Every `just validate` passes the factory; only a viral review should pay for it."""
    review = write_review(tmp_path / "N", oc_line)
    report = ValidationReport(file_path=review, is_valid=True)
    data = {"existing_annotations": [row(CYTOPLASM, "ACCEPT")]}
    check_viral_host_terms(data, report, review, never_built)
    assert not [i for i in report.issues if i.check_type == CHECK_TYPE]


def test_a_viral_review_builds_the_lookup_from_the_factory(tmp_path):
    review = write_review(tmp_path / "F", "OC   Viruses; Riboviria;")
    report = ValidationReport(file_path=review, is_valid=True)
    check_viral_host_terms(
        {"existing_annotations": [row(CYTOPLASM, "NEW")]},
        report,
        review,
        lambda: LOOKUP,
    )
    (issue,) = [i for i in report.issues if i.check_type == CHECK_TYPE]
    assert HOST_CYTOPLASM in issue.message


@pytest.mark.parametrize(
    "lookup",
    [
        # GO stopped restricting cytoplasm: every viral row would silently pass.
        ViralLookup(lambda t: False, {CYTOPLASM: HOST_CYTOPLASM}.get),
        # The host-cell counterparts stopped resolving.
        ViralLookup(lambda t: t == CYTOPLASM, lambda t: None),
    ],
)
def test_a_lookup_that_has_lost_the_axiom_fails_loudly(lookup):
    """A broken GO snapshot must not turn the check into a silent no-op."""
    with pytest.raises(RuntimeError, match="GO:0005737"):
        verify_lookup(lookup)


def test_a_sound_lookup_passes_verification():
    assert verify_lookup(LOOKUP) is LOOKUP


@pytest.mark.integration
def test_real_go_restricts_intracellular_terms_and_names_host_counterparts():
    """The GO facts the rule rests on, read from the local GO snapshot."""
    from ai_gene_review.validation.viral_host_terms import go_viral_lookup

    lookup = go_viral_lookup()
    assert lookup.cellular_only(CYTOPLASM)
    assert lookup.cellular_only(NUCLEUS)
    assert not lookup.cellular_only(HOST_CYTOPLASM)
    assert not lookup.cellular_only(VIRION_MEMBRANE)
    assert lookup.host_counterpart(CYTOPLASM) == HOST_CYTOPLASM
    assert lookup.host_counterpart(NUCLEUS) == HOST_NUCLEUS
