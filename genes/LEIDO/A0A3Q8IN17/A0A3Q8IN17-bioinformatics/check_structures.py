"""Compare deposited polymer sequences and measure the 3JCS H/4 RNA contact."""
import argparse
import gzip
from math import dist
from pathlib import Path

from Bio import SeqIO
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("uniprot", type=Path, help="gene's UniProt flat file")
    parser.add_argument("depositions", type=Path, help="folder with 3JCS, 5T2A and 6AZ3 .fa files")
    parser.add_argument("cif", type=Path, help="3JCS mmCIF, gzip compressed")
    args = parser.parse_args()
    entry = args.uniprot.read_text()
    seq = "".join(entry.split("SQ   SEQUENCE", 1)[1].split("\n", 1)[1].split("//", 1)[0].split())
    for pdb, entity, start in [("3JCS", 16, 1), ("5T2A", 13, 1), ("6AZ3", 8, 2)]:
        records = SeqIO.parse(args.depositions / f"{pdb}.fa", "fasta")
        record = next(r for r in records if r.id.split("|", 1)[0] == f"{pdb}_{entity}")
        reference = seq[start-1:]
        assert len(record.seq) == len(reference)
        differences = [f"{a}{position}{b}" for position, (a, b) in
                       enumerate(zip(record.seq, reference, strict=True), start) if a != b]
        print(f"{pdb} entity {entity}: {len(reference) - len(differences)}/{len(reference)}",
              "matches;", "chain-to-UniProt substitutions:", ", ".join(differences) or "none")

    with gzip.open(args.cif, "rt") as handle:
        cif = MMCIF2Dict(handle)
    fields = ["label_asym_id", "label_seq_id", "label_atom_id", "occupancy",
              "pdbx_PDB_model_num", "Cartn_x", "Cartn_y", "Cartn_z"]
    targets = {("P", "92", "NH2"), ("D", "162", "OP1")}
    coords = {}
    for chain, pos, atom, occ, model, x, y, z in zip(*(cif[f"_atom_site.{i}"] for i in fields), strict=True):
        key = (chain, pos, atom)
        if model == "1" and float(occ) > 0 and key in targets:
            assert key not in coords
            coords[key] = tuple(map(float, (x, y, z)))
    assert coords.keys() == targets
    print(f"3JCS H Arg92 NH2 to chain 4 A162 OP1: {dist(*coords.values()):.2f} angstrom")


if __name__ == "__main__":
    main()
