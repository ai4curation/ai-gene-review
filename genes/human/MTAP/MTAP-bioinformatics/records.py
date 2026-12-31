"""Collect the database evidence and mapping provenance for human MTAP (Q13126)."""
import csv
from pathlib import Path
from xml.etree import ElementTree

import requests


def fetch(url):
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    return response


def salvage_term_history():
    url = 'https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0019509/history'
    term = fetch(url).json()['results'][0]
    for event in term['history']:
        if event['category'] == 'OBSOLETION' and event['action'] == 'Added':
            yield 'QuickGO history', ' | '.join([term['id'], term['name'], event['timestamp'], event['text']]), url

    url = 'https://data.pantherdb.org/ftp/downloads/paint/19.0/2026-01-05/IBD.gaf'
    with requests.get(url, stream=True, timeout=60) as response:
        response.raise_for_status()
        for line in response.iter_lines(chunk_size=128 * 1024):
            fields = line.decode().split('\t')
            if len(fields) >= 15 and fields[1] == 'PTN000224684' and fields[4] == 'GO:0019509':
                yield 'PAINT 2026-01-05', ' | '.join(fields[i] for i in (1, 4, 6, 7, 13)), url
                return
    raise ValueError('Archived MTA salvage assertion missing from the PAINT snapshot')


def records():
    url = 'https://www.ebi.ac.uk/QuickGO/services/ontology/go/terms/GO:0033353,GO:0071267,GO:0004645,GO:0017061'
    for term in fetch(url).json()['results']:
        yield 'QuickGO', f"{term['id']} | {term['name']} | {term['definition']['text']}", url

    yield from salvage_term_history()

    tables = {
        'interpro2go': {'InterPro:IPR000845', 'InterPro:IPR035994', 'InterPro:IPR018099', 'InterPro:IPR010044'},
        'ec2go': {'EC:2.4.2.28'},
        'uniprotkb_sl2go': {'UniProtKB-SubCell:SL-0086', 'UniProtKB-SubCell:SL-0191'},
    }
    for table, keys in tables.items():
        url = f'https://current.geneontology.org/ontology/external2go/{table}'
        for line in fetch(url).text.splitlines():
            if line.partition(' ')[0] in keys:
                yield table, line, url

    url = 'https://www.proteinatlas.org/ENSG00000099810.xml'
    atlas = ElementTree.fromstring(fetch(url).content)
    assay = atlas.find('./entry/cellExpression')
    yield 'HPA ICC/IF', assay.findtext('summary'), url
    yield 'HPA ICC/IF', 'Gene-level reliability: ' + assay.findtext('verification'), url
    for antibody in atlas.findall('./entry/antibody'):
        for sub in antibody.findall('./cellExpression/subAssay'):
            for img in sub.findall('image[@description]'):
                yield antibody.get('id'), img.get('description'), url
            for cell in sub.findall('data'):
                locations = ', '.join(item.text for item in cell.findall('location'))
                if locations:
                    yield antibody.get('id'), f"{cell.findtext('cellLine')}: {locations}", url

    for event in ('R-HSA-1237160', 'R-HSA-8950365'):
        url = f'https://reactome.org/ContentService/data/query/{event}'
        reaction = fetch(url).json()
        for field in ('input', 'output', 'catalystActivity'):
            names = ', '.join(item['displayName'] for item in reaction.get(field, []))
            if names:
                yield 'Reactome', f"{event} | {reaction['displayName']} | {field}: {names}", url

    url = 'https://rest.uniprot.org/uniprotkb/Q13126.json'
    entry = fetch(url).json()
    for comment in entry['comments']:
        if comment['commentType'] == 'CATALYTIC ACTIVITY':
            reaction = comment['reaction']
            refs = [xref['id'] for xref in reaction['reactionCrossReferences'] if xref['database'] == 'Rhea']
            yield 'UniProtKB', ' | '.join([*refs, reaction['ecNumber'], reaction['name']]), url

    # Preserve automatic rule conditions as provenance. Individual assays establish the function.
    for rule, endpoint in [('UR000337064', 'unirule'), ('ARBA00097995', 'arba')]:
        url = f'https://rest.uniprot.org/{endpoint}/{rule}.json'
        record = fetch(url).json()
        for block in [record['mainRule'], *record.get('otherRules', [])]:
            conditions = []
            for group in block.get('conditionSets', []):
                items = []
                for cond in group['conditions']:
                    values = ', '.join(v['value'] for v in cond.get('conditionValues', []))
                    if 'tag' in cond:
                        tag = cond['tag']
                        values = f"{tag['value']} {tag['pattern']}"
                    items.append(('NOT ' if cond['isNegative'] else '') + cond['type'] + (' ' + values if values else ''))
                conditions.append(' AND '.join(items))
            outputs = [v['dbReference']['id'] for v in block.get('annotations', [])
                       if v.get('dbReference', {}).get('database') == 'GO']
            if conditions and outputs:
                yield 'rule provenance', f"{rule} | {' OR '.join(conditions)} | {', '.join(outputs)}", url


if __name__ == '__main__':
    rows = list(records())
    with Path(__file__).with_name('records.tsv').open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(('source', 'record', 'url'))
        writer.writerows(rows)
