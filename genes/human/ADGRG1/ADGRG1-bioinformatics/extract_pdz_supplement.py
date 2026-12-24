#!/usr/bin/env python3
"""Extract ADGRG1-specific cells from the pinned public PDZ supplement.

Requires the project's existing openpyxl and PyYAML dependencies; installs nothing.
The XLSX is processed in memory and never written. Existing outputs are protected.
"""
import argparse
import hashlib
import io
import json
import re
import urllib.request
import zipfile
from pathlib import Path

import openpyxl
import yaml

SOURCE_URL = 'https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-022-33018-0/MediaObjects/41467_2022_33018_MOESM4_ESM.xlsx'
SOURCE_SHA256 = 'ada912921164f0a79630c6a714b9ff264a7217ad3e646153ef498eb456206795'
SOURCE_BYTES = 12233560
UNIPROT_SHA256 = 'f8180f96a896142f6974d74c041f37d752cc9170819022b6f6f00d678b3e6de6'
PRIMARY_SHA256 = 'a8561380015e9e8bbc463d3e9efd1eff0e88d345d9bfea98e47b2bb94e6f698c'
MAX_DOWNLOAD = 25_000_000
MAX_OUTPUT = 5_000_000

def sha(data):
    return hashlib.sha256(data).hexdigest()

def cells(row):
    return {cell.coordinate: cell.value for cell in row if cell.value is not None}

