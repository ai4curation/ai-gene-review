"""Tests for checks on what kind of UniProt statement a supporting_text quotes.

Run against frozen copies of real UniProt flat files: P. putida serA (an
unreviewed entry whose name, function, pathway and keywords are ARBA-assigned),
M. extorquens serA (GO cross-references from ARBA and InterPro), P. putida gyrA
(function from a curated HAMAP rule, which is not flagged), mouse Abi2 (curated by-similarity and
experimental text), human TP53 (experimentally supported comments and
features), human APOC4 and AURKB (feature and reaction quotes), P. putida benC
([2Fe-2S] cofactor notation), A. thaliana FBL22 (protein existence "Predicted")
and human STK36 (a quote fragment whose only word also appears on the PE line).
"""

from pathlib import Path

import pytest
import yaml

from ai_gene_review.validation import ValidationSeverity, validate_gene_review
from ai_gene_review.validation.validation_report import ValidationReport
from ai_gene_review.validation.uniprot_quote_source import (
    UNVETTED_CHECK,
    _part_variants,
    EXISTENCE_CHECK,
    classify_quote,
    cross_reference_check,
    DR_FAMILY_CHECK,
    DR_GO_CHECK,
    FIELD_CHECK,
    LABEL_ONLY_CHECK,
    label_only_support_findings,
    locate_quote,
    parse_uniprot_statements,
    quote_source_findings,
    validate_uniprot_quote_sources,
)
from tests.frozen_repo import FROZEN_REPO

pytestmark = pytest.mark.usefixtures("frozen_local_sources")

SERA_PSEPK = "file:PSEPK/serA/serA-uniprot.txt"
SERA_METEA = "file:METEA/serA/serA-uniprot.txt"
TP53 = "file:human/TP53/TP53-uniprot.txt"
GYRA = "file:PSEPK/gyrA/gyrA-uniprot.txt"
ABI2 = "file:mouse/Abi2/Abi2-uniprot.txt"
TOLL9 = "file:ANOGA/TOLL9/TOLL9-uniprot.txt"
ACRIF3 = "file:9CAUD/acrIF3/acrIF3-uniprot.txt"
APOC4 = "file:human/APOC4/APOC4-uniprot.txt"
AURKB = "file:human/AURKB/AURKB-uniprot.txt"
BENC = "file:PSEPK/benC/benC-uniprot.txt"
FBL22 = "file:ARATH/FBL22/FBL22-uniprot.txt"
STK36 = "file:human/STK36/STK36-uniprot.txt"


def _path(reference_id: str) -> Path:
    return FROZEN_REPO / "genes" / reference_id.split(":", 1)[1]


@pytest.mark.parametrize(
    "reference_id,quote,field,topic,unvetted,sources",
    [
        (SERA_PSEPK, "RecName: Full=D-3-phosphoglycerate dehydrogenase", "DE", "", True, {"ARBA"}),
        (SERA_PSEPK, "Amino-acid biosynthesis; L-serine biosynthesis; L-serine from", "CC", "PATHWAY", True, {"ARBA"}),
        (SERA_PSEPK, "the first step of the phosphorylated L- serine biosynthesis pathway", "CC", "FUNCTION", True, {"ARBA"}),
        (SERA_METEA, "GO:0009070; P:serine family amino acid biosynthetic process", "DR", "GO", True, {"ARBA", "electronic GO"}),
        # imported from the submitter's record
        (SERA_METEA, "Reference proteome", "KW", "", True, {"imported"}),
        # ARBA plus a curated UniRule (RuleBase) source: supported
        (SERA_METEA, "Oxidoreductase {ECO:0000256|ARBA:ARBA00023002,", "KW", "", False, set()),
        # a HAMAP rule: curated family-based function, supported
        (GYRA, "A type II topoisomerase that negatively supercoils closed", "CC", "FUNCTION", False, set()),
        # curated: by similarity plus experimental
        (ABI2, "required for nascent adherens junction assembly in epithelial cells", "CC", "FUNCTION", False, set()),
        # curated text in a reviewed entry
        (TP53, "Multifunctional transcription factor that induces cell cycle", "CC", "FUNCTION", False, set()),
    ],
)
def test_locate_quote_finds_field_and_evidence(reference_id, quote, field, topic, unvetted, sources):
    statements = locate_quote(quote, _path(reference_id))
    assert statements, f"quote not located: {quote}"
    assert {s.field for s in statements} == {field}
    assert {s.topic for s in statements} == {topic}
    assert all(s.is_unvetted for s in statements) is unvetted
    if unvetted:
        assert {label for s in statements for label in s.unvetted_sources} == sources


def test_arba_only_family_note_is_an_unvetted_prediction():
    """A "Belongs to" note is classification evidence unless ARBA alone asserts it."""
    unvetted, restating, _, statements = classify_quote(
        "Belongs to the Toll-like receptor family.", _path(TOLL9))
    assert [(s.field, s.topic) for s in statements] == [("CC", "SIMILARITY")]
    assert unvetted and not restating


