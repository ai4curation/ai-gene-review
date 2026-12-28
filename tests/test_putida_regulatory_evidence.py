"""Reject machine-readable regulatory records that misidentify or overstate evidence."""
import copy
import importlib.util
from pathlib import Path

import pytest
import yaml
from tests.frozen_repo import FROZEN_REPO

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('regulatory_check', ROOT / 'projects/P_PUTIDA/validate_regulatory_evidence.py')
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


@pytest.fixture(scope="module")
def validator():
    return checker.make_validator()


@pytest.fixture
def case(monkeypatch):
    data = yaml.safe_load((FROZEN_REPO / 'genes/PSEPK/BenR/BenR-regulatory-evidence.yaml').read_text())
    review = yaml.safe_load((FROZEN_REPO / 'genes/PSEPK/BenR/BenR-ai-review.yaml').read_text())
    metadata = {'Q88I42': {'Gene Names': 'benR PP_3159', 'Organism (ID)': '160488'},
                'target': {'Gene Names': 'benA PP_3161', 'Organism (ID)': '160488'}}
    monkeypatch.setattr(checker, 'ROOT', FROZEN_REPO)
    return data, review, metadata


def test_valid_record_retains_unknown_directness(case, validator):
    data, review, metadata = case
    assert checker.check_record(data, review, metadata, validator)
    assert data['relationships'][0]['directness'] == 'unresolved'


@pytest.mark.parametrize('effect', ['stabilizes', 'destabilizes', 'unknown'])
def test_rna_stability_relationship_snippet(case, validator, effect):
    """RNA stability must be expressible without claiming promoter activation."""
    relationship = copy.deepcopy(case[0]['relationships'][0])
    relationship.update(regulatory_level='rna_stability', effect=effect)
    relationship['target'] = {'name': 'CrcZ', 'type': 'ncRNA'}
    checker.check_structure(relationship, validator, 'RegulatoryRelationship')


def test_accept_destabilizing_rna_relationship(case, validator):
    """The complete-record guard must retain a known negative stability effect."""
    data, review, metadata = copy.deepcopy(case)
    relationship = data['relationships'][0]
    relationship.update(regulatory_level='rna_stability', effect='destabilizes')
    relationship['target'] = {'name': 'test RNA', 'type': 'mRNA'}
    # This fixture tests structure/semantics only, not a new biological assertion.
    assert checker.check_record(data, review, metadata, validator)


@pytest.mark.parametrize('effect', ['activates', 'represses', 'unknown'])
@pytest.mark.parametrize('target_type', ['gene', 'operon'])
def test_unresolved_expression_level_record_and_snippet(case, validator, effect, target_type):
    """Expression reporters need not resolve transcription versus RNA control."""
    data, review, metadata = copy.deepcopy(case)
    relationship = data['relationships'][0]
    relationship.update(regulatory_level='gene_expression', effect=effect)
    relationship['target']['type'] = target_type
    checker.check_structure(relationship, validator, 'RegulatoryRelationship')
    assert checker.check_record(data, review, metadata, validator)


@pytest.mark.parametrize('level,target,effect', [
    (None, 'ncRNA', 'activates'),
    ('transcription', 'promoter', 'stabilizes'),
    ('transcription', 'promoter', 'destabilizes'),
    ('translation', 'mRNA', 'destabilizes'),
    ('rna_stability', 'promoter', 'stabilizes'),
    ('translation', 'ncRNA', 'represses'),
    ('rna_stability', 'ncRNA', 'activates'),
    ('gene_expression', 'promoter', 'activates'),
    ('gene_expression', 'mRNA', 'represses'),
    ('gene_expression', 'gene', 'stabilizes'),
    ('gene_expression', 'gene', 'destabilizes'),
])
def test_reject_confused_regulatory_levels(case, validator, level, target, effect):
    """Do not silently reinterpret an RNA assay as a transcriptional edge."""
    data, review, metadata = copy.deepcopy(case)
    relationship = data['relationships'][0]
    relationship['target']['type'] = target
    relationship['effect'] = effect
    if level is not None:
        relationship['regulatory_level'] = level
    with pytest.raises(ValueError, match='regulatory level'):
        checker.check_record(data, review, metadata, validator)


@pytest.mark.parametrize('section', ['relationships', 'pathway_context'])
def test_reject_quote_absent_from_cited_source(case, validator, section):
    data, review, metadata = copy.deepcopy(case)
    data[section][0]['evidence'][0]['supporting_text'] = 'This fabricated sentence has no source.'
    with pytest.raises(ValueError, match='supporting_text'):
        checker.check_record(data, review, metadata, validator)


def test_author_manuscript_url_does_not_waive_abstract_quote_check(case, validator):
    """The exact BenR regression: a URL cannot make an absent PMID quote pass."""
    data, review, metadata = copy.deepcopy(case)
    evidence = data['relationships'][0]['evidence'][0]
    evidence.update(reference_id='PMID:38113125',
                    source_url='https://escholarship.org/uc/item/802967bs',
                    supporting_text='inducible BenR (PP_3159)')
    with pytest.raises(ValueError, match='PMID:38113125'):
        checker.check_record(data, review, metadata, validator)


