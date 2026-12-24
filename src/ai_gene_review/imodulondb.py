"""Import pinned iModulonDB exports without manufacturing regulatory evidence.

Published gene tables define membership. Named matrix columns and the published
per-module thresholds independently check those calls. Imported overlap metrics
refer to the source reference regulon, not to our review YAML.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

import openpyxl  # type: ignore[import-untyped]  # Upstream package has no bundled stubs.
import requests
import yaml
from linkml_runtime.utils.schemaview import SchemaView

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / 'src/ai_gene_review/data/imodulondb_organisms.yaml'
DEFAULT_LOCUS_PATTERN = r'PP_?\d{4,5}'
ASSAY_SCHEMA = ROOT / 'src/ai_gene_review/schema/imodulon_assay.yaml'


class ImportErrorDetail(ValueError):
    """Invalid, ambiguous or incompatible source data; do not produce success."""


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def json_text(value) -> str:
    return json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True, allow_nan=False) + '\n'


def normalize(value: str) -> str:
    value = value.strip()
    match = re.fullmatch(r'PP_?(\d{4,5})', value, re.I)
    return f'pp_{match[1]}' if match else value.casefold()


def optional_number(value, *, integer=False):
    if value is None or str(value).strip() in {'', 'NA', 'NaN', 'nan', 'null'}:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ImportErrorDetail(f'Invalid numerical value: {value!r}') from exc
    if not math.isfinite(number):
        raise ImportErrorDetail(f'Nonfinite numerical value: {value!r}')
    if integer and not number.is_integer():
        raise ImportErrorDetail(f'Expected integer, got {value!r}')
    return int(number) if integer else number


def csv_rows(data: bytes, required: set[str]) -> list[dict]:
    reader = csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    if len(reader.fieldnames or []) != len(set(reader.fieldnames or [])):
        raise ImportErrorDetail('Duplicate CSV headers')
    if not required <= set(reader.fieldnames or []):
        raise ImportErrorDetail(f'Missing CSV columns: {sorted(required - set(reader.fieldnames or []))}')
    rows = list(reader)
    if any(None in row for row in rows):
        raise ImportErrorDetail('CSV row contains extra fields')
    return rows


def unique_rows(rows: list[dict], key: str) -> dict[str, dict]:
    result = {}
    for row in rows:
        value = str(row[key])
        if not value or value in result:
            raise ImportErrorDetail(f'Empty or duplicate {key}: {value!r}')
        result[value] = row
    return result


def locus_pattern(org: dict) -> str:
    """Regular expression for the dataset's source locus tags.

    >>> locus_pattern({'locus_pattern': r'b\\d{4}'})
    'b\\\\d{4}'
    >>> bool(re.fullmatch(locus_pattern({}), 'PP_3159'))
    True
    """
    return org.get('locus_pattern', DEFAULT_LOCUS_PATTERN)


def review_taxa(org: dict) -> set[str]:
    """Taxa whose gene reviews may be joined to this dataset.

    The dataset taxon itself, plus any broader taxon the reviews use (E. coli
    reviews use K-12, NCBITaxon:83333, for an MG1655 compendium).

    >>> sorted(review_taxa({'taxon_id': 'NCBITaxon:511145', 'review_taxon_ids': ['NCBITaxon:83333']}))
    ['NCBITaxon:511145', 'NCBITaxon:83333']
    """
    return {org['taxon_id'], *org.get('review_taxon_ids', [])}


def parse_uniprot_gene_names(text: str) -> list[str]:
    """Gene name, synonyms and ordered locus names from a UniProt flat file's GN lines.

    >>> parse_uniprot_gene_names('ID   X\\nGN   Name=glnG {ECO:0000303}; Synonyms=glnT, ntrC;\\nGN   OrderedLocusNames=b3868, JW3839;\\n')
    ['glnG', 'glnT', 'ntrC', 'b3868', 'JW3839']
    """
    gn = ' '.join(line[5:] for line in text.splitlines() if line.startswith('GN   '))
    names = []
    for field in gn.split(';'):
        key, _, values = field.partition('=')
        if key.strip() in {'Name', 'Synonyms', 'OrderedLocusNames', 'ORFNames'}:
            for value in re.sub(r'\{[^}]*\}', '', values).split(','):
                if value.strip():
                    names.append(value.strip())
    return names


def load_reviews(root: Path, org: dict) -> list[tuple[Path, dict, str, str | None]]:
    """(path, review, accession, taxon) for every gene review of the dataset's organism."""
    result = []
    for path in sorted((root / 'genes' / org['canonical_organism']).glob('*/*-ai-review.yaml')):
        review = yaml.load(path.read_text(), Loader=yaml.CSafeLoader)
        result.append((path, review, str(review.get('id', '')).removeprefix('UniProtKB:'),
                       (review.get('taxon') or {}).get('id')))
    return result