def test_machine_generated_name_is_an_unvetted_prediction():
    """A ProtNLM name (ECO:0008006) is a model's guess, not evidence."""
    unvetted, restating, _, statements = classify_quote("RecName: Full=Phage protein", _path(ACRIF3))
    assert [s.field for s in statements] == ["DE"]
    assert unvetted and restating
    assert statements[0].unvetted_sources == ("machine-generated name",)


@pytest.mark.parametrize("reference_id,topic,tool", [
    (TOLL9, "TRANSMEM", "SAM:Phobius"),
    (ABI2, "REGION", "SAM:MobiDB-lite"),
])
def test_sequence_analysis_features_are_evidence(reference_id, topic, tool):
    """Phobius, SignalP, MobiDB-lite and Coils features are valid computational evidence."""
    features = [s for s in parse_uniprot_statements(_path(reference_id).read_text())
                if s.field == "FT" and s.topic == topic and s.evidence
                and all(tool in e for e in s.evidence)]
    assert features
    assert not any(s.is_unvetted for s in features)


def test_family_membership_is_not_flagged():
    """Family cross-references and "Belongs to" notes are classification evidence."""
    for quote in ["NCBIfam; NF008759; PRK11790.1; 1.", "InterPro; IPR006139; D-isomer_2_OHA_DH_cat_dom."]:
        unvetted, restating, _, _ = classify_quote(quote, _path(SERA_PSEPK))
        assert (unvetted, restating) == (False, False), quote


def test_ambiguous_quote_is_flagged_only_if_every_occurrence_is():
    """'NAD' is a keyword here, but also appears in a reaction comment (not a
    label) and in family cross-references with no evidence tag (not unvetted)."""
    unvetted, restating, _, _ = classify_quote("NAD", _path(SERA_METEA))
    assert not unvetted
    assert not restating

    assert locate_quote("text that is not in the record at all", _path(TP53)) == []


@pytest.mark.parametrize("quote,expected", [
    # the EC number is also in the CATALYTIC ACTIVITY comments, where it says no more
    ("EC=1.1.1.95", [FIELD_CHECK]),
    ("EC=1.1.1.95;", [FIELD_CHECK]),
    ("1.1.1.95", [FIELD_CHECK]),
    ("RecName: Full=D-3-phosphoglycerate dehydrogenase ... EC=1.1.1.95", [FIELD_CHECK]),
    # the reaction with that EC number is a curated statement, not a name
    ("Reaction=(2R)-3-phosphoglycerate + NAD(+) = 3-phosphooxypyruvate + NADH + H(+)", []),
    # words from a name that are not the whole name are judged by where they occur
    ("dehydrogenase", []),
])
def test_name_or_ec_number_is_a_label_wherever_else_it_occurs(quote, expected):
    found = quote_source_findings(_review([{"reference_id": SERA_METEA, "supporting_text": quote}]))
    assert [f.check_type for f in found if f.check_type == FIELD_CHECK] == expected


def test_ec_number_also_in_a_comment_does_not_support_a_claim_alone():
    ec = {"reference_id": SERA_METEA, "supporting_text": "EC=1.1.1.95"}
    assert _label_only(_review([ec])) == ["core_functions[0].supported_by"]
    assert _label_only(_review([ec, PAPER])) == []


def test_feature_evidence_is_read_from_evidence_qualifier():
    statements = parse_uniprot_statements(_path(TP53).read_text())
    dna_bind = [s for s in statements if s.field == "FT" and s.topic == "DNA_BIND"]
    assert dna_bind
    assert any("ECO:0000269" in e for e in dna_bind[0].evidence)


def _review(supported_by: list) -> dict:
    return {
        "id": "Q00000",
        "gene_symbol": "TEST",
        "taxon": {"id": "NCBITaxon:9606", "label": "Homo sapiens"},
        "description": "Test gene.",
        "references": [],
        "core_functions": [{"description": "x", "supported_by": supported_by}],
    }


def test_findings_flag_unvetted_and_restating_fields():
    data = _review([
        {"reference_id": SERA_PSEPK, "supporting_text": "RecName: Full=D-3-phosphoglycerate dehydrogenase"},
        {"reference_id": SERA_PSEPK, "supporting_text": "Amino-acid biosynthesis; L-serine biosynthesis; L-serine from"},
        {"reference_id": TP53, "supporting_text": "Multifunctional transcription factor that induces cell cycle"},
        {"reference_id": "PMID:1", "supporting_text": "not a UniProt quote"},
    ])
    found = quote_source_findings(data)
    by_check = {}
    for f in found:
        by_check.setdefault(f.check_type, []).append(f.path)
    assert sorted(by_check) == sorted([UNVETTED_CHECK, FIELD_CHECK])
    assert by_check[UNVETTED_CHECK] == [
        "core_functions[0].supported_by[0].supporting_text",
        "core_functions[0].supported_by[1].supporting_text",
    ]
    assert by_check[FIELD_CHECK] == ["core_functions[0].supported_by[0].supporting_text"]


