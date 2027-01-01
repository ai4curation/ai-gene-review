"""Map the NosZ UniRule ligand patterns onto the CGA009 protein sequence."""
import json
import re
import sys
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices


def main(rule_path, template_path, target_path):
    rule = json.loads(Path(rule_path).read_text())
    template = SeqIO.read(template_path, "swiss")
    target = SeqIO.read(target_path, "swiss")
    aligner = Align.PairwiseAligner(mode="global")
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    alignment = aligner.align(template.seq, target.seq)[0]
    positions = {a + 1: b + 1 for a, b in zip(*alignment.indices) if a >= 0 and b >= 0}
    print("Template  Pattern  CGA009  Match  Ligand")
    for group in rule["positionFeatureSets"]:
        assert group["uniProtKBAccession"] == template.id
        for site in group["positionalFeatures"]:
            ref = site["position"]["start"]["value"]
            pos = positions.get(ref)
            residue = target.seq[pos - 1] if pos is not None else "-"
            match = bool(re.fullmatch(site["pattern"], residue))
            ligand = site["ligand"]
            print(ref, site["pattern"], f"{residue}{pos or ''}", match,
                  ligand["name"], ligand.get("label", ""), sep="\t")


if __name__ == "__main__":
    main(*sys.argv[1:])
