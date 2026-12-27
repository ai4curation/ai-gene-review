"""Identify deposited human polypeptides in the native MMM composite reconstruction."""
import csv
import re
import sys
from pathlib import Path
import requests

entry = '9qru'
base = 'https://www.ebi.ac.uk/pdbe/api'
r=requests.get(f'{base}/pdb/entry/molecules/{entry}',timeout=25)
r.raise_for_status()
lines=Path(__file__).resolve().parents[1].joinpath('MEGF8-uniprot.txt').read_text().splitlines()
reference,=[line for line in lines if line.startswith('DR   PDB; '+entry.upper()+';')]
region=re.search(r'B=(\d+-\d+)',reference).group(1)
out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow(['entry','chain','molecule','deposited length','organism','MEGF8 UniProt interval'])
for entity in sorted(r.json()[entry],key=lambda item:item['entity_id']):
    if entity['molecule_type']!='polypeptide(L)':
        continue
    for chain in entity['in_chains']:
        out.writerow([entry.upper(),chain,'|'.join(entity['molecule_name']),entity['length'],
            ','.join(s['organism_scientific_name'] for s in entity['source']),region if chain=='B' else 'n/a'])