def test_validation_reports_both_checks_as_warnings(tmp_path):
    data = _review([
        {"reference_id": SERA_PSEPK, "supporting_text": "RecName: Full=D-3-phosphoglycerate dehydrogenase"},
    ])
    path = tmp_path / "TEST-ai-review.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = validate_gene_review(path, check_best_practices=True, check_goa=False, check_supporting_text=False)
    issues = [i for i in report.issues if i.check_type in (UNVETTED_CHECK, FIELD_CHECK)]
    assert sorted(i.check_type for i in issues) == sorted([UNVETTED_CHECK, FIELD_CHECK])
    assert all(i.severity == ValidationSeverity.WARNING.value for i in issues)


def test_snapshot_flatfile_quotes_keep_provenance_checks(tmp_path):
    source = tmp_path / 'genes/X/g/g-record-evidence.yaml'
    source.parent.mkdir(parents=True)
    source.write_text(yaml.safe_dump({
        'unisave_records': [{'record_text': (
            'DE   RecName: Full=Predicted kinase;\n'
            'CC   -!- FUNCTION: Binds unusual lipids. {ECO:0000256|ARBA:ARBA1}.\n'
            'CC   -!- ACTIVITY: Hydrolyzes ATP. {ECO:0000269|PubMed:1}.\n'
        )}],
        'observations': {'computed_note': 'Metadata is not a protein statement'},
    }))
    reference = 'file:X/g/g-record-evidence.yaml'
    data = _review([{'reference_id': reference, 'supporting_text': quote} for quote in [
        'RecName: Full=Predicted kinase', 'Binds unusual lipids', 'Hydrolyzes ATP',
        'Metadata is not a protein statement',
    ]])
    found = quote_source_findings(data, project_root=tmp_path)
    assert {(f.path, f.check_type) for f in found} == {
        ('core_functions[0].supported_by[0].supporting_text', FIELD_CHECK),
        ('core_functions[0].supported_by[1].supporting_text', UNVETTED_CHECK),
    }
    # A newer curated occurrence of the same statement prevents an all-unvetted flag.
    snapshot = yaml.safe_load(source.read_text())
    snapshot['unisave_records'].append({'record_text':
        'CC   -!- FUNCTION: Binds unusual lipids. {ECO:0000269|PubMed:2}.\n'})
    source.write_text(yaml.safe_dump(snapshot))
    assert not any(f.check_type == UNVETTED_CHECK for f in quote_source_findings(data, project_root=tmp_path))

@pytest.mark.parametrize("reference_id,quote,unvetted,restating", [
    (SERA_METEA, "DR   GO; GO:0009070; P:serine family amino acid biosynthetic process; IEA:UniProtKB-ARBA.",
     True, True),
    (SERA_PSEPK, "DR   InterPro; IPR006139; D-isomer_2_OHA_DH_cat_dom.", False, False),
])
def test_quote_with_line_code_is_located(reference_id, quote, unvetted, restating):
    """A quote copied with its flat-file line code is located, not skipped."""
    result = classify_quote(quote, _path(reference_id))
    assert result is not None
    assert result[:2] == (unvetted, restating)


def test_snapshot_inherits_line_code_and_protein_existence_checks(tmp_path):
    """The merged classifier applies upstream quote handling to archived entries too."""
    source = tmp_path / "genes/X/g/g-record-evidence.yaml"
    source.parent.mkdir(parents=True)
    source.write_text(yaml.safe_dump({"unisave_records": [{"record_text": (
        "CC   -!- FUNCTION: Binds unusual lipids. {ECO:0000256|ARBA:ARBA1}.\n"
        "PE   4: Predicted;\n"
    )}]}))
    reference = "file:X/g/g-record-evidence.yaml"
    data = _review([
        {"reference_id": reference, "supporting_text": quote}
        for quote in ["CC   -!- FUNCTION: Binds unusual lipids.", "PE   4: Predicted;"]
    ])
    assert {(finding.path, finding.check_type) for finding in quote_source_findings(
        data, project_root=tmp_path
    )} == {
        ("core_functions[0].supported_by[0].supporting_text", UNVETTED_CHECK),
        ("core_functions[0].supported_by[1].supporting_text", EXISTENCE_CHECK),
    }


def test_quote_spanning_line_wrap_with_codes_is_located():
    quote = ("CC   -!- FUNCTION: Multifunctional transcription factor that induces cell cycle\n"
             "CC       arrest, DNA repair or apoptosis")
    statements = locate_quote(quote, _path(TP53))
    assert [(s.field, s.topic) for s in statements] == [("CC", "FUNCTION")]


@pytest.mark.parametrize("reference_id,quote,topic", [
    (TP53, "FT   DNA_BIND        102..292", "DNA_BIND"),
    (APOC4,
     'FT   SIGNAL          1..27\nFT                   /evidence="ECO:0000250|UniProtKB:P55057"', "SIGNAL"),
])
def test_feature_quote_with_key_and_location_is_located(reference_id, quote, topic):
    statements = locate_quote(quote, _path(reference_id))
    assert [(s.field, s.topic) for s in statements] == [("FT", topic)]


