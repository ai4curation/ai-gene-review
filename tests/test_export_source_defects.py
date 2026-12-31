"""Tests for the source-defect exporter (upstream reporting of source-record errors)."""

import csv
import json
from pathlib import Path

import pytest

from ai_gene_review.tools.export_source_defects import _describe_change, COLUMNS, collect, render_report, write_outputs

GENE_REVIEW = """
id: P42760
gene_symbol: GSTF6
existing_annotations:
- term:
    id: GO:2001147
    label: camalexin binding
  evidence_type: IDA
  original_reference_id: PMID:21631432
  qualifier: enables
  review:
    summary: s
    action: UNDECIDED
    source_defects:
    - defect_type: WRONG_GENE_PRODUCT
      resource: TAIR
      asserted_value: UniProtKB:P42760
      corrected_value: UniProtKB:Q9SLM6
      corrected_label: GSTF3
      cause: LEGACY_ALIAS
      confidence: PROBABLE
      explanation: Legacy alias mapped to the wrong locus.
      supported_by:
      - reference_id: PMID:21631432
        supporting_text: GSTF2 and GSTF3
- term:
    id: GO:0005737
    label: cytoplasm
  evidence_type: IDA
  original_reference_id: PMID:1
  review:
    summary: s
    action: ACCEPT
"""

GOCAM_REVIEW = """
id: gomodel:1
activity_reviews:
- activity_id: gomodel:1/2
  gene_product: AGI_LocusCode:AT2G45160
  molecular_function: GO:0043995
  source_defects:
  - defect_type: WRONG_GENE_PRODUCT
    resource: GO_CAM
    asserted_value: AGI_LocusCode:AT2G45160
    corrected_value: AGI_LocusCode:AT5G64610
    confidence: CONFIRMED
    explanation: Symbol collision.
    report_status: FIXED
  - defect_type: WRONG_GENE_PRODUCT
    resource: GO_CAM
    slot: has_input
    requested_change: DELETE_VALUE
    asserted_value: AGI_LocusCode:AT2G45160
    confidence: CONFIRMED
    explanation: Drop the input.
"""


@pytest.fixture
def repo(tmp_path: Path) -> Path:
    gene = tmp_path / "genes" / "ARATH" / "GSTF6"
    gene.mkdir(parents=True)
    (gene / "GSTF6-ai-review.yaml").write_text(GENE_REVIEW, encoding="utf-8")
    other = tmp_path / "genes" / "ARATH" / "NONE"
    other.mkdir(parents=True)
    (other / "NONE-ai-review.yaml").write_text("id: X\n", encoding="utf-8")
    model = tmp_path / "gocams" / "1"
    model.mkdir(parents=True)
    (model / "1-review.yaml").write_text(GOCAM_REVIEW, encoding="utf-8")
    return tmp_path


def test_collect_reads_gene_and_gocam_defects(repo: Path) -> None:
    rows = collect(repo)
    assert [r["resource"] for r in rows] == ["GO_CAM", "GO_CAM", "TAIR"]
    gocam, _, tair = rows
    assert gocam["record"] == "gomodel:1/2"
    assert gocam["subject_id"] == "AGI_LocusCode:AT2G45160"
    assert tair["subject_id"] == "UniProtKB:P42760"
    assert tair["term_id"] == "GO:2001147"
    assert tair["original_reference_id"] == "PMID:21631432"
    assert tair["report_status"] == "NOT_REPORTED"


def test_report_omits_fixed_defects(repo: Path) -> None:
    rows = collect(repo)
    gocam_md = render_report("GO_CAM", [r for r in rows if r["resource"] == "GO_CAM"])
    assert "1 open defect(s)" in gocam_md
    assert "remove AGI_LocusCode:AT2G45160 from has_input" in gocam_md
    assert "**Subject:** AGI_LocusCode:AT2G45160" in gocam_md
    tair_md = render_report("TAIR", [r for r in rows if r["resource"] == "TAIR"])
    assert "UniProtKB:P42760 → UniProtKB:Q9SLM6 (GSTF3)" in tair_md
    assert "> GSTF2 and GSTF3" in tair_md


