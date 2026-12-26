"""PRECISE-1K (E. coli) adapter: pinned sources, b-number identities, activities and assay records.

The offline fixture in tests/input/imodulondb/precise1k_mini is a verbatim cut of the pinned
SBRG/modulytics files: modules 88 (Nitrogen) and 152 (NtrC-3) with every published member,
a few non-member matrix rows, and the Nac/NtrC samples. Values asserted here are the source's.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

import pytest
import yaml

from ai_gene_review.imodulondb import (
    CONFIG, IModulonDBClient, ImportErrorDetail, check_assay_records, digest, json_text,
)

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / 'tests/input/imodulondb/precise1k_mini'
REPO = ROOT / 'tests/input/imodulondb/repo'


def real_entry() -> dict:
    mappings = yaml.safe_load(CONFIG.read_text())['mappings']
    return next(m for m in mappings if m['dataset'] == 'precise1k')


def fixture_entry(assay_path: Path) -> dict:
    """The committed E. coli entry, pinned to the fixture files instead of the full dataset."""
    entry = copy.deepcopy(real_entry())
    entry['source_sha256'] = {path: digest((FIXTURE / path).read_bytes()) for path in entry['source_sha256']}
    entry['assay_records_path'] = str(assay_path)
    return entry


def seed_cache(cache: Path, entry: dict) -> None:
    """Place each fixture file in the cache under the URL the importer would fetch."""
    prefix = f'https://raw.githubusercontent.com/{entry["source_repo"]}/{entry["source_commit"]}/{entry["source_directory"]}/'
    cache.mkdir(parents=True, exist_ok=True)
    for path in FIXTURE.rglob('*.csv'):
        url = prefix + path.relative_to(FIXTURE).as_posix()
        data = path.read_bytes()
        key = cache / digest(url.encode())
        key.write_bytes(data)
        key.with_suffix('.json').write_text(json_text({'url': url, 'sha256': digest(data), 'bytes': len(data),
                                                       'retrieved_utc': 'fixture'}))


def assay_record(**changes) -> dict:
    record = {'module_id': '88', 'module_name': 'Nitrogen', 'assay_unit': 'PROMOTER', 'tested_loci': ['b1988'],
              'host': 'E. coli K-12 MG1655', 'measured_outcome': 'fixture outcome',
              'reference_id': 'PMID:37713610', 'supporting_text': 'fixture text'}
    record.update(changes)
    return record


@pytest.fixture
def setup(tmp_path):
    """Return (config path, cache dir, assay path) for an offline fixture client."""
    assays = tmp_path / 'assays.yaml'
    assays.write_text(yaml.safe_dump({'dataset': 'e_coli/precise1k', 'records': []}))
    entry = fixture_entry(assays)
    config = tmp_path / 'config.yaml'
    config.write_text(yaml.safe_dump({'mappings': [entry]}))
    seed_cache(tmp_path / 'cache', entry)
    return config, tmp_path / 'cache', assays


def client_for(setup) -> IModulonDBClient:
    config, cache, _ = setup
    return IModulonDBClient(cache, config=config, offline=True)


def test_config_pins_precise1k_and_replaces_unverified_legacy_entry():
    entry = real_entry()
    assert entry['available'] and entry['canonical_organism'] == 'ECOLI'
    assert entry['doi'] == '10.1093/nar/gkad750'
    assert len(entry['source_commit']) == 40
    assert {'data_files/M.csv', 'data_files/A.csv'} <= set(entry['source_sha256'])
    assert 'NCBITaxon:83333' in entry['review_taxon_ids']
    mappings = yaml.safe_load(CONFIG.read_text())['mappings']
    assert not any(m['dataset'] == 'precise456' for m in mappings)


@pytest.mark.parametrize('code', ['ECOLI', 'e_coli', 'precise1k', 'NCBITaxon:511145'])
def test_dataset_codes_resolve(code):
    assert IModulonDBClient(config=CONFIG).get_organism_by_code(code)['dataset'] == 'precise1k'


def test_fixture_import_passes_source_checks(setup):
    data = client_for(setup).load_dataset('ECOLI')
    modules = {m['module_id']: m for m in data['modules']}
    assert set(modules) == {'88', '152'}
    assert modules['88']['name'] == 'Nitrogen' and modules['88']['source_member_count'] == 32
    assert all(m['threshold_check'] == 'passed' for m in modules.values())
    assert all(m['evidence_basis'] == 'expression_association_only' for m in modules.values())


def test_pinned_checksum_mismatch_fails(setup):
    config, _, _ = setup
    loaded = yaml.safe_load(config.read_text())
    loaded['mappings'][0]['source_sha256']['data_files/M.csv'] = '0' * 64
    config.write_text(yaml.safe_dump(loaded))
    with pytest.raises(ImportErrorDetail, match='Pinned checksum mismatch'):
        client_for(setup).load_dataset('ECOLI')


def test_yrhb_memberships_and_activities_match_published_tables(setup):
    result = client_for(setup).summarize('ECOLI', 'yrhB', repo_root=REPO, top_activities=2)
    assert result['identity']['accession'] == 'P46857'
    assert result['identity']['normalized_loci'] == ['b3446']
    assert result['review_context'][0]['path'] == 'genes/ECOLI/yrhB/yrhB-ai-review.yaml'
    memberships = {m['module_id']: m for m in result['gene_memberships']}
    assert memberships['88']['weight'] == pytest.approx(0.17109, abs=1e-5)
    assert memberships['88']['threshold'] == pytest.approx(0.06127, abs=1e-5)
    assert memberships['152']['weight'] == pytest.approx(0.06256, abs=1e-5)
    top = memberships['88']['highest_activity_samples']
    assert [s['sample_id'] for s in top] == ['p1k_00031', 'p1k_00032']
    assert top[0]['activity'] == pytest.approx(21.10, abs=0.01)
    assert top[0]['Nitrogen Source (g/L)'] == 'glutamine(2)'
    assert top[0]['Strain'] == 'MG1655'
    assert result['assigned_modules'] == []


@pytest.mark.parametrize('query', ['yrhB', 'b3446', 'B3446', 'P46857'])
def test_identifier_forms_resolve_to_one_accession(setup, query):
    identity = client_for(setup).summarize('ECOLI', query, repo_root=REPO)['identity']
    assert identity['accession'] == 'P46857'


@pytest.mark.parametrize('query', ['ntrC', 'glnG', 'b3868', 'P0AFB8'])
def test_regulator_synonym_assigns_ntrc_module(setup, query):
    result = client_for(setup).summarize('ECOLI', query, repo_root=REPO)
    assert result['identity']['accession'] == 'P0AFB8'
    assert [m['name'] for m in result['assigned_modules']] == ['NtrC-3']
    assert result['assigned_modules'][0]['matched_regulator_tokens'] == ['NtrC']


def test_unreviewed_gene_keeps_source_locus_as_identity(setup):
    result = client_for(setup).summarize('ECOLI', 'nac', repo_root=REPO)
    assert result['identity']['accession'] == 'b1988'
    assert result['review_context'] == []
    assert [m['name'] for m in result['assigned_modules']] == ['Nitrogen']


def test_assay_records_attach_to_their_module(setup):
    _, _, assays = setup
    assays.write_text(yaml.safe_dump({'dataset': 'e_coli/precise1k', 'records': [assay_record()]}))
    client = client_for(setup)
    modules = {m['module_id']: m for m in client.load_dataset('ECOLI')['modules']}
    assert modules['88']['evidence_basis'] == 'assay_recorded'
    assert modules['88']['assay_records'][0]['assay_unit'] == 'PROMOTER'
    assert modules['152']['evidence_basis'] == 'expression_association_only'


@pytest.mark.parametrize('collection,message', [
    ({'dataset': 'p_putida/precise321', 'records': []}, 'not'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(module_name='NtrC-3')]}, 'unknown module'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(assay_unit='OPERON')]}, 'not a AssayUnitEnum value'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(host=None)]}, 'missing required host'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(supporting_text='')]}, 'missing required supporting_text'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(module_id=88)]}, 'expected a string'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(reference_id='38490991')]}, 'does not match'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(notes='x')]}, 'unknown slot'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(assay_unit='INDIVIDUAL_GENE', tested_loci=[])]}, 'needs tested_loci'),
    ({'dataset': 'e_coli/precise1k', 'records': [assay_record(tested_loci=['yrhB'])]}, 'source locus tags'),
])
def test_invalid_assay_records_fail(collection, message):
    org = real_entry()
    with pytest.raises(ImportErrorDetail, match=message):
        check_assay_records(collection, org, {'88': {'name': 'Nitrogen'}, '152': {'name': 'NtrC-3'}})


def test_gene_set_assay_needs_no_loci():
    grouped = check_assay_records({'dataset': 'e_coli/precise1k',
                                   'records': [assay_record(assay_unit='GENE_SET', tested_loci=[])]},
                                  real_entry(), {'88': {'name': 'Nitrogen'}})
    assert grouped['88'][0]['assay_unit'] == 'GENE_SET'


def test_assay_files_conform_to_linkml_schema(tmp_path):
    from linkml.validator import validate

    schema = str(ROOT / 'src/ai_gene_review/schema/imodulon_assay.yaml')
    committed = yaml.safe_load((ROOT / real_entry()['assay_records_path']).read_text())
    assert not validate(committed, schema, 'ModuleAssayCollection').results
    good = {'dataset': 'e_coli/precise1k', 'records': [assay_record()]}
    assert not validate(good, schema, 'ModuleAssayCollection').results
    bad = {'dataset': 'e_coli/precise1k', 'records': [assay_record(assay_unit='OPERON')]}
    assert validate(bad, schema, 'ModuleAssayCollection').results


def test_cli_writes_report_offline(setup, tmp_path):
    config, cache, _ = setup
    out = tmp_path / 'out'
    completed = subprocess.run(
        [sys.executable, '-m', 'ai_gene_review.imodulondb', 'ECOLI', 'yrhB', '--offline',
         '--config', str(config), '--cache-dir', str(cache), '--repo-root', str(REPO),
         '--output-dir', str(out), '--top-activities', '1'],
        capture_output=True, text=True, check=True)
    assert 'no_assigned_module' in completed.stdout
    report = (out / 'genes/ECOLI/yrhB/yrhB-imodulondb-comparison.md').read_text()
    assert 'Nitrogen (ID 88)' in report and 'p1k_00031' in report
    assert 'expression_association_only' in report and 'NCBITaxon:83333' in report
    data = json.loads((out / 'genes/ECOLI/yrhB/yrhB-imodulondb-comparison.json').read_text())
    assert data['identity']['accession'] == 'P46857'


def test_cli_reports_invalid_assay_file_without_traceback(setup, tmp_path):
    config, cache, assays = setup
    assays.write_text(yaml.safe_dump({'dataset': 'e_coli/precise1k', 'records': [assay_record(host=None)]}))
    completed = subprocess.run(
        [sys.executable, '-m', 'ai_gene_review.imodulondb', 'ECOLI', 'yrhB', '--offline', '--config', str(config),
         '--cache-dir', str(cache), '--repo-root', str(REPO), '--output-dir', str(tmp_path / 'out')],
        capture_output=True, text=True)
    assert completed.returncode == 2
    assert 'iModulon import failed: Invalid assay records' in completed.stderr
    assert 'Traceback' not in completed.stderr


def test_cli_offline_without_cache_fails_cleanly(tmp_path):
    completed = subprocess.run(
        [sys.executable, '-m', 'ai_gene_review.imodulondb', 'ECOLI', '--fetch', '--offline',
         '--cache-dir', str(tmp_path / 'empty')], capture_output=True, text=True)
    assert completed.returncode == 2
    assert 'Not cached in offline mode' in completed.stderr


@pytest.mark.integration
def test_full_pinned_dataset_reproduces_yrhb_lookup(tmp_path):
    """Downloads the pinned PRECISE-1K files (~25 MB) unless IMODULONDB_CACHE_DIR already holds them."""
    client = IModulonDBClient()
    data = client.load_dataset('ECOLI')
    assert len(data['modules']) == 201
    result = client.summarize('ECOLI', 'P46857', top_activities=2)
    memberships = {m['module_name']: m for m in result['gene_memberships']}
    assert set(memberships) == {'Nitrogen', 'NtrC-3'}
    assert [s['sample_id'] for s in memberships['Nitrogen']['highest_activity_samples']] == ['p1k_00031', 'p1k_00032']
