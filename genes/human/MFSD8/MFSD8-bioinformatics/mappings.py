"""Report source mappings and ARBA inputs that match human MFSD8."""
import csv
from pathlib import Path
import requests
from ai_gene_review.etl.arba import ARBARule
from ai_gene_review.etl.arba_match import UniProtFeatureClient, evaluate_rule

def fetch(url):
    response = requests.get(url, timeout=40)
    response.raise_for_status()
    return response

goa = Path(__file__).resolve().parents[1] / 'MFSD8-goa.tsv'
with goa.open() as stream:
    rows = list(csv.DictReader(stream, delimiter='\t'))
for mapping, prefixes in [('interpro2go', ('InterPro:IPR011701 ', 'InterPro:IPR020846 ')),
                          ('uniprotkb_sl2go', ('UniProtKB-SubCell:SL-0157 ', 'UniProtKB-SubCell:SL-0100 ',))]:
    lines = fetch('https://current.geneontology.org/ontology/external2go/'+mapping).text.splitlines()
    for prefix in prefixes:
        hits = [line for line in lines if line.startswith(prefix)]
        if not hits:
            raise ValueError(prefix)
        for line in hits:
            print(line)
protein = UniProtFeatureClient().proteins(['Q8NHS3'])['Q8NHS3']
rules = sorted({row['WITH/FROM'].split(':',1)[1] for row in rows if row['WITH/FROM'].startswith('ARBA:')})
for rule_id in rules:
    rule = ARBARule.from_json(fetch('https://rest.uniprot.org/arba/' + rule_id).json())
    result = evaluate_rule(rule, protein.features)
    if not result.matched:
        print(rule_id, protein.accession, 'no current match', result.closest_failure, sep='\t')
    for match in result.sets:
        if match.matched:
            conditions = []
            for test in match.conditions:
                cond = test.condition
                values = '|'.join(v.value for v in cond.values)
                conditions.append(f'{"NOT " if cond.is_negative else ""}{cond.condition_type}: {values}')
            print(rule_id, protein.accession, f'set {match.index}', ' AND '.join(conditions),sep='\t')