def review_uniprot_identities(root: Path, org: dict, reviews: list[tuple[Path, dict, str, str | None]]) -> list[dict]:
    """Accession identities from the UniProt files beside taxon-matched gene reviews.

    Each row has the keys of a UniProt metadata TSV (`Entry`, `Gene Names`,
    `Protein names`) and the path of the flat file it came from.
    """
    rows = []
    for path, _, accession, taxon in reviews:
        uniprot = path.with_name(path.name.replace('-ai-review.yaml', '-uniprot.txt'))
        if not uniprot.exists() or taxon not in review_taxa(org):
            continue
        text = uniprot.read_text()
        match = re.search(r'^DE   RecName: Full=([^;{]+)', text, re.M)
        rows.append({'Entry': accession,
                     'Gene Names': ' '.join(parse_uniprot_gene_names(text)),
                     'Protein names': match[1].strip() if match else None,
                     'path': uniprot.relative_to(root).as_posix()})
    return rows


def regulator_tokens(expression: str | None) -> list[str]:
    # Preserve the expression separately; these tokens do not change its logic.
    # Hyphens and digits remain part of names (e.g. GltR-II, MetR-I).
    return [x.strip() for x in re.split(r'\s+(?:and|or)\s+|[+/]', expression or '') if x.strip()]


class SourceCache:
    def __init__(self, directory: Path, offline: bool = False):
        self.directory = directory
        self.directory.mkdir(parents=True, exist_ok=True)
        self.offline = offline
        self.records: dict[str, dict] = {}

    def get(self, url: str) -> bytes:
        key = hashlib.sha256(url.encode()).hexdigest()
        path = self.directory / key
        provenance = path.with_suffix('.json')
        if path.exists() != provenance.exists():
            raise ImportErrorDetail(f'Incomplete cache entry for {url}; remove it and retry')
        if path.exists():
            record = json.loads(provenance.read_text())
            data = path.read_bytes()
            if record['url'] != url or record['sha256'] != digest(data):
                raise ImportErrorDetail(f'Cache integrity failure: {url}')
        else:
            if self.offline:
                raise ImportErrorDetail(f'Not cached in offline mode: {url}')
            response = requests.get(url, timeout=(15, 120))
            response.raise_for_status()
            data = response.content
            record = {'url': url, 'sha256': digest(data), 'bytes': len(data),
                      'retrieved_utc': datetime.now(timezone.utc).isoformat()}
            temporary = path.with_suffix('.tmp')
            temporary.write_bytes(data)
            temporary.replace(path)
            provenance.write_text(json_text(record))
        self.records[url] = record
        return data


def parse_module_table(data: bytes) -> dict[str, dict]:
    rows = csv_rows(data, {'k', 'name', 'regulator_readable', 'n_genes', 'precision', 'recall'})
    unique_rows(rows, 'name')
    modules = {}
    for key, row in unique_rows(rows, 'k').items():
        count = optional_number(row['n_genes'], integer=True)
        if count is None or count < 0:
            raise ImportErrorDetail(f'Invalid membership size for module {key}')
        modules[key] = {
            'module_id': key, 'name': row['name'], 'regulator_expression': row['regulator_readable'] or None,
            'regulator_tokens': regulator_tokens(row['regulator_readable']), 'source_member_count': count,
            'function': row.get('function') or None, 'category': row.get('category') or None,
            'source_reference_regulon_metrics': {k: optional_number(row.get(k)) for k in ('precision', 'recall', 'exp_var')},
            'membership_basis': 'published_gene_table',
        }
    return modules


def parse_members(data: bytes) -> list[dict]:
    # A membership-only CSV legitimately lacks weights; do not invent them.
    rows = csv_rows(data, {'locus', 'gene_name', 'gene_product'})
    unique_rows(rows, 'locus')
    return sorted([{'locus': r['locus'], 'gene_name': r['gene_name'] or None,
                    'gene_product': unquote(r['gene_product']) or None,
                    'weight': optional_number(r.get('gene_weight'))} for r in rows], key=lambda r: r['locus'])


def parse_thresholds(data: bytes) -> dict[str, float | None]:
    rows = csv_rows(data, {''})
    if rows and len(rows[0]) != 2:
        raise ImportErrorDetail('Threshold table must have one ID and one value column')
    result = {}
    for key, row in unique_rows(rows, '').items():
        value = optional_number(next(v for k, v in row.items() if k != ''))
        if value is not None and value < 0:
            raise ImportErrorDetail(f'Negative threshold for {key}')
        result[key] = value
    return result


def check_matrix(data: bytes, modules: dict[str, dict], thresholds: dict) -> dict:
    reader = csv.DictReader(io.StringIO(data.decode('utf-8-sig')))
    headers = reader.fieldnames or []
    if not headers or len(set(headers)) != len(headers) or set(headers[1:]) != set(modules):
        raise ImportErrorDetail('M-matrix named columns do not exactly match source module IDs')
    if set(thresholds) != set(modules):
        raise ImportErrorDetail('Threshold IDs do not exactly match source module IDs')
    member_maps = {k: {r['locus']: r for r in m['members']} for k, m in modules.items()}
    selected: dict[str, set[str]] = {k: set() for k in modules}
    seen = set()
    for row in reader:
        locus = row[headers[0]]
        if not locus or locus in seen or None in row:
            raise ImportErrorDetail(f'Empty/duplicate matrix locus or malformed row: {locus}')
        seen.add(locus)
        for key in modules:
            weight = optional_number(row[key])
            threshold = thresholds[key]
            if weight is not None and threshold is not None and abs(weight) > threshold:
                selected[key].add(locus)
            member = member_maps[key].get(locus)
            if member is not None and member['weight'] is not None:
                if weight is None or not math.isclose(weight, member['weight'], rel_tol=1e-9, abs_tol=1e-12):
                    raise ImportErrorDetail(f'Member weight differs from named M column: {key}/{locus}')
    for key, module in modules.items():
        published = set(member_maps[key])
        if not published <= seen:
            raise ImportErrorDetail(f'Module {key} has members absent from M')
        if len(published) != module['source_member_count']:
            raise ImportErrorDetail(f'Published member-count mismatch for module {key}')
        if thresholds[key] is not None and selected[key] != published:
            raise ImportErrorDetail(f'Threshold membership differs from published table for {key}: '
                                    f'only_threshold={sorted(selected[key]-published)}, only_table={sorted(published-selected[key])}')
        module['threshold'] = thresholds[key]
        module['threshold_check'] = 'passed' if thresholds[key] is not None else 'unavailable'
    return {'matrix_gene_count': len(seen), 'module_count': len(modules), 'named_column_check': 'passed',
            'member_count_check': 'passed', 'measured_weight_check': 'passed'}


