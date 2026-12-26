"""Report release-alignment residues at the zinc ligands in human CHURC1."""
from collections import defaultdict
from pathlib import Path
import re

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

family = "PTHR31931"
release = PantherRelease(Path(DEFAULT_DB))
tree = release.tree(family)
alignment = release.alignment(family)
record = Path("genes/human/CHURC1/CHURC1-uniprot.txt").read_text()
# Cys30 has separate FT features for the two ions in the binuclear cluster.
sites = defaultdict(list)
for position, qualifiers in re.findall(r"^FT   BINDING\s+(\d+)\n((?:FT +/[^\n]+\n)+)", record, re.M):
    if '/ligand="Zn(2+)"' in qualifiers:
        label = re.search(r'/ligand_label="(\d+)"', qualifiers)
        if label is None:
            raise ValueError(f"Unlabelled zinc site at residue {position}")
        sites[int(label[1])].append(int(position))
assert set(sites) == {1, 2, 3} and all(len(site) == 4 for site in sites.values())
positions = sorted({pos for site in sites.values() for pos in site})
human = next(node for node, leaf in tree.nodes.items() if "UniProtKB=Q8WUH1" in leaf.long_id)
reference = alignment[human]
sequence = "".join(record.split("SQ   SEQUENCE")[1].split("\n", 1)[1].split("//")[0].split())
assert reference.replace("-", "") == sequence and len(positions) == 11
columns = [idx for idx, residue in enumerate(reference) if residue != "-"]
site_headers = [f"Zn{ion}[{','.join(map(str, sites[ion]))}]" for ion in sorted(sites)]
print("PTN", "accession", *positions, *site_headers, sep="\t")
for node, leaf in tree.nodes.items():
    if not leaf.children:
        residues = {pos: alignment[node][columns[pos - 1]] for pos in positions}
        motifs = ["".join(residues[pos] for pos in sites[ion]) for ion in sorted(sites)]
        accession = leaf.long_id.split("UniProtKB=")[1]
        print(tree.ptn_of[node], accession, *residues.values(), *motifs, sep="\t")