def test_write_outputs_writes_tsv_and_one_report_per_resource(repo: Path) -> None:
    tsv = repo / "out" / "d.tsv"
    report_dir = repo / "out" / "reports"
    write_outputs(repo, tsv, report_dir)
    with tsv.open(encoding="utf-8") as fh:
        assert len(list(csv.DictReader(fh, delimiter="\t"))) == 3
    assert sorted(p.name for p in report_dir.iterdir()) == ["GO_CAM.md", "TAIR.md"]


@pytest.mark.parametrize(
    "change,corrected,expected",
    [
        ("", "", "A:1 (no replacement value; see explanation)"),
        ("", "A:2", "A:1 → A:2"),
        ("REPOINT", "A:2", "A:1 → A:2"),
        ("DELETE_ROW", "", "delete the record asserting A:1"),
        ("CHECK", "", "check A:1 (alternatives in the explanation)"),
    ],
)
def test_change_line(change: str, corrected: str, expected: str) -> None:
    rows = [{**{c: "" for c in COLUMNS}, "resource": "TAIR", "report_status": "NOT_REPORTED",
             "defect_type": "OTHER", "confidence": "SUSPECTED", "asserted_value": "A:1",
             "corrected_value": corrected, "requested_change": change, "supported_by": "[]"}]
    assert f"**Change:** {expected}" in render_report("TAIR", rows)


@pytest.mark.parametrize(
    "evidence",
    [
        {"reference_id": "PMID:1"},
        {"reference_id": "PMID:1", "supporting_text": None},
        {"reference_id": "PMID:1", "supporting_text": ""},
        {"reference_id": "PMID:1", "supporting_text": " \n\t "},
    ],
)
def test_reference_only_evidence_is_not_rendered_as_a_quote(evidence: dict) -> None:
    row = {**{c: "" for c in COLUMNS}, "supported_by": json.dumps([evidence])}
    before = row.copy()
    rendered = render_report("TAIR", [row])
    assert rendered.endswith("\n- **Evidence reference:** PMID:1\n")
    assert not any(line.startswith(">") for line in rendered.splitlines())
    assert row == before


def test_mixed_evidence_preserves_reference_order_and_quoted_format() -> None:
    # Synthetic text tests formatting only; it is not a publication excerpt.
    evidence = [
        {"reference_id": "PMID:1"},
        {"reference_id": "PMID:2", "supporting_text": "  example\nquoted\ttext  "},
        {"reference_id": "https://example.org/evidence"},
    ]
    row = {**{c: "" for c in COLUMNS}, "supported_by": json.dumps(evidence)}
    rendered = render_report("TAIR", [row])
    assert rendered.endswith(
        "\n- **Evidence reference:** PMID:1\n"
        "\n> example quoted text\n> — PMID:2\n"
        "\n- **Evidence reference:** https://example.org/evidence\n"
    )
    assert json.loads(row["supported_by"]) == evidence


def test_reference_only_export_preserves_tsv_evidence_and_source(repo: Path) -> None:
    source = repo / "genes" / "ARATH" / "GSTF6" / "GSTF6-ai-review.yaml"
    source.write_text(GENE_REVIEW.replace("        supporting_text: GSTF2 and GSTF3\n", ""), encoding="utf-8")
    before = source.read_bytes()
    tsv = repo / "reference-only.tsv"
    report_dir = repo / "reference-only-reports"
    rows = write_outputs(repo, tsv, report_dir)
    with tsv.open(encoding="utf-8") as stream:
        saved_rows = list(csv.DictReader(stream, delimiter="\t"))
    assert saved_rows == rows
    tair = next(row for row in saved_rows if row["resource"] == "TAIR")
    assert json.loads(tair["supported_by"]) == [{"reference_id": "PMID:21631432"}]
    report = (report_dir / "TAIR.md").read_text(encoding="utf-8")
    assert "- **Evidence reference:** PMID:21631432" in report
    assert not any(line.startswith(">") for line in report.splitlines())
    assert source.read_bytes() == before


ISOFORM_REVIEW = """
id: Q96PV0
gene_symbol: SYNGAP1
functional_isoforms:
- id: SYNGAP1_ALPHA1
  name: SynGAP-alpha1
  type: SPLICE_CLASS
  description: d
  source_defects:
  - defect_type: MISSING_ISOFORM
    resource: UNIPROT
    record: UniProtKB:Q96PV0
    requested_change: ADD
    asserted_value: UniProtKB:Q96PV0
    corrected_value: RefSeq:NP_001123538.1
    confidence: CONFIRMED
    explanation: The alpha1 C-terminus is not among the entry's isoforms.
"""


