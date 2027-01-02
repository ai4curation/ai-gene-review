"""Map contacts from two chain-A crystal structures through the PF13460 profile."""

import argparse
import gzip
from pathlib import Path

from Bio import SwissProt
from Bio.PDB import PDBParser, is_aa
from Bio.SeqUtils import seq1
from pyhmmer import easel, hmmer, plan7


def read_entry(path):
    with path.open() as handle:
        return SwissProt.read(handle)


def coords(row):
    position = 0
    by_column = {}
    for column, aa in enumerate(row):
        if aa.isalpha():
            position += 1
            if aa.isupper():
                by_column[column] = (position, aa)
    return by_column


BACKBONE = {"N", "CA", "C", "O", "OXT"}


def report_phosphate(contacts, pairs_by_position):
    counts = {"side-chain": 0, "main-chain": 0, "both": 0}
    polar_count = identical_polar = 0
    for aa, position, mapped in contacts:
        site = mapped[1] + str(mapped[0]) if mapped else "unaligned"
        pairs = pairs_by_position[position]
        main = [pair for pair in pairs if pair[1].name in BACKBONE]
        side = [pair for pair in pairs if pair[1].name not in BACKBONE]
        polar = [pair for pair in side if pair[1].element in {"N", "O"} and pair[2].element == "O"]
        counts["side-chain"] += bool(side)
        counts["main-chain"] += bool(main)
        counts["both"] += bool(main and side)
        if polar:
            polar_count += 1
            identical_polar += bool(mapped and mapped[1] == aa)
        print(f"  {aa}{position} -> {site}")
        for label, group in [("side-chain", side), ("main-chain", main), ("side-chain N/O to O", polar)]:
            if group:
                distance, protein, ligand = min(group, key=lambda pair: pair[0])
                print(f"    {label}: {protein.name}-{ligand.name} {distance:.2f} Å")
    print("  contacting residues:", ", ".join(f"{n} {label}" for label, n in counts.items()))
    print(f"  side-chain N/O to phosphate O: {polar_count} positions, {identical_polar} identical")


def compare(reference, pdb, ligand_name, ref_cols, target_cols):
    chain = PDBParser(QUIET=True).get_structure("reference", pdb)[0]["A"]
    (ligand,) = [r for r in chain if r.resname == ligand_name]
    phosphate = {"P2B", "O1X", "O2X", "O3X"}
    groups = [(ligand_name, list(ligand))]
    if ligand_name != "FMN":
        selected = [a for a in ligand if a.name in phosphate]
        assert {a.name for a in selected} == phosphate
        groups.append(("2'-phosphate", selected))
    ref_columns = {position: col for col, (position, aa) in ref_cols.items()}
    for group, atoms in groups:
        contacts = []
        pairs_by_position = {}
        for residue in chain:
            if not is_aa(residue):
                continue
            pairs = (
                (float(a - b), a, b)
                for a in residue if a.element not in {"H", "D"}
                for b in atoms if b.element not in {"H", "D"}
            )
            close_pairs = (pair for pair in pairs if pair[0] <= 4.0)
            if group == "2'-phosphate":
                matches = list(close_pairs)
                pairs_by_position[residue.id[1]] = matches
                in_contact = bool(matches)
            else:
                in_contact = next(close_pairs, None) is not None
            if in_contact:
                position = residue.id[1]
                aa = seq1(residue.resname, custom_map={"MSE": "M"})
                assert reference.sequence[position - 1] == aa, (
                    reference.accessions[0],
                    position,
                    aa,
                )
                mapped = target_cols.get(ref_columns.get(position))
                contacts.append((aa, position, mapped))
        hits = [m for a, p, m in contacts if m and m[1] == a]
        print(
            reference.accessions[0],
            group,
            len(contacts),
            "contacts,",
            sum(bool(m) for a, p, m in contacts),
            "mapped,",
            len(hits),
            "identical",
        )
        if group == "2'-phosphate":
            report_phosphate(contacts, pairs_by_position)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path)
    parser.add_argument("target", type=Path)
    parser.add_argument("lactobacillus", type=Path)
    parser.add_argument("human", type=Path)
    parser.add_argument("pdb_3h2s", type=Path)
    parser.add_argument("pdb_1he4", type=Path)
    args = parser.parse_args()
    entries = [read_entry(p) for p in [args.target, args.lactobacillus, args.human]]
    with gzip.open(args.profile, "rb") as raw, plan7.HMMFile(raw) as handle:
        model = handle.read()
    print("Model", model.accession)
    seqs = [
        easel.TextSequence(name=e.accessions[0], sequence=e.sequence).digitize(
            model.alphabet
        )
        for e in entries
    ]
    msa = hmmer.hmmalign(model, seqs, cpus=1)
    rows = [coords(r) for r in msa.alignment]
    print("Target", entries[0].accessions[0])
    for i, pdb, ligand in [(1, args.pdb_3h2s, "NDP"), (2, args.pdb_1he4, "NAP")]:
        cols = rows[i].keys() & rows[0].keys()
        print(
            entries[i].accessions[0],
            len(cols),
            "shared profile columns,",
            sum(rows[i][c][1] == rows[0][c][1] for c in cols),
            "identical",
        )
        compare(entries[i], pdb, ligand, rows[i], rows[0])
        if i == 2:
            compare(entries[i], pdb, "FMN", rows[i], rows[0])