def test_bracket_in_the_record_is_read_as_text():
    """UniProt writes [protein] into the reaction, so the quote is located as written."""
    quote = "CC       Reaction=L-seryl-[protein] + ATP = O-phospho-L-seryl-[protein] + ADP +"
    assert _part_variants(quote)[0] == ["reaction l seryl protein atp o phospho l seryl protein adp"]
    statements = locate_quote(quote, _path(AURKB))
    assert {(s.field, s.topic) for s in statements} == {("CC", "CATALYTIC ACTIVITY")}


def test_editorial_bracket_not_in_the_record_is_a_gap():
    """[a histone] is not in the record, so the literal reading fails and the bracket
    becomes a gap; the words either side are then located on their own."""
    quote = "Reaction=L-seryl-[a histone] + ATP"
    literal, gapped = _part_variants(quote)
    path = _path(AURKB)
    assert not locate_quote(" ".join(literal), path)
    assert gapped == ["reaction l seryl", "atp"]
    statements = locate_quote(quote, path)
    assert {(s.field, s.topic) for s in statements} == {("CC", "CATALYTIC ACTIVITY")}


def test_literal_bracket_notation_stays_in_the_quote():
    """[2Fe-2S] is quoted text, not an editorial gap, so the quote stays in one statement."""
    statements = locate_quote("Name=[2Fe-2S] cluster", _path(BENC))
    assert [(s.field, s.topic) for s in statements] == [("CC", "COFACTOR")]



def _annotation(action: str, evidence_type: str = "ISM") -> dict:
    data = _review([])
    data["existing_annotations"] = [{
        "term": {"id": "GO:0005634", "label": "nucleus"},
        "evidence_type": evidence_type,
        "review": {"action": action, "supported_by": [
            {"reference_id": FBL22, "supporting_text": "PE   4: Predicted;"}]},
    }]
    return data


@pytest.mark.parametrize("action,flagged", [
    ("ACCEPT", True),
    ("NEW", True),
    ("MARK_AS_OVER_ANNOTATED", False),
    ("KEEP_AS_NON_CORE", False),
    ("MODIFY", False),
    ("UNDECIDED", False),
])
def test_protein_existence_cannot_support_accept(action, flagged):
    """PE says whether the protein exists, not what it does: fair to argue an annotation
    rests on prediction, never support for accepting one. It is not a restating label."""
    checks = [f.check_type for f in quote_source_findings(_annotation(action))]
    assert FIELD_CHECK not in checks
    assert (EXISTENCE_CHECK in checks) is flagged


def test_protein_existence_cannot_support_core_function():
    data = _review([{"reference_id": FBL22, "supporting_text": "PE   4: Predicted;"}])
    assert [f.check_type for f in quote_source_findings(data)] == [EXISTENCE_CHECK]


def test_nd_accept_backed_by_protein_existence_asks_for_a_literature_search(tmp_path):
    path = tmp_path / "TEST-ai-review.yaml"
    path.write_text(yaml.safe_dump(_annotation("ACCEPT", evidence_type="ND"), sort_keys=False))
    report = validate_gene_review(path, check_best_practices=True, check_goa=False, check_supporting_text=False)
    issues = [i for i in report.issues if i.check_type == EXISTENCE_CHECK]
    assert len(issues) == 1 and "literature was searched" in issues[0].suggestion


def test_word_also_outside_the_pe_line_is_not_protein_existence():
    """'/evidence="ECO:...' reduces to 'evidence', which first occurs on the PE line
    ('Evidence at protein level') but also in feature qualifiers: not a PE quote."""
    data = _review([{"reference_id": STK36, "supporting_text": '/evidence="ECO:0000250|UniProtKB:P23647,'}])
    assert EXISTENCE_CHECK not in [f.check_type for f in quote_source_findings(data)]


SDH2 = "file:SCHPO/sdh2/sdh2-uniprot.txt"


@pytest.mark.parametrize("quote", [
    # brackets that are part of the name, not editorial insertions
    "RecName: Full=Succinate dehydrogenase [ubiquinone] iron-sulfur subunit, mitochondrial",
    # a name cut off mid-word
    "RecName: Full=Succinate dehydrogenase [ubiquinone] iron-sulfur subu",
    "RecName: Full=Succinate dehydrogena",
])
def test_protein_name_with_brackets_or_cut_off_is_restating(quote):
    """A DE name is still a label when it carries literal brackets or is cut off mid-word.

    Treating ``[ubiquinone]`` as an editorial gap splits the name into fragments that
    also occur in other sections, so the quote went unflagged; a cut-off last word
    left the quote unlocated."""
    result = classify_quote(quote, _path(SDH2))
    assert result is not None
    unvetted, restating, existence, statements = result
    assert restating and [(s.field, s.topic) for s in statements] == [("DE", "")]


def test_cut_off_word_needs_a_whole_word_beside_it():
    """A single cut-off word could match inside any longer word, so it is not located."""
    assert classify_quote("dehydrogena", _path(SDH2)) is None


