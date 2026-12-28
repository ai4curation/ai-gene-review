"""Resolve each leaf of the release-19 SF34 branch against its current UniProt record."""
import csv
from pathlib import Path

import requests
from ai_gene_review.etl.panther_release import PantherRelease


directory = Path(__file__).resolve().parent
release = PantherRelease(Path('.cache/panther_release/PANTHER19.0.sqlite'))
tree = release.tree('PTHR24214')
family = 'PTHR24214:SF34'
leaves = [n for n in tree.leaves_below(tree.root) if tree.subfamily_of[n] == family]
ancestor = leaves[0]
for leaf in leaves[1:]:
    ancestor = tree.mrca(ancestor, leaf)
for leaf in tree.leaves_below(ancestor):
    if tree.subfamily_of[leaf] != family:
        raise ValueError('SF34 is not a pure release clade')
accessions = {tree.leaf(leaf).accession for leaf in leaves}
query = ' OR '.join('accession:' + a for a in sorted(accessions))
response = requests.get('https://rest.uniprot.org/uniprotkb/search',
                        params={'query': query, 'format': 'json', 'size': 100}, timeout=45)
response.raise_for_status()
records = {p['primaryAccession']: p for p in response.json()['results']}
with (directory / 'prickle.tsv').open('w') as out:
    writer = csv.writer(out, delimiter='\t', lineterminator='\n')
    writer.writerow(['release branch', 'release subfamily', 'leaf', 'species', 'accession',
                     'current record', 'current PANTHER', 'current Pfam'])
    for leaf in sorted(leaves, key=lambda n: tree.leaf(n).accession):
        member = tree.leaf(leaf)
        record = records.get(member.accession, {})
        xrefs = record.get('uniProtKBCrossReferences', [])
        def ids(database):
            return ','.join(sorted(x['id'] for x in xrefs if x['database'] == database)) or 'none'
        writer.writerow([tree.ptn_of[ancestor], family, tree.ptn_of[leaf], member.organism,
                         member.accession, record.get('uniProtkbId', 'not returned'), ids('PANTHER'), ids('Pfam')])
