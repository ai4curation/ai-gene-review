"""Reproduce the H99 Erg7 alignment, JEC21 reference lineage and ARBA rule matches."""
import argparse
import json
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

def compare_sequences(root):
    aligner = Align.PairwiseAligner(mode="global", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                                   open_gap_score=-10, extend_gap_score=-0.5)
    target = SeqIO.read(root / "genes/CRYN9/ERG7/ERG7-uniprot.txt", "swiss")
    motif = str(target.seq).index("DCTAE") + 1
    print(f"{target.id}: {len(target.seq)} residues, DCTAE at {motif}–{motif + 4}")
    for organism in ("CANAL", "yeast"):
        donor = SeqIO.read(root / f"genes/{organism}/ERG7/ERG7-uniprot.txt", "swiss")
        aligned = aligner.align(target.seq, donor.seq)[0]
        paired = [(i, j) for i, j in zip(*aligned.indices) if i >= 0 and j >= 0]
        identities = sum(target.seq[i] == donor.seq[j] for i, j in paired)
        print(f"{target.id} and {donor.id} share {identities} identities in {len(paired)} paired positions.")

def show_lineage(database):
    release = PantherRelease(database)
    family, node = release.locate_node("PTN001288346")
    tree = release.tree(family)
    print(family)
    for an in tree.lineage(node):
        entry = tree.nodes[an]
        print(an, tree.ptn_of[an], entry.taxon or "", entry.event)
    for leaf in tree.leaves_below(node):
        print(tree.ptn_of[leaf], tree.nodes[leaf].long_id)

def show_rules():
    for identifier in ("ARBA00028726", "ARBA00092559"):
        with urlopen(f"https://rest.uniprot.org/arba/{identifier}.json", timeout=35) as response:
            rule = json.load(response)["mainRule"]
        for conditions in rule["conditionSets"]:
            values = [v["value"] for c in conditions["conditions"] for v in c.get("conditionValues", [])]
            if "1.50.10.20:FF:000003" in values:
                print(identifier, values, [a["dbReference"]["id"] for a in rule["annotations"]
                                           if a.get("dbReference", {}).get("database") == "GO"])

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB, help="PANTHER 19.0 SQLite release")
    args = parser.parse_args()
    compare_sequences(Path(__file__).resolve().parents[4])
    show_lineage(args.db)
    show_rules()