def base_domain(name):
    return re.sub(r'[_-]\d.*$', '', str(name)).casefold()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    gene = Path(__file__).resolve().parent.parent
    parser.add_argument('--workbook', type=Path, help='Optional existing workbook; exact pinned hash is required')
    parser.add_argument('--review', type=Path, default=gene / 'ADGRG1-ai-review.yaml')
    parser.add_argument('--uniprot', type=Path, default=gene / 'ADGRG1-uniprot.txt')
    parser.add_argument('--primary-cache', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    outputs = [args.output_dir / 'pdz-supplement-evidence.json', args.output_dir / 'RESULTS.md']
    assert args.output_dir.is_dir() and not any(p.exists() for p in outputs), 'Use a new output directory/version'
    review_bytes = args.review.read_bytes()
    review = yaml.safe_load(review_bytes)
    accession = review['id'].split(':')[-1]
    symbol = review['gene_symbol']
    assert accession == 'Q9Y653' and symbol == 'ADGRG1'
    uniprot_bytes = args.uniprot.read_bytes()
    primary_bytes = args.primary_cache.read_bytes()
    assert sha(uniprot_bytes) == UNIPROT_SHA256 and sha(primary_bytes) == PRIMARY_SHA256
    uniprot = uniprot_bytes.decode()
    primary = primary_bytes.decode()
    native = []
    for index, annotation in enumerate(review['existing_annotations']):
        if annotation.get('original_reference_id') == 'PMID:36115835':
            assert annotation['term']['id'] == 'GO:0005515' and annotation['evidence_type'] == 'IPI'
            entities = annotation['supporting_entities']
            assert len(entities) == 1 and entities[0].startswith('UniProtKB:')
            native.append({'annotation_index': index, 'accession': entities[0].split(':')[1]})
    assert native and len({r['accession'] for r in native}) == len(native)
    names = {}
    for line_number, line in enumerate(uniprot.splitlines(), 1):
        match = re.search(r'Q9Y653; ([A-Z0-9]+): ([A-Za-z0-9]+);', line)
        if match:
            names[match.group(1)] = {'gene': match.group(2), 'line': line_number, 'text': line}
    assert all(r['accession'] in names for r in native)
    sequence = re.sub(r'[^A-Z]', '', uniprot.split('\nSQ ', 1)[1].split('\n', 1)[1].split('//', 1)[0])
    if args.workbook:
        assert args.workbook.stat().st_size <= MAX_DOWNLOAD
        payload = args.workbook.read_bytes()
    else:
        with urllib.request.urlopen(SOURCE_URL, timeout=30) as response:
            advertised = response.headers.get('Content-Length')
            assert advertised is None or int(advertised) <= MAX_DOWNLOAD
            payload = response.read(MAX_DOWNLOAD + 1)
    assert len(payload) == SOURCE_BYTES and sha(payload) == SOURCE_SHA256, 'Source version changed; do not silently update the pin'
    archive = zipfile.ZipFile(io.BytesIO(payload))
    assert sum(x.file_size for x in archive.infolist()) <= 250_000_000
    workbook = openpyxl.load_workbook(io.BytesIO(payload), read_only=True, data_only=True, keep_links=False)
    legend = [{'row': i, 'cells': cells(row)} for i, row in enumerate(workbook['Legend'].iter_rows(max_col=5), 1) if any(c.value is not None for c in row)]
    sheet = workbook['PDZ-PBM interactome']
    target_rows = []
    headers = {}
    for row_number, row in enumerate(sheet.iter_rows(max_col=39), 1):
        if row_number == 1:
            headers = cells(row)
        if row_number > 1 and row[2].value == accession:
            assert row[1].value == symbol
            target_rows.append({'row': row_number, 'cells': cells(row)})
    reference_mappings = []
    accessions = {r['accession'] for r in native}
    for row_number, row in enumerate(workbook['reference DMI interactome'].iter_rows(max_col=5), 1):
        if row[2].value in accessions and row[1].value == 'H. sapiens':
            reference_mappings.append({'row': row_number, 'cells': cells(row[:3])})
    workbook.close()
    threshold_quote = re.search(r'Based on these, we used σ.*?binding detection threshold at 2σ \(BI.*?\)\.', primary).group(0)
    threshold = float(re.search(r'BI\s*=\s*([0-9.]+)', threshold_quote).group(1))
    caution_quote = re.search(r'Yet the remaining 47,000 pairs.*?“non-interactions”\.', primary).group(0)
    singlicate_quote = re.search(r'In case of singlicate experiments,.*?DAPF experiments\)\.', primary).group(0)
    partners = []
    for entry in native:
        acc = entry['accession']
        name = names[acc]
        proofs = [r for r in reference_mappings if r['cells'].get('C' + str(r['row'])) == acc]
        aliases = {name['gene'].casefold()} | {base_domain(r['cells']['A' + str(r['row'])]) for r in proofs}
        matched = []
        for row in target_rows:
            number, c = row['row'], row['cells']
            if base_domain(c['A' + str(number)]) not in aliases:
                continue
            def value(column):
                return c.get(column + str(number))
            assert value('D') == value('E') == sequence[-10:]
            assert value('AG') == value('Q') and value('AH') == 'DAPF'
            quantified = value('AG') > 0
            assert (value('M') >= threshold) == quantified
            matched.append({'row': number, 'domain_cell': 'A' + str(number), 'domain': value('A'), 'pKd_cell': 'AG' + str(number), 'pKd': value('AG'), 'normalized_BI_cell': 'M' + str(number), 'normalized_BI': value('M'), 'raw_BI_cell': 'J' + str(number), 'raw_BI': value('J'), 'replicate_count_cell': 'L' + str(number), 'replicate_count': value('L'), 'method_cell': 'AH' + str(number), 'method': value('AH'), 'quantification': 'quantified_composite_pKd' if quantified else 'zero_code_with_BI_below_threshold'})
        assert matched, 'Unmapped native partner: ' + acc
        partners.append({**entry, 'gene': name['gene'], 'native_uniprot_mapping': name, 'reference_DMI_mapping_rows': proofs, 'assayed_domains': matched, 'quantified_domain_count': sum(r['pKd'] > 0 for r in matched), 'zero_coded_domain_count': sum(r['pKd'] == 0 for r in matched)})
    quantified = [r for r in partners if r['quantified_domain_count']]
    zeros = [r for r in partners if not r['quantified_domain_count']]
    result = {'gene': symbol, 'accession': accession, 'source_url': SOURCE_URL, 'publisher_label': 'SupplementaryDataset1.xlsx', 'source_bytes': SOURCE_BYTES, 'source_sha256': SOURCE_SHA256, 'full_workbook_retained': False, 'read_mode': 'openpyxl read_only=True,data_only=True; no formula execution', 'input_hashes': {'review': sha(review_bytes), 'uniprot': UNIPROT_SHA256, 'primary_cache': PRIMARY_SHA256}, 'canonical_sequence_length': len(sequence), 'canonical_tail_10mer': sequence[-10:], 'sheet': 'PDZ-PBM interactome', 'headers': headers, 'target_rows': target_rows, 'legend': {'sheet': 'Legend', 'rows': legend, 'zero_codes_explicitly_defined': False}, 'primary_method_evidence': {'reference_id': 'PMID:36115835', 'cache_sha256': PRIMARY_SHA256, 'DAPF_BI_threshold': threshold, 'threshold_quote': threshold_quote, 'below_threshold_caution_quote': caution_quote, 'singlicate_uncertainty_quote': singlicate_quote}, 'partners': partners, 'summary': {'target_domain_rows': len(target_rows), 'target_positive_numeric_rows': sum(r['cells'].get('AG' + str(r['row']), 0) > 0 for r in target_rows), 'native_partners': len(partners), 'native_domain_rows': sum(len(r['assayed_domains']) for r in partners), 'partners_with_quantified_domains': len(quantified), 'partners_with_only_zero_codes': len(zeros), 'quantified_native_domains': sum(r['quantified_domain_count'] for r in partners), 'zero_coded_native_domains': sum(r['zero_coded_domain_count'] for r in partners)}, 'interpretation_limits': ['Zero-coded cells below the DAPF BI threshold are not negative binding assertions.', 'These are single-point peptide/domain holdup measurements converted to composite pKd, not replicated direct fluorescence-polarization Kd measurements.', 'The canonical C-terminal sequence match does not establish assays on every full-length isoform or a physiological receptor complex.', 'The source mapping and recovered evidence do not by themselves choose GO review actions; native review files are not edited.']}
    data = (json.dumps(result, indent=2) + '\n').encode()
    lines = ['# ADGRG1 PDZ supplement evidence', '', 'Recovered from [Supplementary Data 1](' + SOURCE_URL + ') of PMID:36115835. The full workbook is processed in memory and not retained.', '', '- Workbook: ' + str(SOURCE_BYTES) + ' bytes; SHA256 `' + SOURCE_SHA256 + '`.', '- Canonical Q9Y653 tail: `' + sequence[-10:] + '` (' + str(len(sequence)) + ' aa protein).', '- ' + str(len(target_rows)) + ' target domain rows; ' + str(sum(len(r['assayed_domains']) for r in partners)) + ' domain rows map to the ' + str(len(partners)) + ' native partners.', '- ' + str(len(quantified)) + ' partners have quantified domain values; ' + str(len(zeros)) + ' have only zero-coded, subthreshold domain cells.', '', 'The `Legend` defines DAPF as double-affinity-purified holdup with fluorescent readout and COMP as the affinity from the most reliable holdup method. It does not explicitly define zero coding. The cached primary methods set the DAPF BI detection threshold at ' + str(threshold) + '; the zero-coded matched rows have normalized BI below that threshold. The authors explicitly caution against treating below-threshold pairs as non-interactions.', '', '| Native row | Partner | Workbook domain: composite pKd (cell) |', '| --- | --- | --- |']
    lines.insert(8, '- Assayed peptide: `' + ', '.join(sorted({r['cells']['F' + str(r['row'])] for r in target_rows})) + '`.')
    lines.insert(12, 'Composite pKd is −log10(Kd in molar units); higher values indicate tighter binding.')
    lines.insert(13, '')
    for partner in partners:
        details = '; '.join(r['domain'] + ': ' + str(r['pKd']) + ' (`' + r['pKd_cell'] + '`)' for r in partner['assayed_domains'] if r['pKd'] > 0)
        if not details:
            details = 'Only zero-coded/subthreshold values (' + str(len(partner['assayed_domains'])) + ' tested domains); see JSON coordinates'
        lines.append('| ' + str(partner['annotation_index']) + ' | ' + partner['gene'] + ' / ' + partner['accession'] + ' | ' + details + ' |')
    lines += ['', 'Each matched row uses the biotinylated canonical-tail peptide and DAPF, with one experiment recorded. The values are converted single-point holdup estimates, not replicated direct FP measurements. Domain/peptide binding does not establish full-length physiological complexes, universal isoform behavior, or a core receptor function.', '', 'The JSON preserves exact raw cell coordinates, all target rows, partner mappings from the pinned UniProt record and same-workbook human reference mappings, the relevant Legend cells and verbatim primary-method caveats. All-zero partners remain scientifically unresolved from this evidence alone. This extraction does not edit the review.', '', '## Reproduction', '', 'Use the existing project environment; no installation or database import is needed. Run this script with `--review`, `--uniprot`, `--primary-cache`, and a fresh `--output-dir`. Supply `--workbook` for an existing authorized local copy, or omit it for a bounded public HTTPS download. The workbook, UniProt and primary-cache hashes are checked before extraction. Output files are never overwritten.', '']
    markdown = '\n'.join(lines).encode()
    assert len(data) + len(markdown) <= MAX_OUTPUT
    with outputs[0].open('xb') as handle:
        handle.write(data)
    with outputs[1].open('xb') as handle:
        handle.write(markdown)
    print(json.dumps({'summary': result['summary'], 'outputs': [{'path': str(p), 'bytes': len(b), 'sha256': sha(b)} for p, b in zip(outputs, [data, markdown])]}))

if __name__ == '__main__':
    main()
