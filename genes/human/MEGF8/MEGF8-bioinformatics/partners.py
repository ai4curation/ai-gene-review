"""Report the two IntAct human pairs submitted from PMID:21078624."""
import csv
import sys
import requests

response = requests.post('https://www.ebi.ac.uk/intact/ws/interaction/list',
    params={'query':'Q7Z7M0','pageSize':100,'page':0,'draw':1},timeout=30)
response.raise_for_status()
records = response.json()
if records['recordsFiltered'] > len(records['data']):
    raise ValueError('Incomplete IntAct response')
out = csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow(['experiment','publication','interactor A','interactor B','detection method','host organism'])
for r in sorted(records['data'], key=lambda r:r['ac']):
    if str(r['publicationPubmedIdentifier'])!='21078624' or r['negative']:
        continue
    out.writerow([r['ac'],r['publicationPubmedIdentifier'],r['idA'],r['idB'],r['detectionMethod'],r.get('hostOrganism','')])
