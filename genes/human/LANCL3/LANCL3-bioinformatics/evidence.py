"""Report the two InterPro2GO mappings, aligned active-site positions, and HPA ICC data."""
from pathlib import Path
import subprocess
from xml.etree import ElementTree as ET
from bs4 import BeautifulSoup

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices

ROOT = Path(__file__).resolve().parents[2]
MAPPINGS = "https://current.geneontology.org/ontology/external2go/interpro2go"
HPA = "https://www.proteinatlas.org/ENSG00000147036.xml"
for line in subprocess.check_output(["curl", "-fsSL", "--retry", "2", MAPPINGS]).decode().splitlines():
    if line.startswith(("InterPro:IPR007822 ", "InterPro:IPR012341 ")):
        print(line)

# Sites defined for human LANCL2 in the structural and activity study PMID:33932340.
sites = [(264, "putative proton donor"), (321, "zinc ligand"), (367, "zinc ligand"), (368, "zinc ligand"),
         (22, "GSH pocket"), (362, "GSH pocket"), (409, "GSH pocket"), (412, "GSH pocket"),
         (419, "GSH pocket")]
seqs = [str(SeqIO.read(ROOT / name / f"{name}-uniprot.txt", "swiss").seq) for name in ("LANCL2", "LANCL3")]
aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                               open_gap_score=-10, extend_gap_score=-0.5)
aln = aligner.align(*seqs)[0]
lookup = {i+1: j+1 for i,j in zip(*aln.indices) if i >= 0 and j >= 0}
for pos, role in sites:
    partner = lookup.get(pos)
    residue = f"{seqs[1][partner-1]}{partner}" if partner else "gap"
    print(f"Global alignment | LANCL2 {seqs[0][pos-1]}{pos} | LANCL3 {residue} | {role}")

record = SeqIO.read(ROOT / "LANCL3/LANCL3-uniprot.txt", "swiss")
for variant in record.features:
    if variant.type == "VAR_SEQ":
        start = int(variant.location.start) + 1
        end = int(variant.location.end)
        print(f"UniProt Q6ZV70 | {variant.id} | {start}..{end} | {variant.qualifiers['note']}")

entry = ET.fromstring(subprocess.check_output(["curl", "-fsSL", "--retry", "2", HPA])).find("entry")
print("HPA | LANCL3 |", entry.findtext("cellExpression/summary"), "|",
      entry.findtext("cellExpression/verification"))
for antibody in entry.findall("antibody"):
    for assay in antibody.findall("cellExpression/subAssay"):
        data = []
        for measurement in assay.findall("data"):
            loci = [location.text for location in measurement.findall("location")]
            data.append(measurement.findtext("cellLine") + ": " + ", ".join(loci))
        print("HPA | LANCL3 |", antibody.attrib["id"], "|", assay.findtext("verification"),
              "|", " | ".join(data))
        for image in assay.findall("image"):
            if image.get("description"):
                print("HPA |", antibody.attrib["id"], "|", image.get("description"))


inventory = "https://www.broadinstitute.org/files/shared/metabolism/mitocarta/human.mitocarta3.0.html"
dom = BeautifulSoup(subprocess.check_output(["curl", "-fsSL", "--retry", "2", inventory]), "html.parser")
rows = [row.select("td,th") for row in dom.select("tr")]
assert rows[0][0].get_text(strip=True) == "Symbol"
symbols = [row[0].get_text(strip=True) for row in rows[1:] if row]
assert "MRPL12" in symbols
print(f"MitoCarta3.0 | human inventory | {len(symbols)} entries | LANCL3: {symbols.count('LANCL3')} | "
      f"MRPL12: {symbols.count('MRPL12')}")