def parse_supplement(data: bytes) -> tuple[dict, list[dict], list[dict]]:
    workbook = openpyxl.load_workbook(io.BytesIO(data), read_only=True, data_only=True)
    def rows(sheet, first_name, required):
        iterator = workbook[sheet].iter_rows(values_only=True)
        headers = list(next(iterator))
        headers[0] = first_name
        if not required <= set(headers):
            raise ImportErrorDetail(f'Missing required headers in {sheet}')
        return [dict(zip(headers, r)) for r in iterator if r[0] is not None]
    try:
        module_rows = rows('4-iM table', 'name', {'name', 'regulator', 'imodulon_size'})
        stats = {}
        for name, row in unique_rows(module_rows, 'name').items():
            stats[name] = {k: optional_number(row.get(k), integer=k in {'TP', 'regulon_size', 'imodulon_size'})
                           for k in ['pvalue', 'qvalue', 'precision', 'recall', 'f1score', 'TP', 'regulon_size', 'imodulon_size']}
        gene_rows = rows('2-Gene table', 'locus_tag', {'locus_tag', 'gene_name', 'accession', 'uniprot'})
        genes = [{k: r[k] for k in ('locus_tag', 'gene_name', 'accession', 'uniprot')} for r in gene_rows]
        trn_rows = rows('3-TRN', 'regulator_name', {'regulator_name', 'regulator_id', 'evidence'})
        identities = sorted({(str(r['regulator_name']), str(r['regulator_id'] or '')) for r in trn_rows})
        return stats, genes, [{'name': n, 'locus': locus} for n, locus in identities]
    finally:
        workbook.close()


def schema_errors(value, schema: SchemaView, class_name: str, where: str = '') -> list[str]:
    """Check a YAML object against a LinkML class: required, unknown and string-typed
    slots, enum values, patterns and nested classes. Uses only linkml-runtime.

    >>> schema = SchemaView(str(ASSAY_SCHEMA))
    >>> schema_errors({'dataset': 'e_coli/precise1k', 'records': [{'module_id': 88}]}, schema, 'ModuleAssayCollection')[:2]
    ['records[0].module_id: expected a string, got 88', 'records[0]: missing required module_name']
    """
    if not isinstance(value, dict):
        return [f'{where or class_name}: expected a mapping']
    slots = {s.name: s for s in schema.class_induced_slots(class_name)}
    errors = [f'{where}{key}: unknown slot' for key in value if key not in slots]
    for name, slot in slots.items():
        path = f'{where}{name}'
        if value.get(name) in (None, '', []):
            if slot.required:
                errors.append(f'{where.rstrip(".") or class_name}: missing required {name}')
            continue
        items = value[name] if slot.multivalued else [value[name]]
        if slot.multivalued and not isinstance(items, list):
            errors.append(f'{path}: expected a list')
            continue
        for index, item in enumerate(items):
            label = f'{path}[{index}]' if slot.multivalued else path
            if slot.range in schema.all_classes():
                errors += schema_errors(item, schema, slot.range, f'{label}.')
            elif not isinstance(item, str):
                errors.append(f'{label}: expected a string, got {item!r}')
            elif slot.range in schema.all_enums() and item not in schema.get_enum(slot.range).permissible_values:
                errors.append(f'{label}: {item!r} is not a {slot.range} value')
            elif slot.pattern and not re.search(slot.pattern, item):
                errors.append(f'{label}: {item!r} does not match {slot.pattern}')
    return errors


