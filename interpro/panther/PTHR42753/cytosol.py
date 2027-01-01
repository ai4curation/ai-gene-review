"""Locate E. coli ProS in the original cytosolic proteome, PMID:18304323, Table S2."""
import hashlib
import requests
import xlrd
url="https://pmc-oa-opendata.s3.amazonaws.com/PMC2292177.1/1471-2164-9-102-S2.xls"
reply=requests.get(url,timeout=60)
reply.raise_for_status()
print("Table S2 SHA-256",hashlib.sha256(reply.content).hexdigest(),sep="\t")
sheet=xlrd.open_workbook(file_contents=reply.content).sheet_by_name("Sheet1")
headers=sheet.row_values(0)
acc=headers.index("SwissProt accession")
matches=[i for i in range(1,sheet.nrows) if sheet.cell_value(i,acc)=="P16659"]
(i,)=matches
fields=["SwissProt ID","SwissProt accession","Observed parent ions","Protein score","Observable peptides"]
print("Ishihama Table S2",sheet.name,i+1,*(f"{k}={sheet.cell_value(i,headers.index(k))}" for k in fields),sep="\t")
