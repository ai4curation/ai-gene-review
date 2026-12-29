"""Extract the MESP1 human ICC/IF results and its Ensembl mouse ortholog pair."""
import csv
from pathlib import Path
from xml.etree import ElementTree

import requests

HPA = 'https://www.proteinatlas.org/ENSG00000166823.xml'
ENSEMBL = 'https://rest.ensembl.org/homology/symbol/homo_sapiens/MESP1'


def location_rows():
    response = requests.get(HPA, timeout=40)
    response.raise_for_status()
    entry = ElementTree.fromstring(response.content).find('entry')
    assert entry.findtext('name') == 'MESP1'
    assay = entry.find('cellExpression[@technology="ICC/IF"]')
    yield ('HPA', 'MESP1', assay.findtext('summary') + ' Gene-level reliability: ' + assay.findtext('verification') + '.', HPA)
    for antibody in entry.findall('antibody'):
        for observation in antibody.findall('cellExpression/subAssay[@subtype="human cell lines"]/data'):
            for location in observation.findall('.//location'):
                yield ('HPA ICC/IF', antibody.get('id'), observation.findtext('cellLine') + ' | ' + location.text, HPA)


def orthology_rows():
    response = requests.get(ENSEMBL, params={'target_species':'mus_musculus', 'type':'orthologues', 'sequence':'none', 'content-type':'application/json'}, timeout=40)
    response.raise_for_status()
    for homology in response.json()['data'][0]['homologies']:
        src, dest = homology['source'], homology['target']
        yield ('Ensembl Compara', src['protein_id'], dest['protein_id'] + ' | ' + dest['species'] + ' | ' + homology['type'], response.url)


def matching_rule_input():
    url = 'https://rest.uniprot.org/arba/ARBA00028376.json'
    target_url = 'https://rest.uniprot.org/uniprotkb/Q9BRJ9.json'
    rule = requests.get(url, timeout=40)
    rule.raise_for_status()
    target = requests.get(target_url, timeout=40)
    target.raise_for_status()
    families = {x['id'] for x in target.json()['uniProtKBCrossReferences'] if x['database'] == 'FunFam'}
    for condition_set in rule.json()['mainRule']['conditionSets']:
        conditions = condition_set['conditions']
        if len(conditions) == 1 and conditions[0]['type'] == 'FunFam id' and not conditions[0]['isNegative']:
            for value in conditions[0]['conditionValues']:
                if value['value'] in families:
                    yield ('ARBA00028376 input', 'Q9BRJ9', 'FunFam id = ' + value['value'], url)


if __name__ == '__main__':
    with Path(__file__).with_name('records.tsv').open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(('source', 'record', 'observation', 'url'))
        writer.writerows(location_rows())
        writer.writerows(orthology_rows())
        writer.writerows(matching_rule_input())