def check_assay_records(collection: dict, org: dict, modules: dict[str, dict]) -> dict[str, list[dict]]:
    """Check curated assay records against the dataset and group them by module ID.

    >>> org = {'imodulondb_code': 'e_coli', 'dataset': 'precise1k', 'locus_pattern': r'b\\d{4}'}
    >>> record = {'module_id': '88', 'module_name': 'Nitrogen', 'assay_unit': 'PROMOTER',
    ...           'tested_loci': ['b3446'], 'host': 'E. coli K-12', 'measured_outcome': 'reporter',
    ...           'reference_id': 'PMID:1', 'supporting_text': 'quote'}
    >>> grouped = check_assay_records({'dataset': 'e_coli/precise1k', 'records': [record]}, org,
    ...                               {'88': {'name': 'Nitrogen'}})
    >>> [r['assay_unit'] for r in grouped['88']]
    ['PROMOTER']
    """
    errors = schema_errors(collection, SchemaView(str(ASSAY_SCHEMA)), 'ModuleAssayCollection')
    if errors:
        raise ImportErrorDetail('Invalid assay records: ' + '; '.join(errors))
    expected = f'{org["imodulondb_code"]}/{org["dataset"]}'
    if collection.get('dataset') != expected:
        raise ImportErrorDetail(f'Assay records are for {collection.get("dataset")!r}, not {expected!r}')
    grouped: dict[str, list[dict]] = {}
    for record in collection.get('records') or []:
        module = modules.get(record['module_id'])
        if module is None or module['name'] != record['module_name']:
            raise ImportErrorDetail(f'Assay record names an unknown module: {record["module_id"]} {record["module_name"]}')
        loci = record.get('tested_loci') or []
        if record['assay_unit'] != 'GENE_SET' and not loci:
            raise ImportErrorDetail(f'{record["assay_unit"]} assay on module {record["module_id"]} needs tested_loci')
        if any(not re.fullmatch(locus_pattern(org), locus) for locus in loci):
            raise ImportErrorDetail(f'Tested loci must be source locus tags: {loci}')
        grouped.setdefault(record['module_id'], []).append(record)
    return grouped


def attach_assay_records(org: dict, modules: dict[str, dict]) -> None:
    """Attach curated assay records; a module without one is expression association only."""
    grouped: dict[str, list[dict]] = {}
    if org.get('assay_records_path'):
        path = ROOT / org['assay_records_path']
        grouped = check_assay_records(yaml.safe_load(path.read_text()), org, modules)
    for key, module in modules.items():
        module['assay_records'] = grouped.get(key, [])
        module['evidence_basis'] = 'assay_recorded' if module['assay_records'] else 'expression_association_only'


def parse_activities(matrix: bytes, samples: bytes, module_ids: set[str], sample_fields: list[str]) -> dict:
    """Check the activity matrix (modules x samples) against the module and sample tables.

    Returns `{'samples': {sample_id: metadata}, 'activities': {module_id: {sample_id: value}}}`;
    only the configured `sample_fields` are kept.

    >>> fields = ['condition', 'Strain']
    >>> table = parse_activities(b',p1,p2\\n7,2.5,-1\\n', b',condition,Strain\\np1,wt_gln,MG1655\\np2,wt_glc,MG1655\\n',
    ...                          {'7'}, fields)
    >>> [(s['sample_id'], s['activity'], s['condition']) for s in ranked_activities(table, '7')]
    [('p1', 2.5, 'wt_gln'), ('p2', -1.0, 'wt_glc')]
    """
    sample_rows = unique_rows(csv_rows(samples, {'', *sample_fields}), '')
    reader = csv.DictReader(io.StringIO(matrix.decode('utf-8-sig')))
    headers = reader.fieldnames or []
    if not headers or len(set(headers)) != len(headers):
        raise ImportErrorDetail('Activity matrix has empty or duplicate sample columns')
    if not set(headers[1:]) <= set(sample_rows):
        raise ImportErrorDetail(f'Activity samples missing from sample table: {sorted(set(headers[1:]) - set(sample_rows))[:5]}')
    activities: dict[str, dict[str, float | None]] = {}
    for row in reader:
        key = row[headers[0]]
        if key in activities or None in row:
            raise ImportErrorDetail(f'Duplicate or malformed activity row: {key}')
        activities[key] = {sample: optional_number(row[sample]) for sample in headers[1:]}
    if set(activities) != module_ids:
        raise ImportErrorDetail('Activity matrix rows do not exactly match source module IDs')
    return {'samples': {sample: {field: sample_rows[sample][field] or None for field in sample_fields}
                        for sample in headers[1:]},
            'activities': activities}


def ranked_activities(table: dict, module_id: str) -> list[dict]:
    """One module's measured activities joined to sample metadata, highest first."""
    measured = [(sample, value) for sample, value in table['activities'][module_id].items() if value is not None]
    return [{'sample_id': sample, 'activity': value, **table['samples'][sample]}
            for sample, value in sorted(measured, key=lambda item: item[1], reverse=True)]


def default_cache_dir() -> Path:
    """Raw-download cache: `IMODULONDB_CACHE_DIR` if set (share it across checkouts), else `.cache/imodulondb`."""
    return Path(os.environ.get('IMODULONDB_CACHE_DIR') or '.cache/imodulondb')