def test_bracketed_name_quote_is_reported_with_its_section():
    data = _review([{"reference_id": SDH2, "supporting_text":
                     "RecName: Full=Succinate dehydrogenase [ubiquinone] iron-sulfur subunit, mitochondrial"}])
    assert FIELD_CHECK in [f.check_type for f in quote_source_findings(data)]


# --- Cross-reference-only quotes (issue #6970) ---

#: The shape of the #6921 defect: a subcellular-location claim supported by a
#: GO line that UniProt derived from its own SUBCELLULAR LOCATION comment.
TP53_DR_GO_SUBCELL = "GO:0005783; C:endoplasmic reticulum; IEA:UniProtKB-SubCell"
TP53_CC_SUBCELL = "Nucleus. Cytoplasm. Note=Predominantly nuclear but localizes to the cytoplasm"


@pytest.mark.parametrize(
    "reference_id,quote,check",
    [
        # every matched line is a DR GO line: an error
        (TP53, TP53_DR_GO_SUBCELL, DR_GO_CHECK),
        (TP53, "DR   GO; GO:0005783; C:endoplasmic reticulum; IEA:UniProtKB-SubCell.", DR_GO_CHECK),
        (SERA_METEA, "GO:0009070; P:serine family amino acid biosynthetic process", DR_GO_CHECK),
        # two DR GO lines joined by an ellipsis are still only GO lines
        (TP53, "C:endoplasmic reticulum; IEA:UniProtKB-SubCell ... C:mitochondrial matrix; IEA:UniProtKB-SubCell",
         DR_GO_CHECK),
        # family cross-references alone: a warning
        (TP53, "InterPro; IPR011615; p53_DNA-bd.", DR_FAMILY_CHECK),
        (TP53, "PANTHER; PTHR11447; CELLULAR TUMOR ANTIGEN P53", DR_FAMILY_CHECK),
        # a GO line beside a family line is still only labels: the family warning
        (TP53, "C:mitochondrial matrix; IEA:UniProtKB-SubCell ... IPR011615; p53_DNA-bd", DR_FAMILY_CHECK),
        # other cross-references (Pfam) are not flagged
        (TP53, "PF07710; P53_tetramer", None),
        # nor is a GO line quoted beside one: the Pfam line is classification evidence
        (TP53, "C:mitochondrial matrix; IEA:UniProtKB-SubCell ... PF07710; P53_tetramer", None),
        # curated free text, and a GO line quoted beside it, are not flagged
        (TP53, TP53_CC_SUBCELL, None),
        (TP53, f"{TP53_CC_SUBCELL} ... C:endoplasmic reticulum; IEA:UniProtKB-SubCell", None),
        # a quote that cannot be located is left to the verbatim check
        (TP53, "a sentence that is in no UniProt record", None),
    ],
)
def test_cross_reference_check(reference_id, quote, check):
    assert cross_reference_check(quote, _path(reference_id)) == check


def test_dr_go_quote_is_one_error_not_three_warnings(tmp_path):
    """A DR GO quote raises the dedicated error instead of the label and electronic-GO warnings."""
    data = _review([
        {"reference_id": TP53, "supporting_text": TP53_DR_GO_SUBCELL},
        {"reference_id": TP53, "supporting_text": "InterPro; IPR011615; p53_DNA-bd."},
        {"reference_id": TP53, "supporting_text": TP53_CC_SUBCELL},
    ])
    assert [(f.path, f.check_type) for f in quote_source_findings(data)] == [
        ("core_functions[0].supported_by[0].supporting_text", DR_GO_CHECK),
        ("core_functions[0].supported_by[1].supporting_text", DR_FAMILY_CHECK),
    ]
    path = tmp_path / "TEST-ai-review.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = validate_gene_review(path, check_best_practices=True, check_goa=False, check_supporting_text=False)
    severities = {
        i.check_type: i.severity for i in report.issues if i.check_type in (DR_GO_CHECK, DR_FAMILY_CHECK)
    }
    assert severities == {
        DR_GO_CHECK: ValidationSeverity.ERROR.value,
        DR_FAMILY_CHECK: ValidationSeverity.WARNING.value,
    }
    assert not report.is_valid


@pytest.mark.parametrize("action,flagged", [
    ("ACCEPT", True),
    ("NEW", True),
    # membership-level support for a demoted row is what family lines are for
    ("KEEP_AS_NON_CORE", False),
    ("MARK_AS_OVER_ANNOTATED", False),
])
def test_family_cross_reference_warns_only_for_function_claims(action, flagged):
    data = _review([])
    data["existing_annotations"] = [{
        "term": {"id": "GO:0003700", "label": "DNA-binding transcription factor activity"},
        "evidence_type": "IEA",
        "review": {"action": action, "supported_by": [
            {"reference_id": TP53, "supporting_text": "PANTHER; PTHR11447; CELLULAR TUMOR ANTIGEN P53"}]},
    }]
    assert (DR_FAMILY_CHECK in [f.check_type for f in quote_source_findings(data)]) is flagged


