"""Extract PDLIM7 observations from published BioPlex, E-cadherin and Reactome records."""
import argparse
import csv
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import openpyxl
import requests


def fetch(name, url, cache):
    path = cache / name if cache else None
    if path and path.is_file():
        return path.read_bytes()
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    if path:
        path.write_bytes(response.content)
    return response.content


def bioplex(cache):
    releases = [
        ('28514442', '293T', 'BioPlex_interactionList_v4a.tsv'),
        ('33961781', '293T', 'BioPlex_293T_Network_10K_Dec_2019.tsv'),
        ('33961781', 'HCT116', 'BioPlex_HCT116_Network_5.5K_Dec_2019.tsv'),
    ]
    for pmid, cell, name in releases:
        data = fetch(name, 'https://bioplex.hms.harvard.edu/data/' + name, cache)
        pairs = list(csv.DictReader(data.decode().splitlines(), delimiter='\t'))
        for partner in ('O95817', 'Q99816'):
            scores = []
            for row in pairs:
                if {row['UniprotA'], row['UniprotB']} == {'Q9NR12', partner}:
                    scores.append(row.get('pInt') or row['p(Interaction)'])
            yield (f'PMID:{pmid}', name, cell, 'Q9NR12', partner,
                   f'{len(pairs)} edges', ','.join(scores) or 'no matching edge')


def junction(cache):
    name = 'NIHMS65306-supplement-Supplementary_Tables.zip'
    url = 'https://www.ebi.ac.uk/biostudies/files/S-EPMC4972397/' + name
    archive = ZipFile(BytesIO(fetch('S-EPMC4972397.zip', url, cache)))
    for table, sheet in [('S1', 'E-cad-BirA interactome'), ('S3', 'GFP fusing protein summary')]:
        workbook = openpyxl.load_workbook(
            BytesIO(archive.read(f'2005473_table {table}.xlsx')), read_only=True, data_only=True)
        rows = iter(workbook[sheet].values)
        header = next(rows)
        for index, row in enumerate(rows, 2):
            item = dict(zip(header, row))
            if item.get('Gene name', item.get('Gene names')) != 'PDLIM7':
                continue
            if table == 'S1':
                location = item['Protein IDs']
                measure = item['Functional category']
            else:
                location = item['Localization in MKN28']
                measure = f"{header[4]} = {row[4]}"
            yield ('PMID:25468996', f'{table}, {sheet}, row {index}', 'MKN28',
                   'PDLIM7', location, measure, item.get('Protein name', item.get('Protein names')))


def reactome(cache):
    import json
    for stable_id, fields in [('R-HSA-8855915', ['input', 'output']),
                              ('R-HSA-8855913', ['hasMember'])]:
        url = 'https://reactome.org/ContentService/data/query/' + stable_id
        data = json.loads(fetch(stable_id + '.json', url, cache))
        for field in fields:
            for obj in data[field]:
                if field == 'hasMember' and 'PDLIM7' not in obj['displayName']:
                    continue
                yield ('Reactome', stable_id, data['displayName'], field,
                       obj['stId'], obj['displayName'], obj['schemaClass'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, help='optional existing directory for downloaded inputs')
    args = parser.parse_args()
    with Path(__file__).with_name('pdlim7_datasets.tsv').open('w') as out:
        writer = csv.writer(out, delimiter='\t', lineterminator='\n')
        writer.writerow(('source', 'table or event', 'sample or event name', 'target or relation',
                         'partner, location or entity', 'population or observation', 'result'))
        for method in (bioplex, junction, reactome):
            writer.writerows(method(args.cache))