class IModulonDBClient:
    def __init__(self, cache_dir=None, *, config=CONFIG, offline=False):
        cache_dir = default_cache_dir() if cache_dir is None else cache_dir
        self.cache = SourceCache(Path(cache_dir), offline)
        self.config = Path(config)
        self.organisms = yaml.safe_load(self.config.read_text())['mappings']
        self.loaded = {}

    def get_organism_by_code(self, code: str) -> dict:
        hits = [o for o in self.organisms if code.casefold() in {str(x).casefold() for x in [o['canonical_organism'], o['imodulondb_code'], o['taxon_id'], *o.get('aliases', [])]}]
        if len(hits) != 1:
            raise ImportErrorDetail(f'Unknown or ambiguous organism: {code}')
        if not hits[0]['available']:
            raise ImportErrorDetail(hits[0].get('unavailable_reason', 'Dataset not configured'))
        return hits[0]

    def source_file(self, org: dict, path: str, requested: list[str] | None = None) -> bytes:
        """Fetch one file of the pinned source directory, checking any configured SHA-256."""
        commit = org['source_commit']
        if not re.fullmatch('[0-9a-f]{40}', commit):
            raise ImportErrorDetail('Source must be pinned to a full commit SHA')
        url = f'https://raw.githubusercontent.com/{org["source_repo"]}/{commit}/{org["source_directory"]}/{path}'
        if requested is not None:
            requested.append(url)
        data = self.cache.get(url)
        expected = org.get('source_sha256', {}).get(path)
        if expected is not None and digest(data) != expected:
            raise ImportErrorDetail(f'Pinned checksum mismatch for {path}: expected {expected}, got {digest(data)}')
        return data

    def load_dataset(self, organism_code: str) -> dict:
        org = self.get_organism_by_code(organism_code)
        key = org['canonical_organism']
        if key in self.loaded:
            return self.loaded[key]
        requested: list[str] = []
        def get(path):
            return self.source_file(org, path, requested)
        table = get('data_files/iM_table.csv')
        modules = parse_module_table(table)
        thresholds = parse_thresholds(get('data_files/M_thresholds.csv'))
        matrix = get('data_files/M.csv')
        metadata = get('dataset_meta.csv')
        def load_members(item):
            module_id, module = item
            module['members'] = parse_members(get(f'iModulon_files/{module_id}/{module_id}_gene_table.csv'))
        with ThreadPoolExecutor(max_workers=6) as executor:
            list(executor.map(load_members, modules.items()))
        checks = check_matrix(matrix, modules, thresholds)
        source_genes: list[dict] = []
        source_identities: list[dict] = []
        if org.get('supplement_url'):
            url = org['supplement_url']
            requested.append(url)
            stats, source_genes, source_identities = parse_supplement(self.cache.get(url))
            if set(stats) != {m['name'] for m in modules.values()}:
                raise ImportErrorDetail('Supplement/dashboard module names differ')
            for module in modules.values():
                source = stats[module['name']]
                if source['imodulon_size'] != module['source_member_count']:
                    raise ImportErrorDetail(f'Supplement/dashboard count mismatch: {module["name"]}')
                for field in ['precision', 'recall']:
                    a, b = source[field], module['source_reference_regulon_metrics'][field]
                    if (a is None) != (b is None) or (a is not None and not math.isclose(a, b, abs_tol=1e-12)):
                        raise ImportErrorDetail(f'Supplement/dashboard {field} mismatch: {module["name"]}')
                module['source_reference_regulon_metrics'].update(source)
            checks['supplement_named_join_check'] = 'passed'
        attach_assay_records(org, modules)
        data = {'organism': org, 'modules': list(modules.values()), 'checks': checks,
                'dataset_metadata_csv': metadata.decode(), 'source_gene_identities': source_genes,
                'source_regulator_identities': source_identities,
                'source_manifest': {url: self.cache.records[url] for url in sorted(set(requested))},
                'importer_sha256': digest(Path(__file__).read_bytes())}
        self.loaded[key] = data
        return data

    def export_dataset(self, code: str, destination: Path) -> dict:
        data = self.load_dataset(code)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / 'dataset.json').write_text(json_text(data))
        with (destination / 'memberships.tsv').open('w', newline='') as handle:
            fields = ['module_id', 'module_name', 'locus', 'gene_name', 'weight', 'membership_basis', 'threshold']
            writer = csv.DictWriter(handle, fieldnames=fields, delimiter='\t', lineterminator='\n')
            writer.writeheader()
            for module in data['modules']:
                for member in module['members']:
                    writer.writerow({'module_id': module['module_id'], 'module_name': module['name'],
                                     **{k: member[k] for k in ['locus', 'gene_name', 'weight']},
                                     'membership_basis': module['membership_basis'], 'threshold': module['threshold']})
        (destination / 'manifest.json').write_text(json_text({
            'source_manifest': data['source_manifest'], 'checks': data['checks'],
            'importer_sha256': data['importer_sha256'],
            'outputs': {n: digest((destination / n).read_bytes()) for n in ['dataset.json', 'memberships.tsv']},
        }))
        return data

    def activity_table(self, organism_code: str) -> dict:
        """Checked activity matrix and sample metadata, fetched on demand (see `parse_activities`)."""
        data = self.load_dataset(organism_code)
        org = data['organism']
        if not org.get('activity_matrix'):
            raise ImportErrorDetail(f'No activity matrix configured for {org["dataset"]}')
        key = ('activities', org['canonical_organism'])
        if key not in self.loaded:
            requested: list[str] = []
            self.loaded[key] = parse_activities(self.source_file(org, org['activity_matrix'], requested),
                                                self.source_file(org, org['sample_table'], requested),
                                                {m['module_id'] for m in data['modules']}, org['sample_fields'])
            data['source_manifest'].update({url: self.cache.records[url] for url in requested})
        return self.loaded[key]

    def summarize(self, organism_code: str, query: str, *, repo_root=ROOT, top_activities: int = 0) -> dict:
        """Report a gene's memberships, the modules assigned to it as regulator, and optionally
        the samples with the highest and lowest activity for each module it belongs to."""
        data = self.load_dataset(organism_code)
        identity, reviews, input_hashes, source_names = resolve_identity(data, query, Path(repo_root))
        assigned = []
        memberships = []
        if identity['status'] == 'resolved':
            for module in data['modules']:
                matched = sorted(n for n in module['regulator_tokens'] if normalize(n) in source_names)
                if matched:
                    assigned.append({**module, 'matched_regulator_tokens': matched})
                for member in module['members']:
                    if normalize(member['locus']) in identity['normalized_loci']:
                        memberships.append({'module_id': module['module_id'], 'module_name': module['name'],
                                            'weight': member['weight'], 'threshold': module['threshold'],
                                            'regulator_expression': module['regulator_expression'],
                                            'evidence_basis': module['evidence_basis'],
                                            'assay_records': module['assay_records']})
        if top_activities > 0 and memberships:
            table = self.activity_table(organism_code)
            for membership in memberships:
                ranked = ranked_activities(table, membership['module_id'])
                membership['highest_activity_samples'] = ranked[:top_activities]
                membership['lowest_activity_samples'] = ranked[::-1][:top_activities]
        return {'query': query, 'identity': identity, 'review_context': reviews,
                'assigned_modules': assigned, 'gene_memberships': memberships,
                'assignment_status': 'assigned_modules_found' if assigned else 'no_assigned_module' if identity['status'] == 'resolved' else identity['status'],
                'target_comparison_status': 'not_performed_no_structured_curated_target_set',
                'organism': data['organism'], 'source_checks': data['checks'],
                'input_sha256': input_hashes, 'source_manifest': data['source_manifest'],
                'importer_sha256': data['importer_sha256']}

    def compare_with_review(self, organism_code: str, gene_symbol: str, output_dir=Path('.'),
                            top_activities: int = 0, repo_root=ROOT) -> dict:
        result = self.summarize(organism_code, gene_symbol, repo_root=repo_root, top_activities=top_activities)
        name = result['identity'].get('report_name') or gene_symbol
        if not re.fullmatch(r'[A-Za-z0-9_.-]+', name):
            raise ImportErrorDetail('Unsafe report name')
        folder = Path(output_dir) / 'genes' / result['organism']['canonical_organism'] / name
        folder.mkdir(parents=True, exist_ok=True)
        write_report(result, folder / f'{name}-imodulondb-comparison.md')
        (folder / f'{name}-imodulondb-comparison.json').write_text(json_text(result))
        return result


