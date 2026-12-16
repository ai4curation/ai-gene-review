"""Print compact current InterPro domain evidence; do not overwrite retained sources."""
import datetime
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.request import urlopen

BASE = 'https://www.ebi.ac.uk/interpro/api/'

def read(path):
    with urlopen(BASE + path, timeout=60) as response:
        return json.load(response)


class DescriptionText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def main():
    protein = read('protein/uniprot/Q88JQ2/')['metadata']
    local = (Path(__file__).resolve().parents[1] / 'PP_2597-uniprot.txt').read_text()
    sequence = ''.join(line.strip().replace(' ', '') for line in local.split('SQ   SEQUENCE', 1)[1].splitlines()[1:] if line != '//')
    assert protein['accession'] == 'Q88JQ2'
    assert protein['source_organism']['taxId'] == '160488'
    assert protein['sequence'] == sequence, 'InterPro sequence differs from retained UniProt record'
    matches = read('entry/interpro/protein/uniprot/Q88JQ2/')
    assert matches['next'] is None, 'Pagination requires explicit handling'
    print('# PP_2597: InterPro match inspection\n')
    print('Retrieved:', datetime.datetime.now(datetime.timezone.utc).isoformat())
    print('\nProtein: Q88JQ2; taxon 160488; length', len(sequence))
    print('\nSequence SHA256:', hashlib.sha256(sequence.encode()).hexdigest())
    print('\nThe live InterPro sequence exactly matches the retained UniProt sequence.\n')
    print('| Entry | Type | Matched residues | Signature database |')
    print('| --- | --- | --- | --- |')
    for result in matches['results']:
        meta = result['metadata']
        protein_matches = [p for p in result['proteins'] if p['accession'].upper() == 'Q88JQ2']
        assert len(protein_matches) == 1
        spans = [f"{f['start']}–{f['end']}" for loc in protein_matches[0]['entry_protein_locations'] for f in loc['fragments']]
        print('|', meta['accession'], '|', meta['type'], '|', ', '.join(spans), '|', ', '.join(meta['member_databases']), '|')
    family = read('entry/interpro/IPR050109/')['metadata']
    assert family['accession'] == 'IPR050109'
    parser = DescriptionText()
    for paragraph in family['description']:
        parser.feed(paragraph['text'])
    print('\nIPR050109 family description:\n', ' '.join(' '.join(parser.parts).split()))
    print('\nSources:')
    for path in ['protein/uniprot/Q88JQ2/', 'entry/interpro/protein/uniprot/Q88JQ2/', 'entry/interpro/IPR050109/']:
        print('- ' + BASE + path)

if __name__ == '__main__':
    main()