def test_dr_go_quote_is_an_error_whatever_it_supports():
    data = _review([])
    data["references"] = [{"id": TP53, "title": "x", "findings": [
        {"statement": "x", "supporting_text": TP53_DR_GO_SUBCELL}]}]
    assert [f.check_type for f in quote_source_findings(data)] == [DR_GO_CHECK]


# --- label-only support: a claim whose every supporting quote is a label or prediction ---

SERA_NAME = {"reference_id": SERA_PSEPK, "supporting_text": "RecName: Full=D-3-phosphoglycerate dehydrogenase"}
TP53_FUNCTION = {"reference_id": TP53, "supporting_text": "Multifunctional transcription factor that induces cell cycle"}
PAPER = {"reference_id": "PMID:1", "supporting_text": "an experiment on this protein"}


def _row(supported_by: list, evidence_type: str = "IEA", action: str = "ACCEPT") -> dict:
    return {
        "term": {"id": "GO:0004617", "label": "phosphoglycerate dehydrogenase activity"},
        "evidence_type": evidence_type,
        "review": {"summary": "x", "action": action, "reason": "x", "supported_by": supported_by},
    }


@pytest.fixture
def dr_go_report(tmp_path):
    gene_dir = tmp_path / "genes" / "human" / "TEST"
    gene_dir.mkdir(parents=True)
    reference = "file:human/TEST/TEST-uniprot.txt"
    quote = "DR   GO; GO:0004617; F:phosphoglycerate dehydrogenase activity; IEA:InterPro."
    (gene_dir / "TEST-uniprot.txt").write_text(quote + "\n")

    review = gene_dir / "TEST-ai-review.yaml"
    data = _review([])
    data["existing_annotations"] = [_row([{"reference_id": reference, "supporting_text": quote}])]
    review.write_text(yaml.safe_dump(data))

    report = ValidationReport(file_path=review, is_valid=True)
    validate_uniprot_quote_sources(
        yaml.safe_load(review.read_text()), report, project_root=tmp_path
    )
    return report


def test_dr_go_quote_is_an_error(dr_go_report):
    issues = [i for i in dr_go_report.issues if i.check_type == DR_GO_CHECK]
    assert [i.severity for i in issues] == [ValidationSeverity.ERROR.value]


def _label_only(data: dict) -> list:
    return label_only_support_findings(data, quote_source_findings(data))


@pytest.mark.parametrize("supported_by,expected", [
    # every item is a label or an unvetted prediction: the claim rests on nothing
    ([SERA_NAME], ["existing_annotations[0].review.supported_by"]),
    ([SERA_NAME, {"reference_id": TP53, "supporting_text": TP53_DR_GO_SUBCELL}],
     ["existing_annotations[0].review.supported_by"]),
    # one real item is enough; the flagged item stays a warning
    ([SERA_NAME, PAPER], []),
    ([SERA_NAME, TP53_FUNCTION], []),
    # nothing cited at all is a different question
    ([], []),
])
def test_label_only_annotation_row(supported_by, expected):
    data = _review([])
    data["existing_annotations"] = [_row(supported_by)]
    assert _label_only(data) == expected


@pytest.mark.parametrize("action", ["ACCEPT", "KEEP_AS_NON_CORE", "MARK_AS_OVER_ANNOTATED", "REMOVE", "UNDECIDED", "NEW"])
def test_label_only_applies_whatever_the_action(action):
    data = _review([])
    data["existing_annotations"] = [_row([SERA_NAME], action=action)]
    assert _label_only(data) == ["existing_annotations[0].review.supported_by"]


def test_label_only_exempts_nd_rows():
    """An ND row cites the literature search, which the ND policy checks separately."""
    data = _review([])
    data["existing_annotations"] = [_row([SERA_NAME], evidence_type="ND")]
    assert _label_only(data) == []


def test_label_only_core_function():
    assert _label_only(_review([SERA_NAME])) == ["core_functions[0].supported_by"]
    assert _label_only(_review([SERA_NAME, PAPER])) == []


def test_label_only_ignores_reference_findings():
    data = _review([])
    data["references"] = [{"id": SERA_PSEPK, "title": "x", "findings": [
        {"statement": "x", "supporting_text": SERA_NAME["supporting_text"]}]}]
    assert _label_only(data) == []


def test_label_only_support_is_an_error(tmp_path):
    data = _review([])
    data["existing_annotations"] = [_row([SERA_NAME]), _row([SERA_NAME, PAPER])]
    path = tmp_path / "TEST-ai-review.yaml"
    path.write_text(yaml.safe_dump(data, sort_keys=False))
    report = validate_gene_review(path, check_best_practices=True, check_goa=False, check_supporting_text=False)
    errors = [i for i in report.issues if i.check_type == LABEL_ONLY_CHECK]
    assert [(i.path, i.severity) for i in errors] == [
        ("existing_annotations[0].review.supported_by", ValidationSeverity.ERROR.value)]
    assert not report.is_valid
    # the per-quote warnings are unchanged
    assert any(i.check_type == FIELD_CHECK and i.severity == ValidationSeverity.WARNING.value
               for i in report.issues)


