"""Compare the edited Tulahuen CDS with the deposited and reviewed translations."""

from pathlib import Path

from Bio import SeqIO

here = Path(__file__).resolve().parent
mrna = SeqIO.read(here / "L22643.1.embl", "embl")
protein = SeqIO.read(here.parent / "COXII-uniprot.txt", "swiss")
source = next(feature for feature in mrna.features if feature.type == "source")
cds = next(feature for feature in mrna.features if feature.type == "CDS")
coding_sequence = cds.extract(mrna.seq)
table = int(cds.qualifiers["transl_table"][0])
translated = coding_sequence.translate(table=table, cds=True)
print(f"{mrna.id} strain = {source.qualifiers['strain'][0]}")
print(f"CDS {int(cds.location.start) + 1}..{int(cds.location.end)}, translation table {table}")
print(f"Position 186: {coding_sequence[185 * 3:186 * 3]} ({translated[185]})")
print(f"Protein length: {len(translated)} residues")
print(f"Matches {cds.qualifiers['protein_id'][0]}: {translated == cds.qualifiers['translation'][0]}")
print(f"Matches {protein.id}: {translated == protein.seq}")