def resolve_identity(dataset: dict, query: str, root: Path) -> tuple[dict, list[dict], dict, set[str]]:
    """Resolve an accession, source locus or gene name to one protein in the dataset.

    Identities come from a configured UniProt metadata TSV (KT2440), from the UniProt
    files beside the organism's gene reviews (E. coli: b-numbers are OrderedLocusNames),
    or from source loci alone. Source loci without an accession keep the locus as key.
    """
    org = dataset['organism']
    pattern = locus_pattern(org)
    taxa = review_taxa(org)
    metadata_path = root / org.get('metadata_path', '')
    proteins: dict[str, dict] = {}
    loci: dict[str, set[str]] = {}
    aliases: dict[str, set[str]] = {}
    review_data = load_reviews(root, org)
    hashes = {}
    def add(index, key, accession):
        if key:
            index.setdefault(normalize(str(key)), set()).add(accession)
    if org.get('metadata_path'):
        hashes[org['metadata_path']] = digest(metadata_path.read_bytes())
        # The repository proteome snapshot is TSV, unlike source dashboard CSVs.
        with metadata_path.open() as handle:
            for row in csv.DictReader(handle, delimiter='\t'):
                if 'NCBITaxon:' + row['Organism (ID)'] != org['taxon_id']:
                    raise ImportErrorDetail('Metadata taxon does not match requested dataset')
                accession = row['Entry']
                if accession in proteins:
                    raise ImportErrorDetail('Duplicate metadata accession')
                proteins[accession] = row
                for name in row['Gene Names'].split():
                    add(aliases, name, accession)
                    if re.fullmatch(pattern, name, re.I):
                        add(loci, name, accession)
    else:
        if org.get('identity_source') == 'review_uniprot_files':
            for row in review_uniprot_identities(root, org, review_data):
                accession = row['Entry']
                if accession in proteins:
                    continue  # Two review folders for one accession share an identity.
                proteins[accession] = row
                for name in row['Gene Names'].split():
                    add(aliases, name, accession)
                    if re.fullmatch(pattern, name, re.I):
                        add(loci, name, accession)
        # Source loci without a reviewed accession keep the locus as their key; this
        # cannot certify a reference-proteome accession join.
        for module in dataset['modules']:
            for member in module['members']:
                locus = member['locus']
                key = next(iter(loci[normalize(locus)])) if len(loci.get(normalize(locus), ())) == 1 else locus
                if key == locus:
                    proteins.setdefault(locus, {'Entry': locus, 'Gene Names': locus, 'Protein names': member['gene_product']})
                    add(loci, locus, locus)
                add(aliases, member['gene_name'], key)
    for path, review, accession, taxon in review_data:
        if accession in proteins and taxon in taxa:
            add(aliases, review.get('gene_symbol'), accession)
    # Authoritative source regulator-to-locus mapping, retaining multiple loci.
    regulator_aliases: dict[str, set[str]] = {}
    for record in dataset['source_regulator_identities']:
        matches = loci.get(normalize(record['locus']), set())
        for accession in matches:
            add(regulator_aliases, record['name'], accession)
    for row in dataset['source_gene_identities']:
        for accession in loci.get(normalize(row['locus_tag']), set()):
            # Source gene-table aliases are secondary to source TRN regulator IDs.
            if normalize(str(row['gene_name'] or '')) not in regulator_aliases:
                add(aliases, row['gene_name'], accession)
    for name, values in regulator_aliases.items():
        aliases.setdefault(name, set()).update(values)
    query_key = normalize(query)
    if query in proteins:
        hits, method = {query}, 'accession'
    elif re.fullmatch(pattern, query, re.I):
        hits, method = loci.get(query_key, set()), 'locus'
    elif re.fullmatch(r'(?:[OPQ][0-9][A-Z0-9]{3}[0-9]|[A-NR-Z][0-9](?:[A-Z][A-Z0-9]{2}[0-9]){1,2})', query):
        hits, method = set(), 'accession'
    else:
        hits, method = aliases.get(query_key, set()), 'alias'
    if len(hits) > 1:
        raise ImportErrorDetail(f'Ambiguous identifier {query}: {sorted(hits)}; use accession or locus')
    if not hits:
        # A module label is not sufficient to claim a regulator identity.
        return {'status': 'outside_reference_or_unresolved', 'query': query, 'report_name': query,
                'mapping_method': method, 'normalized_loci': []}, [], hashes, set()
    accession = next(iter(hits))
    protein = proteins[accession]
    locus_set = {key for key, values in loci.items() if accession in values}
    context = []
    for path, review, review_accession, taxon in review_data:
        if review_accession == accession and taxon in taxa:
            relative = path.relative_to(root).as_posix()
            hashes[relative] = digest(path.read_bytes())
            if protein.get('path'):
                hashes[protein['path']] = digest((root / protein['path']).read_bytes())
            rows = review.get('existing_annotations') or []
            context.append({'path': relative, 'gene_symbol': review.get('gene_symbol'),
                            'declared_status': review.get('status'), 'annotation_rows': len(rows),
                            'pending_rows': sum(not (r.get('review') or {}).get('action') or (r.get('review') or {}).get('action') == 'PENDING' for r in rows),
                            'validation_status': 'not_run'})
    # Only unambiguous source regulator aliases can assign a module to a protein.
    source_names = {name for name, values in regulator_aliases.items() if values == {accession}}
    if not dataset['source_regulator_identities']:
        source_names = {name for name, values in aliases.items() if values == {accession}}
    name = context[0]['gene_symbol'] if len(context) == 1 else protein['Gene Names'].split()[0] if protein['Gene Names'] else accession
    # Avoid colliding output directories for nonunique symbols such as csrA/fur.
    if aliases.get(normalize(name), set()) != {accession}:
        name = accession
    return {'status': 'resolved', 'accession': accession, 'metadata_names': protein['Gene Names'],
            'protein_name': protein['Protein names'], 'normalized_loci': sorted(locus_set),
            'mapping_method': method, 'report_name': name}, context, hashes, source_names