@pytest.mark.parametrize('path', sorted(ROOT.glob('genes/PSEPK/*/*-regulatory-evidence.yaml')), ids=lambda p: p.parent.name)
def test_quotes_match_cached_primary_sources(path):
    """Every committed record must quote its sources verbatim."""
    checker.check_quotes(yaml.safe_load(path.read_text()))


@pytest.mark.parametrize('missing', ['primary_reference_id', 'source_url'])
def test_local_primary_excerpt_requires_provenance_in_snippet(validator, missing):
    evidence = {
        'reference_id': 'file:PSEPK/lexA2/lexA2-source-analysis/primary-regulon-scope.md',
        'primary_reference_id': 'PMID:15458417',
        'source_url': 'https://doi.org/10.1111/j.1365-2958.2004.04260.x',
        'assay': 'Purified-protein binding experiment',
        'supporting_text': 'An excerpt is not sufficient without its primary provenance.',
    }
    checker.check_structure(evidence, validator, 'RegulatoryEvidenceItem')
    del evidence[missing]
    with pytest.raises(ValueError):
        checker.check_structure(evidence, validator, 'RegulatoryEvidenceItem')


@pytest.mark.parametrize('error', [None, 'undeclared_primary', 'absent_quote'])
def test_local_excerpt_checks_primary_declaration_and_quote(case, validator, tmp_path, monkeypatch, error):
    data, review, metadata = copy.deepcopy(case)
    primary = data['relationships'][0]['evidence'][0]['reference_id']
    local = 'file:PSEPK/BenR/BenR-source-analysis/excerpt.md'
    path = tmp_path / 'genes/PSEPK/BenR/BenR-source-analysis/excerpt.md'
    path.parent.mkdir(parents=True)
    path.write_text('A short primary excerpt used only by this validation fixture.')
    evidence = {
        'reference_id': local,
        'primary_reference_id': primary,
        'source_url': 'https://example.org/primary',
        'assay': 'Test fixture',
        'supporting_text': 'A short primary excerpt used only by this validation fixture.',
    }
    data['relationships'][0]['evidence'] = [evidence]
    data.pop('pathway_context', None)
    review['references'].append({'id': local, 'title': 'Test primary excerpt'})
    monkeypatch.setattr(checker, 'ROOT', tmp_path)
    if error == 'undeclared_primary':
        evidence['primary_reference_id'] = 'PMID:999999999'
    elif error == 'absent_quote':
        evidence['supporting_text'] = 'This text was never in the source.'
    if error:
        with pytest.raises(ValueError, match='primary reference|supporting_text'):
            checker.check_record(data, review, metadata, validator)
    else:
        assert checker.check_record(data, review, metadata, validator)


@pytest.mark.parametrize('error', ['wrong_locus', 'wrong_taxon', 'undeclared_reference', 'duplicate_id', 'missing_assay', 'pathway_execution'])
def test_reject_bad_evidence_record(case, validator, error):
    data, review, metadata = copy.deepcopy(case)
    if error == 'wrong_locus':
        data['regulator']['locus'] = 'PP_3161'
    elif error == 'wrong_taxon':
        data['regulator']['taxon'] = 'NCBITaxon:303'
    elif error == 'undeclared_reference':
        data['relationships'][0]['evidence'][0]['reference_id'] = 'PMID:999999999'
    elif error == 'duplicate_id':
        data['relationships'].append(copy.deepcopy(data['relationships'][0]))
    elif error == 'missing_assay':
        del data['relationships'][0]['evidence'][0]['assay']
    elif error == 'pathway_execution':
        data['pathway_context'][0]['relationship'] = 'involved_in'
    with pytest.raises(ValueError):
        checker.check_record(data, review, metadata, validator)


@pytest.mark.parametrize('target_class,select', [
    ('RegulatorIdentity', lambda d: d['regulator']),
    ('RegulatoryRelationship', lambda d: d['relationships'][0]),
    ('RegulatoryTarget', lambda d: d['relationships'][0]['target']),
    ('RegulatoryEvidenceItem', lambda d: d['relationships'][0]['evidence'][0]),
    ('PathwayContext', lambda d: d['pathway_context'][0]),
    ('RegulatoryProcessTerm', lambda d: d['pathway_context'][0]['process']),
])
def test_validate_standalone_snippet(case, validator, target_class, select):
    snippet = copy.deepcopy(select(case[0]))
    checker.check_structure(snippet, validator, target_class)
    with pytest.raises(ValueError):
        checker.check_structure({}, validator, target_class)


@pytest.mark.parametrize('error', ['blank_assay', 'empty_evidence', 'empty_limitations',
                                 'unknown_field', 'invalid_effect', 'bad_reference'])
def test_relationship_snippet_constraints(case, validator, error):
    snippet = copy.deepcopy(case[0]['relationships'][0])
    if error == 'blank_assay':
        snippet['evidence'][0]['assay'] = '   '
    elif error == 'empty_evidence':
        snippet['evidence'] = []
    elif error == 'empty_limitations':
        snippet['limitations'] = []
    elif error == 'unknown_field':
        snippet['unrecognized'] = True
    elif error == 'invalid_effect':
        snippet['effect'] = 'catalyzes'
    elif error == 'bad_reference':
        snippet['evidence'][0]['reference_id'] = 'unsupported:123'
    with pytest.raises(ValueError):
        checker.check_structure(snippet, validator, 'RegulatoryRelationship')
