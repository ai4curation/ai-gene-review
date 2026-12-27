"""Summarize exactly the leaves classified by the family analysis."""
import csv
from collections import defaultdict
from functools import reduce
from pathlib import Path
from ai_gene_review.etl.panther_release import PantherRelease

REVIEW = Path(__file__).resolve().parent
release = PantherRelease(Path('.cache/panther_release/PANTHER19.0.sqlite'))
t = release.tree('PTHR46093')
members = defaultdict(list)
for leaf in t.leaves_below(t.an_of['PTN000582475']):
    members[t.subfamily_of[leaf]].append(leaf)
with (REVIEW/'classification.tsv').open() as stream:
    domains = {r[1]:r[5].split(',') for r in csv.reader(stream,delimiter='\t') if r[0]=='protein'}
print('parent', 'subfamily', 'leaves', 'MRCA','total descendants of MRCA','PF00887 present','no Pfam record',sep='\t')
for sf,leaves in sorted(members.items()):
    group = reduce(t.mrca,leaves)
    arch = [domains[t.leaf(n).accession] for n in leaves]
    print('PTN000582475',sf,len(leaves),t.ptn_of[group],len(t.leaves_below(group)),
          sum('PF00887' in x for x in arch),sum(x==['unavailable'] for x in arch),sep='\t')