@pytest.mark.parametrize("action,expected", [
    # protein existence cannot support accepting a function: alone, it is no evidence
    ("ACCEPT", ["existing_annotations[0].review.supported_by"]),
    ("NEW", ["existing_annotations[0].review.supported_by"]),
    # arguing that an annotation rests on prediction is a fair use of PE
    ("MARK_AS_OVER_ANNOTATED", []),
    ("KEEP_AS_NON_CORE", []),
])
def test_label_only_counts_protein_existence_where_it_supports_acceptance(action, expected):
    assert _label_only(_annotation(action)) == expected


def test_label_only_protein_existence_core_function():
    data = _review([{"reference_id": FBL22, "supporting_text": "PE   4: Predicted;"}])
    assert _label_only(data) == ["core_functions[0].supported_by"]


def test_label_only_ignores_source_defect_support():
    """In a WRONG_WITH_FROM defect the donor's name and species are the evidence."""
    data = _review([])
    row = _row([PAPER], action="MARK_AS_OVER_ANNOTATED")
    row["review"]["source_defects"] = [{"defect_type": "WRONG_WITH_FROM", "supported_by": [SERA_NAME]}]
    data["existing_annotations"] = [row]
    assert FIELD_CHECK in [f.check_type for f in quote_source_findings(data)]
    assert _label_only(data) == []


def test_claim_with_only_a_label_is_an_error(dr_go_report):
    by_check = {i.check_type: i for i in dr_go_report.issues}
    assert by_check[LABEL_ONLY_CHECK].severity == ValidationSeverity.ERROR.value
    assert by_check[LABEL_ONLY_CHECK].path == "existing_annotations[0].review.supported_by"
    assert not dr_go_report.is_valid


# --- support_role: why a quote is cited ---

def _role(item: dict, role: str) -> dict:
    return {**item, "support_role": role}


@pytest.mark.parametrize("role", ["CONSISTENT_WITH", "CONTRADICTS"])
def test_declared_label_quote_is_not_a_per_quote_warning(tmp_path, role):
    """A label quoted on purpose, and said so, no longer warns as if it were evidence."""
    data = _review([])
    data["existing_annotations"] = [_row([_role(SERA_NAME, role), PAPER])]
    report = ValidationReport(file_path=tmp_path / "TEST-ai-review.yaml", is_valid=True)
    validate_uniprot_quote_sources(data, report)
    assert [i.check_type for i in report.issues] == []


def test_label_quote_left_as_supports_still_warns(tmp_path):
    data = _review([])
    data["existing_annotations"] = [_row([_role(SERA_NAME, "SUPPORTS"), PAPER])]
    report = ValidationReport(file_path=tmp_path / "TEST-ai-review.yaml", is_valid=True)
    validate_uniprot_quote_sources(data, report)
    assert sorted(i.check_type for i in report.issues) == [FIELD_CHECK, UNVETTED_CHECK]
    assert {i.severity for i in report.issues} == {ValidationSeverity.WARNING.value}


def test_findings_record_the_declared_role():
    data = _review([])
    data["existing_annotations"] = [_row([_role(SERA_NAME, "CONTRADICTS"), SERA_NAME])]
    roles = {(f.path, f.support_role) for f in quote_source_findings(data)}
    assert roles == {
        ("existing_annotations[0].review.supported_by[0].supporting_text", "CONTRADICTS"),
        ("existing_annotations[0].review.supported_by[1].supporting_text", "SUPPORTS"),
    }


@pytest.mark.parametrize("supported_by,expected", [
    # a declared label is still no evidence: the claim has nothing behind it
    ([_role(SERA_NAME, "CONSISTENT_WITH")], ["existing_annotations[0].review.supported_by"]),
    ([_role(SERA_NAME, "CONTRADICTS")], ["existing_annotations[0].review.supported_by"]),
    # only a SUPPORTS item clears the claim: a paper quoted against it does not
    ([SERA_NAME, _role(PAPER, "CONTRADICTS")], ["existing_annotations[0].review.supported_by"]),
    ([_role(SERA_NAME, "CONSISTENT_WITH"), _role(PAPER, "CONSISTENT_WITH")],
     ["existing_annotations[0].review.supported_by"]),
    ([_role(SERA_NAME, "CONSISTENT_WITH"), PAPER], []),
    ([_role(SERA_NAME, "CONSISTENT_WITH"), _role(PAPER, "SUPPORTS")], []),
    # no label anywhere: whatever the roles, this check has nothing to say
    ([_role(PAPER, "CONTRADICTS")], []),
])
def test_label_only_counts_only_supporting_items(supported_by, expected):
    data = _review([])
    data["existing_annotations"] = [_row(supported_by)]
    assert _label_only(data) == expected


@pytest.mark.parametrize("role", ["CONSISTENT_WITH", "CONTRADICTS"])
def test_declared_dr_go_quote_is_still_an_error(role):
    """A DR GO line's evidence code is an argument for review.reason, not a quote."""
    data = _review([])
    data["existing_annotations"] = [_row([
        _role({"reference_id": TP53, "supporting_text": TP53_DR_GO_SUBCELL}, role), PAPER])]
    report = ValidationReport(file_path=Path("TEST-ai-review.yaml"), is_valid=True)
    validate_uniprot_quote_sources(data, report)
    assert [(i.check_type, i.severity) for i in report.issues] == [
        (DR_GO_CHECK, ValidationSeverity.ERROR.value)]


