"""Extract the MEGF8 identification from the authors' urinary exosome dataset."""
import requests
from bs4 import BeautifulSoup

url='https://esbl.nhlbi.nih.gov/UrinaryExosomes/'
r=requests.get(url,timeout=30)
r.raise_for_status()
doc=BeautifulSoup(r.content,'html.parser')
for tr in doc.find_all('tr'):
    columns=[' '.join(c.stripped_strings) for c in tr.find_all('td',recursive=False)]
    if len(columns)==8 and columns[1]=='MEGF8':
        assert columns[7]=='2' and 'Large-scale proteomics and phosphoproteomics of urinary exosomes' in doc.get_text(' ',strip=True)
        print('PMID:19056867',columns[1],columns[3],columns[2]+' peptides','urinary exosomes',sep='\t')
        break
else:
    raise RuntimeError('No MEGF8 identification')
