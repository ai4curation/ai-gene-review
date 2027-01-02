"""Locate human mL44 contacts on FR3D-annotated cis Watson-Crick/Watson-Crick rRNA pairs."""

import argparse
import csv
from io import StringIO
from pathlib import Path
import sys

from scipy.spatial import cKDTree

from contacts import get, read_model


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cif-dir", type=Path)
    args = parser.parse_args()
    write = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n").writerow
    for pdb in ("3j7y", "7qi4", "6zm5"):
        model = read_model(pdb, args.cif_dir, csv.writer(StringIO()))
        rna = model["LSU rRNA"]
        # FR3D unit identifiers use the author chain and author residue number.
        def unit(a):
            chain, residue, _, author, _ = a
            return "|".join((pdb.upper(), "1", chain, residue, author))

        known = {unit(a) for a, _ in rna}
        url = f"https://rna.bgsu.edu/rna3dhub/pdb/{pdb.upper()}/interactions/fr3d/basepairs/csv"
        cww = set()
        for left, pair_type, right in csv.reader(StringIO(get(url).text)):
            if pair_type == "cWW" and left in known and right in known:
                cww.add(tuple(sorted((left, right))))
        if not cww:
            raise ValueError(f"No FR3D cWW pairs matched {pdb} large-subunit rRNA")
        tree = cKDTree([xyz for _, xyz in rna])
        near = set()
        for neighbors in tree.query_ball_point([xyz for _, xyz in model["mL44"]], 4.0):
            near.update(unit(rna[i][0]) for i in neighbors)
        paired = {u for pair in cww for u in pair} & near
        both = sorted(pair for pair in cww if all(u in near for u in pair))
        write((pdb, "mL44 / LSU rRNA", f"{len(near)} rRNA residues within 4 Å",
               f"{len(paired)} in FR3D cWW pairs", f"{len(both)} pairs with both bases contacted",
               f"{len(cww)} unique cWW pairs mapped in this rRNA", url))
        for u in sorted(near):
            partners = sorted({v for pair in cww if u in pair for v in pair if v != u})
            write((pdb, "contacted nucleotide", u, "cWW partners", ",".join(partners) or "none",
                   "partners also contacted", ",".join(sorted(set(partners) & near)) or "none"))


if __name__ == "__main__":
    main()
