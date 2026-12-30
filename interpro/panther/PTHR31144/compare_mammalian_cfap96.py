"""Compare PANTHER 19.0 CFAP96 sequences; optionally map contacts in wwPDB 8OTZ."""
import argparse
import gzip
from pathlib import Path

import numpy as np
from Bio.Align import PairwiseAligner
from Bio.SeqUtils import seq1
from scipy.spatial import cKDTree

from ai_gene_review.etl.panther_release import PantherRelease


def coordinate_atoms(path, entities):
    """Read selected non-hydrogen polymer atoms from model 1 of the deposited 8OTZ CIF."""
    columns = {}
    with gzip.open(path, "rt") as source:
        for line in source:
            if line.startswith("_atom_site."):
                columns[line.strip().split(".", 1)[1]] = len(columns)
            elif line.startswith("ATOM "):
                fields = line.split()
                entity = fields[columns["label_entity_id"]]
                if entity not in entities or fields[columns["pdbx_PDB_model_num"]] != "1":
                    continue
                if fields[columns["type_symbol"]] in {"H", "D"}:
                    continue
                coords = tuple(float(fields[columns["Cartn_" + axis]]) for axis in "xyz")
                yield (fields[columns["auth_asym_id"]], entity,
                       int(fields[columns["label_seq_id"]]), fields[columns["label_comp_id"]], coords)


def write_contacts(cif, cow, human, position_map):
    # Entity 55 is chain W (CFAP96). Entities 8 and 9 are alpha-3 and beta-4B tubulin.
    cutoff = 4.0
    probe = list(coordinate_atoms(cif, {"55"}))
    if {a[0] for a in probe} != {"W"}:
        raise ValueError("Expected 8OTZ CFAP96 chain W")
    xyz = np.array([a[-1] for a in probe])
    low, high = xyz.min(axis=0) - cutoff, xyz.max(axis=0) + cutoff
    nearby = [a for a in coordinate_atoms(cif, {"8", "9"})
              if all(lo <= v <= hi for lo, v, hi in zip(low, a[-1], high))]
    distances, partners = cKDTree([a[-1] for a in nearby]).query(xyz)
    nearest = {}
    for atom, distance, partner in zip(probe, distances, partners):
        pos = atom[2]
        if seq1(atom[3]) != cow[pos - 1]:
            raise ValueError(f"8OTZ and Q2T9M0 disagree at {pos}")
        if distance <= cutoff and (pos not in nearest or distance < nearest[pos][0]):
            nearest[pos] = (distance, nearby[partner])
    print("bovine_contact", "human_aligned", "tubulin_entity", "tubulin_chain",
          "tubulin_residue", "minimum_distance_A", sep="\t")
    identical = 0
    for pos, (distance, partner) in sorted(nearest.items()):
        j = position_map.get(pos)
        aligned = f"{human[j]}{j + 1}" if j is not None else "-"
        identical += j is not None and cow[pos - 1] == human[j]
        print(f"{cow[pos - 1]}{pos}", aligned, partner[1], partner[0],
              f"{seq1(partner[3])}{partner[2]}", f"{distance:.3f}", sep="\t")
    print("contact_cutoff_A", "contact_residues", "identical", sep="\t")
    print(cutoff, len(nearest), identical, sep="\t")


parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--coordinates", type=Path, help="path to the deposited 8otz.cif.gz")
args = parser.parse_args()
release = PantherRelease()
tree = release.tree("PTHR31144")
sequences = release.sequences("PTHR31144")
human, bovine = (tree.find_leaf("UniProtKB:" + acc) for acc in ("A7E2U8", "Q2T9M0"))
ancestor = tree.mrca(human, bovine)
print("human", "bovine", "common_node", "event", "taxon", sep="\t")
print("A7E2U8", "Q2T9M0", tree.ptn_of[ancestor], tree.nodes[ancestor].event,
      tree.nodes[ancestor].taxon, sep="\t")
aligner = PairwiseAligner(mode="global", match_score=2, mismatch_score=-1,
                         open_gap_score=-10, extend_gap_score=-0.5)
cow, person = (sequences[tree.nodes[node].long_id] for node in (bovine, human))
cow_idx, person_idx = aligner.align(cow, person)[0].indices
paired = {i + 1: j for i, j in zip(cow_idx, person_idx) if i >= 0 and j >= 0}
print("bovine_interval", "bovine_residues", "paired", "identical", sep="\t")
for first, last in ((1, len(cow)), (63, 186)):
    positions = [pos for pos in paired if first <= pos <= last]
    print(f"{first}-{last}", last - first + 1, len(positions),
          sum(cow[pos - 1] == person[paired[pos]] for pos in positions), sep="\t")
if args.coordinates:
    write_contacts(args.coordinates, cow, person, paired)
