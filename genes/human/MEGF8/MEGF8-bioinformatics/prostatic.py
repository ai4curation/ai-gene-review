"""Find human MEGF8 by accession in the authors' EPS-urine exosome workbook."""
from io import BytesIO
import requests
from requests.adapters import HTTPAdapter
from openpyxl import load_workbook

name = 'NIHMS502285-supplement-Supplemental_Table_2.xlsx'
url = 'https://www.ebi.ac.uk/biostudies/files/S-EPMC3773505/' + name
session = requests.Session()
session.mount('https://', HTTPAdapter(max_retries=3))
response = session.get(url,timeout=25)
response.raise_for_status()
sheet = load_workbook(BytesIO(response.content), read_only=True, data_only=True)['SI Table 2']
matches = [(n, row) for n, row in enumerate(sheet.values,1) if row[0]=='Q7Z7M0']
(number,row),=matches
print('PMID:23533145',sheet.title,number,*row[:3],sep='\t')
