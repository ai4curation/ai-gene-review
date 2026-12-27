"""Compare the cited historical receptor record with the local UniProt entry."""
import json
from io import StringIO
from os.path import commonprefix
from pathlib import Path
from urllib.request import urlopen

from Bio import SeqIO

historical_url = (
    "https://www.ncbi.nlm.nih.gov/sviewer/viewer.fcgi"
    "?db=protein&id=EAT35008.1&report=fasta&retmode=text"
)
with urlopen(historical_url, timeout=30) as response:
    historical = SeqIO.read(StringIO(response.read().decode()), "fasta")
entry_path = Path(__file__).resolve().parents[1] / "PK1-R-uniprot.txt"
current = SeqIO.read(entry_path, "swiss")
if historical.id != "EAT35008.1" or current.id != "A0A903UT81":
    raise ValueError("Unexpected input accession")
with urlopen("https://rest.uniprot.org/uniparc/UPI0000DAB4C4", timeout=30) as response:
    archive = json.load(response)
if archive["sequence"]["value"] != str(historical.seq):
    raise ValueError("Historical version differs from the archived sequence")
refseq_versions = {
    f"{xref['id']}.{xref['version']}"
    for xref in archive["uniParcCrossReferences"]
    if xref["database"] == "RefSeq" and xref.get("version")
}
print("RefSeq accession(s) for the historical sequence:", ", ".join(sorted(refseq_versions)))
prefix_length = len(commonprefix([str(historical.seq), str(current.seq)]))
helices = [f for f in current.features if f.type == "TRANSMEM"]
shared_helices = [f for f in helices if int(f.location.end) <= prefix_length]
print(f"{historical.id}: {len(historical.seq)} residues")
print(f"{current.id}: {len(current.seq)} residues")
print(f"Identical N-terminal residues: {prefix_length}")
print(f"Predicted helices inside the identical region: {len(shared_helices)}/{len(helices)}")
print("Helices (1-based, inclusive):", ", ".join(
    f"{int(f.location.start) + 1}-{int(f.location.end)}" for f in helices
))
