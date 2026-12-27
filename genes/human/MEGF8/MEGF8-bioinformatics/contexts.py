"""Preserve conjunctions and alternatives on the six context-specific QuickGO annotations."""
from pathlib import Path
import sys
import csv
import requests
import json

s=requests.Session()
url='https://www.ebi.ac.uk/QuickGO/services/annotation/search'
r=s.get(url,params={'geneProductId':'UniProtKB:Q7Z7M0','limit':200},headers={'Accept':'application/json'},timeout=45)
r.raise_for_status()
data=r.json()
if data['numberOfHits']!=len(data['results']):
    raise ValueError('Incomplete QuickGO result')
ols='https://www.ebi.ac.uk/ols4/api/search'
terms={}
relations={}
def label_and_id(ontology, text, field):
    key=(ontology,text,field)
    if key not in terms:
        resp=s.get(ols,params={'q':text,'ontology':ontology,'queryFields':field,'exact':'true','rows':10},timeout=25)
        resp.raise_for_status()
        matches=resp.json()['response']['docs']
        names={(x['obo_id'],x['label']) for x in matches if x.get('obo_id') and (x['obo_id']==text or x['label'].lower()==text.lower())}
        if len(names)!=1:
            raise ValueError((text,names))
        terms[key]=names.pop()
    return terms[key]
w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
w.writerow(['QuickGO annotation','term','evidence','reference','context groups (OR between groups, AND within each)'])
for x in sorted(data['results'],key=lambda x:x['id']):
    if not x.get('extensions'):continue
    groups=[]
    for group in x['extensions']:
        atoms=[]
        for atom in group['connectedXrefs']:
            rel=atom['relation']
            if rel not in relations:
                relations[rel] = 'BFO:0000050' if rel == 'part_of' else label_and_id('ro',rel.replace('_',' '),'label')[0]
            tid=atom['db']+':'+atom['id']
            if atom['db']=='UniProtKB':
                resp=s.get('https://rest.uniprot.org/uniprotkb/'+atom['id']+'.json',timeout=20)
                resp.raise_for_status(); label=resp.json()['proteinDescription']['recommendedName']['fullName']['value']
            else:
                label=label_and_id(atom['db'].lower(),tid,'obo_id')[1]
            atoms.append({'predicate':relations[rel],'term':{'id':tid,'label':label}})
        groups.append(atoms)
    w.writerow([x['id'],x['goId'],x['goEvidence'],x['reference'],json.dumps(groups,ensure_ascii=False,separators=(',',':'))])