def test_collect_reads_functional_isoform_defects(tmp_path: Path) -> None:
    """A defect in UniProt's isoform list is exported against the functional isoform."""
    gene = tmp_path / "genes" / "human" / "SYNGAP1"
    gene.mkdir(parents=True)
    (gene / "SYNGAP1-ai-review.yaml").write_text(ISOFORM_REVIEW, encoding="utf-8")
    (row,) = collect(tmp_path)
    assert row["resource"] == "UNIPROT"
    assert row["defect_type"] == "MISSING_ISOFORM"
    assert row["requested_change"] == "ADD"
    assert row["subject_id"] == "UniProtKB:Q96PV0"
    assert row["term_id"] == "SYNGAP1_ALPHA1"
    assert row["record"] == "UniProtKB:Q96PV0"
    assert row["corrected_value"] == "RefSeq:NP_001123538.1"
    assert "add RefSeq:NP_001123538.1 to UniProtKB:Q96PV0" in render_report("UNIPROT", [row])


REFERENCE_DEFECT_REVIEW = """
id: G5EDF7
gene_symbol: lgg-2
references:
- id: file:worm/lgg-2/lgg-2-deep-research-wormbase.md
  title: WormBase gene description for lgg-2 (worm)
  reference_review:
    relevance: MEDIUM
    correctness: DISPUTED
    source_defects:
    - defect_type: OUTDATED_STATEMENT
      resource: WORMBASE
      record: WB:WBGene00002981
      slot: MOD_provided_gene_description
      requested_change: CHECK
      asserted_value: LGG-2 has no obvious function in RNAi assays
      confidence: CONFIRMED
      explanation: The description says LGG-2 has no obvious function in RNAi assays.
"""


def test_collect_reads_reference_review_defects(tmp_path: Path) -> None:
    """A defect in a cited source's free text is exported against that reference."""
    gene = tmp_path / "genes" / "worm" / "lgg-2"
    gene.mkdir(parents=True)
    (gene / "lgg-2-ai-review.yaml").write_text(REFERENCE_DEFECT_REVIEW, encoding="utf-8")
    (row,) = collect(tmp_path)
    assert row["resource"] == "WORMBASE"
    assert row["defect_type"] == "OUTDATED_STATEMENT"
    assert row["slot"] == "MOD_provided_gene_description"
    assert row["subject_id"] == "UniProtKB:G5EDF7"
    assert row["original_reference_id"] == "file:worm/lgg-2/lgg-2-deep-research-wormbase.md"
    assert row["record"] == "WB:WBGene00002981"
    assert row["asserted_value"] == "LGG-2 has no obvious function in RNAi assays"
    report = render_report("WORMBASE", [row])
    assert 'revise "LGG-2 has no obvious function in RNAi assays" in MOD_provided_gene_description' in report


RULE_REVIEW_DEFECT = """
id: ARBA00089174
source_defects:
- defect_type: WRONG_REFERENCE
  resource: MGI
  record: UniProtKB:Q704Y3 GO:0002024 IMP PMID:12161756
  slot: reference
  requested_change: CHECK
  asserted_value: PMID:12161756
  corrected_value: PMID:18503767
  confidence: PROBABLE
  explanation: The cited paper is on bladder function.
"""


def test_collect_reads_rule_review_defects(tmp_path: Path) -> None:
    """A defect in an annotation row that a rule review cites is exported for its resource."""
    rule = tmp_path / "rules" / "arba" / "ARBA00089174"
    rule.mkdir(parents=True)
    (rule / "ARBA00089174-review.yaml").write_text(RULE_REVIEW_DEFECT, encoding="utf-8")
    (row,) = collect(tmp_path)
    assert row["resource"] == "MGI"
    assert row["record"] == "UniProtKB:Q704Y3 GO:0002024 IMP PMID:12161756"
    assert row["requested_change"] == "CHECK"
    assert row["source_path"] == "rules/arba/ARBA00089174/ARBA00089174-review.yaml"
    assert "check PMID:12161756" in render_report("MGI", [row])


