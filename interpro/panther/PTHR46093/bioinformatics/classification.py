"""Compare release-19 trees with current UniProt classifications and domain architectures."""
import csv
from pathlib import Path
import sys

import requests
from ai_gene_review.etl.panther_release import PantherRelease

directory = Path(__file__).resolve().parents[1]
family = 'PTHR46093'
release = PantherRelease(Path('.cache/panther_release/PANTHER19.0.sqlite'))
tree = release.tree(family)
plant = tree.an_of['PTN000582475']
sample = {tree.leaf(n).accession for n in tree.leaves_below(plant)}
sample.update(tree.leaf(n).accession for n in tree.leaves_below(tree.root)
              if tree.subfamily_of[n] == family + ':SF16')
sample.update(['Q7Z7M0', 'P60882'])
writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
writer.writerow(['record', 'identifier', 'PANTHER 19 family and subfamily', 'release node', 'current PANTHER subfamily or descendants', 'Pfam domains or event'])
with (directory / f'{family}-paint.tsv').open() as source:
    nodes = sorted({r['node'] for r in csv.DictReader(source, delimiter='\t')})
for node in nodes:
    native_family, an = release.locate_node(node)
    native_tree = release.tree(native_family)
    writer.writerow(['PAINT', node, native_family, an, str(len(native_tree.leaves_below(an))), native_tree.nodes[an].event])
response = requests.get('https://rest.uniprot.org/uniprotkb/accessions',
    params={'accessions': ','.join(sorted(sample)), 'fields': 'accession,gene_primary,xref_panther,xref_pfam', 'format':'json','size':100},timeout=45)
response.raise_for_status()
if response.links.get('next'):
    raise ValueError('UniProt result is incomplete')
entries = {r['primaryAccession']:r for r in response.json()['results']}
for accession in sorted(sample):
    record = entries.get(accession)
    xrefs = record['uniProtKBCrossReferences'] if record else []
    def ids(db):
        return sorted(x['id'] for x in xrefs if x['database']==db)
    assignments = release.locate_accession(accession)
    for native_family, an in assignments:
        native_tree = release.tree(native_family)
        writer.writerow(['protein', accession, native_tree.subfamily_of[an], native_tree.ptn_of[an],
              ','.join(i for i in ids('PANTHER') if ':SF' in i) or 'unavailable',
              ','.join(ids('Pfam')) or 'unavailable'])
