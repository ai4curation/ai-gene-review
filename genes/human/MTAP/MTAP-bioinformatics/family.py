"""Compare PTHR42679 release-19 leaves with human MTAP and current UniProtKB records."""
import csv
from collections import Counter
from pathlib import Path

import requests

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

HERE = Path(__file__).resolve().parent
FAMILY = 'PTHR42679'
# V233 and S178 are implicated in substrate specificity; D220/D222 contact adenine.
POSITIONS = (178, 220, 222, 233)
RECORDS = ('Q13126', 'Q07938', 'Q09816', 'Q97W94', 'Q5JEQ6', 'Q5JJB8', 'Q60367',
           'A0A2I3TEW5', 'A0A2I2YXF7', 'A0A2I3RZ89', 'A0A2I2Z2X2')


def rows():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    msa = release.alignment(FAMILY)
    seq = release.sequences(FAMILY)
    leaves = tree.leaves_below(tree.root)
    anchor = next(n for n in leaves if tree.leaf(n).accession == 'Q13126')
    embedding = embed_row(msa[anchor], seq[tree.nodes[anchor].long_id])
    cols = {p: column_of_position(embedding, p) for p in POSITIONS}
    if any(col is None for col in cols.values()):
        raise ValueError('Human site missing from the family profile')
    for sf in sorted({tree.subfamily_of[n] for n in leaves}):
        ns = [n for n in leaves if tree.subfamily_of[n] == sf]
        counts = []
        for p, c in cols.items():
            counts.append(f'{msa[anchor][c]}{p}=' + ','.join(
                f'{aa}:{count}' for aa, count in sorted(Counter(msa[n][c] for n in ns).items())))
        yield 'release alignment', sf, f'{len(ns)} leaves | ' + ' | '.join(counts)
    for n in sorted(leaves, key=lambda n: tree.leaf(n).accession):
        leaf = tree.leaf(n)
        residues = ' '.join(f'{p}:{msa[n][c]}' for p,c in cols.items())
        yield 'release leaf', leaf.accession, f'{leaf.organism} | {tree.ptn_of[n]} | {tree.subfamily_of[n]} | {residues}'
    for accession in RECORDS:
        r = requests.get(f'https://rest.uniprot.org/uniprotkb/{accession}.json', timeout=45)
        r.raise_for_status()
        entry = r.json()
        desc = entry['proteinDescription']
        name = (desc.get('recommendedName') or desc['submissionNames'][0])['fullName']['value']
        sf = sorted(x['id'] for x in entry['uniProtKBCrossReferences'] if x['database'] == 'PANTHER' and ':SF' in x['id'])
        yield 'UniProtKB', accession, ' | '.join([entry['organism']['scientificName'], name, ', '.join(sf), f"{entry['sequence']['length']} aa"])
        for item in entry.get('comments', []):
            if item['commentType'] == 'FUNCTION':
                for t in item['texts']:
                    yield 'UniProtKB function', accession, t['value']


if __name__ == '__main__':
    data = list(rows())
    with (HERE / 'family.tsv').open('w', newline='') as stream:
        writer = csv.writer(stream, delimiter='\t', lineterminator='\n')
        writer.writerow(('source','identifier','observation'))
        writer.writerows(data)