def test_missing_statement_add_renders_without_corrected_value() -> None:
    """An ADD for missing free text has no corrected value; the explanation carries it."""
    row = {"asserted_value": "WB:WBGene1", "corrected_value": "", "corrected_label": "",
           "slot": "MOD_provided_gene_description", "requested_change": "ADD",
           "defect_type": "MISSING_STATEMENT"}
    assert _describe_change(row) == (
        "add the content described in the explanation to WB:WBGene1 (MOD_provided_gene_description)"
    )


# --- docs/source_defects.md must list the enum values the schema defines -------
#
# docs/source_defects.md tabulates the permissible values of SourceDefectTypeEnum
# and SourceDefectCauseEnum. Those rows were generated from the schema, but
# "generated once" is not "cannot drift": before this test the defect_type row
# had silently fallen three values behind (WRONG_STATEMENT, OUTDATED_STATEMENT,
# MISSING_STATEMENT). This asserts the invariant instead of claiming it.

SCHEMA_PATH = Path(__file__).resolve().parents[1] / "src/ai_gene_review/schema/gene_review.yaml"
DOCS_PATH = Path(__file__).resolve().parents[1] / "docs/source_defects.md"


def _schema_enum_values(enum_name: str) -> list[str]:
    import yaml

    schema = yaml.safe_load(SCHEMA_PATH.read_text(encoding="utf-8"))
    return list(schema["enums"][enum_name]["permissible_values"])


def _docs_table_row(field: str) -> str:
    for line in DOCS_PATH.read_text(encoding="utf-8").splitlines():
        if line.startswith(f"| `{field}` |"):
            return line
    raise AssertionError(f"no table row for `{field}` in {DOCS_PATH.name}")


@pytest.mark.parametrize(
    ("field", "enum_name"),
    [
        ("defect_type", "SourceDefectTypeEnum"),
        ("cause", "SourceDefectCauseEnum"),
    ],
)
def test_docs_table_lists_every_schema_enum_value(field: str, enum_name: str) -> None:
    """Every permissible value appears in the docs row for that field."""
    row = _docs_table_row(field)
    missing = [v for v in _schema_enum_values(enum_name) if f"`{v}`" not in row]
    assert not missing, (
        f"docs/source_defects.md `{field}` row is missing {missing}; "
        f"regenerate it from {enum_name} rather than editing it by hand"
    )


def test_docs_table_invents_no_enum_values() -> None:
    """The docs rows name no value the schema does not define."""
    import re

    for field, enum_name in [
        ("defect_type", "SourceDefectTypeEnum"),
        ("cause", "SourceDefectCauseEnum"),
    ]:
        row = _docs_table_row(field)
        quoted = set(re.findall(r"`([A-Z][A-Z_]+)`", row))
        unknown = quoted - set(_schema_enum_values(enum_name))
        assert not unknown, f"docs `{field}` row names non-schema values {sorted(unknown)}"


def test_source_resource_enum_has_the_pipeline_values_reports_route_on() -> None:
    """The resources that the largest defect groups name are nameable.

    export_source_defects keys one report per `resource` string, so a resource
    with no enum value gets no report. InterPro and PANTHER are pipelines whose
    defects affect every protein inheriting a mapping, which is why they are
    distinct from the MOD values and from GO_CENTRAL.
    """
    values = set(_schema_enum_values("SourceResourceEnum"))
    for expected in ("INTERPRO", "PANTHER", "COMPLEX_PORTAL", "GOC"):
        assert expected in values, f"SourceResourceEnum lost {expected}"
    assert "GO_CENTRAL" in values, "PANTHER must not have replaced GO_CENTRAL"


def test_source_resource_enum_covers_non_goa_resources() -> None:
    """Two resources assign no GOA rows, and their defects still need a home.

    AFFINAGE is an Affinage gene record (an LLM synthesis cached as
    GENE-deep-research-affinage.md); PROSITE is a pattern or ProRule whose
    scope is too broad. Both were added in batch 3 because 23 defects had
    been parked on OTHER for want of a value. PROSITE in particular must not
    collapse into UNIPROT (which only applies the rule) or INTERPRO (whose
    InterPro2GO mappings are a different mechanism).
    """
    values = set(_schema_enum_values("SourceResourceEnum"))
    for expected in ("AFFINAGE", "PROSITE"):
        assert expected in values, f"SourceResourceEnum lost {expected}"
    for distinct in ("UNIPROT", "INTERPRO"):
        assert distinct in values


