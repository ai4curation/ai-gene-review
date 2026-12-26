"""Report release-alignment residues at the zinc ligands in human CHURC1."""
from pathlib import Path
import re

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

family = "PTHR31931"
release = PantherRelease(Path(DEFAULT_DB))
tree = release.tree(family)
alignment = release.alignment(family)
record = Path("genes/human/CHURC1/CHURC1-uniprot.txt").read_text()
features = re.findall(r'FT   BINDING\s+(\d+)\nFT\s+/ligand="Zn\(2\+\)"', record)
positions = sorted({int(site) for site in features})
human = next(node for node, leaf in tree.nodes.items() if "UniProtKB=Q8WUH1" in leaf.long_id)
reference = alignment[human]
sequence = "".join(record.split("SQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
assert reference.replace("-", "") == sequence and len(positions) == 11
columns = [idx for idx, residue in enumerate(reference) if residue != "-"]
print("PTN\taccession\t" + "\t".join(str(pos) for pos in positions))
for node, leaf in tree.nodes.items():
    if not leaf.children:
        residues = [alignment[node][columns[pos - 1]] for pos in positions]
        print("\t".join([tree.ptn_of[node], leaf.long_id.split("UniProtKB=")[1], *residues]))
