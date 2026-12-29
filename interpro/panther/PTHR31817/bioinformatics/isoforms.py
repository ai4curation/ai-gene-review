"""Connect the NCBI human TMCP2 isoform numbers with reviewed UniProt isoform accessions."""
import csv
import io
import re
import sys
from pathlib import Path
import requests
from Bio import SeqIO

record = Path("genes/human/MATCAP2/MATCAP2-uniprot.txt").read_text()
links = dict(re.findall(r"^DR   RefSeq; (NP_[\d.]+); [^\n]+\[(Q8NCT3-\d+)\]", record, re.M))
response = requests.get("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi",
                        params={"db": "protein", "id": ",".join(sorted(links)),
                                "rettype": "fasta", "retmode": "text"}, timeout=40)
response.raise_for_status()
proteins = {v.id: v for v in SeqIO.parse(io.StringIO(response.text), "fasta")}
if set(proteins) != set(links):
    raise ValueError("Incomplete RefSeq records")
out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
for accession, protein in sorted(proteins.items()):
    number = re.search(r"isoform (\d+) \[Homo sapiens\]", protein.description).group(1)
    seq = str(protein.seq)
    out.writerow(["RefSeq", accession, "NCBI isoform " + number, links[accession],
                  str(len(seq)) + " aa", "exon insert present" if "SINIMELTLQKYGSYEKFEQATGGSLLSKTRIWSHVRKYMMKEGCLGE" in seq else "exon insert absent"])