def write_report(result: dict, path: Path) -> None:
    identity = result['identity']
    lines = [f'# {result["query"]}: iModulon evidence summary', '',
             f'Dataset: {result["organism"]["dataset"]}; identity status: **{identity["status"]}**; '
             f'assignment status: **{result["assignment_status"]}**.', '',
             'Published module membership is expression association. It does not establish direct '
             'targets, activation/repression, ligand specificity or GO annotation validity. '
             'Source overlap metrics describe the authors’ reference regulon, not this gene review.', '',
             'A module without an assay record is expression association only.', '',
             '## Identity and review context', '',
             f'- Accession/locus key: {identity.get("accession", "unresolved")}.',
             f'- Metadata names: {identity.get("metadata_names", "unavailable")}.',
             f'- Source locus keys: {", ".join(identity["normalized_loci"]) or "unavailable"}.',
             f'- Mapping method: {identity["mapping_method"]}.']
    for review in result['review_context']:
        lines.append(f'- Read `{review["path"]}`: declared status {review["declared_status"]}; '
                     f'{review["annotation_rows"]} annotation rows; {review["pending_rows"]} pending; validation not run.')
    if not result['review_context']:
        lines.append('- No accession/taxon-matched review context loaded.')
    if result['organism'].get('strain_relationship'):
        lines.append(f'- Strain relationship: {result["organism"]["strain_relationship"]}')
    lines += ['', 'No structured curated target set was supplied, so target-overlap comparison '
              'was not performed. No GO edits are generated.', '', '## Published regulator assignments', '']
    if not result['assigned_modules']:
        lines += ['No module assignment resolved. This is not negative evidence of TF function.', '']
    for module in result['assigned_modules']:
        lines += [f'### {module["name"]} (source ID {module["module_id"]})', '',
                  f'Regulator expression: {module["regulator_expression"]} '
                  f'(matched on {", ".join(module["matched_regulator_tokens"])}). '
                  f'Published members: **{len(module["members"])}**. Threshold: {module["threshold"]}. '
                  f'Membership check: {module["threshold_check"]}. '
                  f'Evidence basis: {module["evidence_basis"]}.', '',
                  '| Source reference-regulon metric | Value |', '|---|---:|']
        for field, value in module['source_reference_regulon_metrics'].items():
            lines.append(f'| {field} | {"unavailable" if value is None else value} |')
        lines += ['', '| Locus | Gene | Measured weight |', '|---|---|---:|']
        for member in module['members']:
            lines.append(f'| {member["locus"]} | {member["gene_name"] or ""} | {"unavailable" if member["weight"] is None else member["weight"]} |')
        lines.append('')
    lines += ['## Membership of the queried gene', '',
              'This is separate from which module(s) the regulator is assigned to.', '']
    for membership in result['gene_memberships']:
        lines.append(f'- {membership["module_name"]} (ID {membership["module_id"]}): weight {membership["weight"]}; '
                     f'threshold {membership["threshold"]}; regulator {membership["regulator_expression"] or "unassigned"}; '
                     f'evidence basis {membership["evidence_basis"]}.')
        for record in membership['assay_records']:
            lines.append(f'  - {record["assay_unit"]} assay in {record["host"]} ({record["reference_id"]}): '
                         f'{record["measured_outcome"]}; tested loci {", ".join(record.get("tested_loci") or []) or "not listed"}.')
    if not result['gene_memberships']:
        lines.append('- No membership resolved; this does not exclude regulatory activity.')
    for membership in result['gene_memberships']:
        if 'highest_activity_samples' not in membership:
            continue
        lines += ['', f'### Activity of {membership["module_name"]} (ID {membership["module_id"]})', '',
                  'Activity is in the fitted model\'s units. Read the condition against its study control '
                  'before drawing a conclusion.', '',
                  '| Rank | Sample | Activity | Study | Condition | Strain | Carbon | Nitrogen | Supplement |',
                  '|---|---|---:|---|---|---|---|---|---|']
        for rank, samples in (('highest', membership['highest_activity_samples']), ('lowest', membership['lowest_activity_samples'])):
            for sample in samples:
                lines.append(f'| {rank} | {sample["sample_id"]} | {sample["activity"]:.2f} | {sample["study"] or ""} | '
                             f'{sample["condition"] or ""} | {sample["Strain"] or ""} | {sample["Carbon Source (g/L)"] or ""} | '
                             f'{sample["Nitrogen Source (g/L)"] or ""} | {sample["Supplement"] or ""} |')
    lines += ['', '## Provenance', '',
              f'- Source commit: `{result["organism"]["source_commit"]}`.',
              f'- Source publication: https://doi.org/{result["organism"]["doi"]}',
              '- Companion JSON records source checks, identity inputs and measured values, with source URLs/checksums inline or linked by source_manifest_path.', '']
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text('\n'.join(lines))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('organism', nargs='?')
    parser.add_argument('gene', nargs='?')
    parser.add_argument('--cache-dir', type=Path, default=None,
                        help='Raw-download cache (default: $IMODULONDB_CACHE_DIR or .cache/imodulondb)')
    parser.add_argument('--output-dir', type=Path, default=Path('.'))
    parser.add_argument('--export-dataset', type=Path, help='Write all source modules and membership records')
    parser.add_argument('--offline', action='store_true')
    parser.add_argument('--config', type=Path, default=CONFIG, help='Dataset configuration YAML')
    parser.add_argument('--repo-root', type=Path, default=ROOT, help='Repository whose genes/ reviews give context')
    parser.add_argument('--fetch', action='store_true',
                        help='Download and check every pinned source file, including activities, then stop')
    parser.add_argument('--top-activities', type=int, default=0,
                        help='For each module the gene belongs to, list the N highest- and lowest-activity samples')
    parser.add_argument('--list-organisms', action='store_true')
    args = parser.parse_args()
    try:
        client = IModulonDBClient(args.cache_dir, config=args.config, offline=args.offline)
        if args.list_organisms:
            for org in client.organisms:
                print(f'{org["canonical_organism"]}: {org["dataset"]} ({"available" if org["available"] else "not configured"})')
            return
        if not args.organism or not (args.gene or args.export_dataset or args.fetch):
            parser.error('Provide organism and gene, or organism with --export-dataset or --fetch')
        if args.fetch:
            data = client.load_dataset(args.organism)
            if data['organism'].get('activity_matrix'):
                client.activity_table(args.organism)
            print(f'Cached and checked {len(data["source_manifest"])} source files for '
                  f'{data["organism"]["dataset"]} in {client.cache.directory}')
        if args.export_dataset:
            data = client.export_dataset(args.organism, args.export_dataset)
            print(f'Exported {len(data["modules"])} modules; source membership checks passed')
        if args.gene:
            result = client.compare_with_review(args.organism, args.gene, args.output_dir, args.top_activities,
                                                args.repo_root)
            print(f'{result["query"]}: {result["assignment_status"]}; {len(result["assigned_modules"])} assigned modules')
    except (ImportErrorDetail, requests.RequestException, OSError) as exc:
        print(f'iModulon import failed: {exc}', file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == '__main__':
    main()
