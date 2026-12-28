"""List current reviewed UniProt entries carrying a PTHR46093 cross-reference."""
import sys
import requests

params={'query':'reviewed:true AND xref:panther-PTHR46093','fields':'accession,gene_primary,organism_id,xref_panther','format':'tsv','size':500}
r=requests.get('https://rest.uniprot.org/uniprotkb/search',params=params,timeout=45)
r.raise_for_status()
lines=r.text.splitlines()
if r.links.get('next') or len(lines)-1!=int(r.headers['x-total-results']):
    raise ValueError('Incomplete UniProt roster')
sys.stdout.write('\n'.join(lines)+'\n')