def test_source_resource_enum_keeps_ucl_groups_separate() -> None:
    """Three UCL curation groups, three values.

    ARUK_UCL already groups ARUK-UCL with BHF-UCL, but HGNC-UCL and
    ParkinsonsUK-UCL are separate teams: a correction request has to reach
    whoever made the row, so merging them would misroute it.
    """
    values = set(_schema_enum_values("SourceResourceEnum"))
    for expected in ("ARUK_UCL", "HGNC_UCL", "PARKINSONSUK_UCL"):
        assert expected in values, f"SourceResourceEnum lost {expected}"


def test_source_resource_enum_names_syngo() -> None:
    """SynGO is a curation group in its own right, not a pipeline.

    Its curated rows are filed as SYNGO; PAINT IBAs propagated from SynGO
    seeds are GO_CENTRAL. Both values must exist so each report reaches the
    group that can fix it.
    """
    values = set(_schema_enum_values("SourceResourceEnum"))
    assert "SYNGO" in values, "SourceResourceEnum lost SYNGO"
    assert "GO_CENTRAL" in values


DONOR_ROUTED_REVIEW = """
id: Q9UJF2
gene_symbol: ALPLX
taxon:
  id: NCBITaxon:9606
  label: Homo sapiens
description: Test entry for a donor-routed annotation defect.
existing_annotations:
- term:
    id: GO:0140928
    label: inhibition of non-templated nucleotide addition
  evidence_type: ISO
  original_reference_id: PMID:21631432
  review:
    summary: Transferred from a mouse row that does not hold.
    action: REMOVE
    source_defects:
    - defect_type: WRONG_TERM
      resource: MGI
      record: MGI:MGI:87983
      requested_change: DELETE_ROW
      asserted_value: GO:0140928
      confidence: PROBABLE
      explanation: The mouse donor row should be deleted; this transfer follows.
"""


def test_annotation_defect_can_name_a_donor_record(tmp_path: Path) -> None:
    """An annotation defect may name a record other than its enclosing row.

    This is the propagated-donor shape documented in docs/source_defects.md: the
    defect sits on the recipient's annotation but is filed against the donor's
    holder, so `record` carries the donor and `requested_change` describes what
    should happen to *that* record.
    """
    gene = tmp_path / "genes" / "human" / "ALPLX"
    gene.mkdir(parents=True)
    (gene / "ALPLX-ai-review.yaml").write_text(DONOR_ROUTED_REVIEW, encoding="utf-8")

    rows = collect(tmp_path)
    assert len(rows) == 1
    (row,) = rows
    assert row["resource"] == "MGI"
    assert row["record"] == "MGI:MGI:87983"
    # The enclosing row is still identified, so a reader can see both the donor
    # that should be fixed and the recipient that inherited the problem.
    assert row["subject_id"] == "UniProtKB:Q9UJF2"
    assert row["term_id"] == "GO:0140928"

    md = render_report("MGI", rows)
    assert "- **Record:** MGI:MGI:87983" in md
    assert "- **Subject:** UniProtKB:Q9UJF2" in md
    assert "delete the record asserting GO:0140928" in md


@pytest.mark.parametrize(
    "corrected,label,expected",
    [
        ("New text.", "", 'revise "Old text." in CC:FUNCTION → "New text."'),
        ("GO:2", "right term", 'revise "Old text." in CC:FUNCTION → "GO:2" (right term)'),
        ("", "", 'revise "Old text." in CC:FUNCTION (see explanation)'),
    ],
)
def test_statement_check_shows_replacement_text(
    corrected: str, label: str, expected: str
) -> None:
    """A statement CHECK shows the proposed text, or defers to the explanation."""
    row = {"asserted_value": "Old text.", "corrected_value": corrected,
           "corrected_label": label, "slot": "CC:FUNCTION", "requested_change": "CHECK",
           "defect_type": "WRONG_STATEMENT"}
    assert _describe_change(row) == expected


@pytest.mark.parametrize("record,shown", [("UniProtKB:P1", False), ("MGI:MGI:1", True)])
def test_subject_line_is_omitted_when_it_repeats_the_record(record: str, shown: bool) -> None:
    row = {**{c: "" for c in COLUMNS}, "record": record, "subject_id": "UniProtKB:P1",
           "supported_by": "[]"}
    md = render_report("UNIPROT", [row])
    assert f"- **Record:** {record}" in md
    assert ("- **Subject:** UniProtKB:P1" in md) is shown