def test_finding_quote_can_declare_a_role(tmp_path):
    """A reference finding's label quote can be declared too, and then stops warning."""
    data = _review([])
    finding = {"statement": "x", "supporting_text": SERA_NAME["supporting_text"]}
    data["references"] = [{"id": SERA_PSEPK, "title": "x", "findings": [finding]}]
    assert {f.support_role for f in quote_source_findings(data)} == {"SUPPORTS"}
    finding["support_role"] = "CONSISTENT_WITH"
    assert {f.support_role for f in quote_source_findings(data)} == {"CONSISTENT_WITH"}
    report = ValidationReport(file_path=tmp_path / "TEST-ai-review.yaml", is_valid=True)
    validate_uniprot_quote_sources(data, report)
    assert report.issues == []


def test_label_only_message_covers_declared_items(tmp_path):
    """With a label plus a paper quoted against the claim, not every quote is a label."""
    data = _review([])
    data["existing_annotations"] = [_row([SERA_NAME, _role(PAPER, "CONTRADICTS")])]
    report = ValidationReport(file_path=tmp_path / "TEST-ai-review.yaml", is_valid=True)
    validate_uniprot_quote_sources(data, report)
    [issue] = [i for i in report.issues if i.check_type == LABEL_ONLY_CHECK]
    assert not issue.message.startswith("Every supporting_text")
    assert "support_role" in issue.message
    assert "CONSISTENT_WITH never count as evidence" in issue.suggestion


def test_malformed_supported_by_item_does_not_crash():
    data = _review([])
    data["existing_annotations"] = [_row(["PMID:1", SERA_NAME])]
    assert _label_only(data) == []


@pytest.mark.parametrize("action,expected", [
    # a paper quoted against the term is the evidence for rejecting it
    ("REMOVE", []),
    ("MARK_AS_OVER_ANNOTATED", []),
    # a sign or lateral correction (MODIFY) also rejects the annotated term
    ("MODIFY", []),
    # but it is no evidence for keeping the term
    ("ACCEPT", ["existing_annotations[0].review.supported_by"]),
    ("KEEP_AS_NON_CORE", ["existing_annotations[0].review.supported_by"]),
    ("UNDECIDED", ["existing_annotations[0].review.supported_by"]),
])
def test_contradicting_paper_is_evidence_only_for_rejecting_the_term(action, expected):
    data = _review([])
    data["existing_annotations"] = [_row([_role(SERA_NAME, "CONTRADICTS"), _role(PAPER, "CONTRADICTS")],
                                         action=action)]
    assert _label_only(data) == expected


@pytest.mark.parametrize("action", ["REMOVE", "ACCEPT"])
def test_consistent_with_is_never_evidence(action):
    data = _review([])
    data["existing_annotations"] = [_row([SERA_NAME, _role(PAPER, "CONSISTENT_WITH")], action=action)]
    assert _label_only(data) == ["existing_annotations[0].review.supported_by"]


@pytest.mark.parametrize("action,negated,expected", [
    # a NOT row asserts the opposite of its term: the paper against the term is its evidence
    ("ACCEPT", True, []),
    ("KEEP_AS_NON_CORE", True, []),
    # refining a NOT term keeps the negation (LYPLAL1 GO:0016298 -> GO:0008970)
    ("MODIFY", True, []),
    ("MARK_AS_OVER_ANNOTATED", True, ["existing_annotations[0].review.supported_by"]),
    # removing a NOT row reinstates the term, so a quote against the term is no evidence for it
    ("REMOVE", True, ["existing_annotations[0].review.supported_by"]),
    ("ACCEPT", False, ["existing_annotations[0].review.supported_by"]),
])
def test_contradicting_paper_on_a_negated_row(action, negated, expected):
    data = _review([])
    row = _row([SERA_NAME, _role(PAPER, "CONTRADICTS")], action=action)
    if negated:
        row["negated"] = True
    data["existing_annotations"] = [row]
    assert _label_only(data) == expected


def test_label_only_suggestion_does_not_misdirect_on_a_kept_not_row(tmp_path):
    """On a kept NOT row, declaring the refuting paper CONTRADICTS is the fix; say so."""
    data = _review([])
    row = _row([SERA_NAME, _role(PAPER, "CONSISTENT_WITH")], action="ACCEPT")
    row["negated"] = True
    data["existing_annotations"] = [row]
    report = ValidationReport(file_path=tmp_path / "TEST-ai-review.yaml", is_valid=True)
    validate_uniprot_quote_sources(data, report)
    [issue] = [i for i in report.issues if i.check_type == LABEL_ONLY_CHECK]
    assert "negated" in issue.suggestion
    assert "nor CONTRADICTS items on a row that keeps the term" not in issue.suggestion
