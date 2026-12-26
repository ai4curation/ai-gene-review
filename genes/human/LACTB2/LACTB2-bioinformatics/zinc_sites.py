"""Measure zinc contacts in a deposited model and compare the annotated sites within a PAINT node."""
import argparse
import csv
import gzip
import io
from collections import defaultdict
from math import dist
from pathlib import Path

from Bio import SwissProt
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import requests

from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease, column_of_position, embed_row


def read_coordinates(pdb, local):
    if local:
        data = local.read_bytes()
    else:
        response = requests.get(f"https://files.rcsb.org/download/{pdb}.cif.gz", timeout=40)
        response.raise_for_status()
        data = response.content
    with gzip.open(io.BytesIO(data), "rt") as stream:
        cif = MMCIF2Dict(stream)
    if cif["_entry.id"][0] != pdb:
        raise ValueError("Coordinate entry does not match the requested PDB identifier")
    return cif


def contacts(cif, sites, metal_chain, cutoff):
    columns = ("pdbx_PDB_model_num", "group_PDB", "type_symbol", "auth_asym_id", "auth_seq_id",
               "auth_comp_id", "auth_atom_id", "label_entity_id", "Cartn_x", "Cartn_y", "Cartn_z")
    metals = {}
    sidechains = defaultdict(list)
    for model, group, element, chain, position, residue, atom, entity, x, y, z in zip(
            *(cif["_atom_site." + field] for field in columns), strict=True):
        if model != "1":
            continue
        xyz = (float(x), float(y), float(z))
        if element == "ZN" and chain == metal_chain:
            metals[position] = xyz
        elif group == "ATOM" and element in {"N", "O", "S"} and atom not in {"N", "O", "OXT"}:
            pos = int(position)
            if pos in sites:
                sidechains[chain, pos].append((entity, residue, atom, xyz))
    if not metals:
        raise ValueError(f"No zinc ions on author chain {metal_chain}")
    entity_ids = {entity for (chain, _), atoms in sidechains.items() if chain == metal_chain
                  for entity, *_ in atoms}
    if len(entity_ids) != 1:
        raise ValueError("Could not resolve one protein entity for the reference chain")

    rows, within = [], set()
    for zinc, xyz in sorted(metals.items()):
        for (chain, pos), atoms in sorted(sidechains.items()):
            candidates = [(dist(coord, xyz), residue, atom) for entity, residue, atom, coord in atoms
                          if entity in entity_ids]
            if not candidates:
                continue
            distance, residue, atom = min(candidates)
            rows.append((metal_chain, zinc, chain, pos, residue, atom, f"{distance:.3f}"))
            if chain == metal_chain and distance <= cutoff:
                within.add(pos)
    return rows, within


def compare_alignment(db, family, node, record, sites, within):
    tree = db.tree(family)
    if tree is None or db.manifest()["release"] != "19.0":
        raise ValueError("Expected the family tree from PANTHER 19.0")
    root, = (an for an, ptn in tree.ptn_of.items() if ptn == node)
    leaves = tree.leaves_below(root)
    human, = (leaf for leaf in leaves if tree.leaf(leaf).accession == record.accessions[0])
    alignment = db.alignment(family)
    embedding = embed_row(alignment[human], record.sequence)
    if embedding is None:
        raise ValueError("The reference alignment row could not be mapped to the canonical sequence")
    columns = []
    for pos in sites:
        col = column_of_position(embedding, pos)
        if col is None or embedding[col] != (pos, True) or alignment[human][col] != record.sequence[pos-1]:
            raise ValueError(f"Canonical position {pos} does not map unambiguously")
        columns.append(col)
    headers = [f"{record.sequence[pos-1]}{pos}@{col+1}" for pos, col in zip(sites, columns)]
    rows = []
    for leaf in leaves:
        letters = [alignment[leaf][col] for col in columns]
        matches = {pos for pos, aa in zip(sites, letters) if record.sequence[pos-1] == aa}
        rows.append((tree.leaf(leaf).accession, tree.ptn_of[leaf], *letters,
                     int(len(matches) == len(sites)), int(within <= matches)))
    return ["accession", "leaf", *headers, "all_feature_sites_match", "all_within_chain_sites_match"], sorted(rows)


def write_table(path, header, rows):
    with path.open("w", newline="") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--uniprot", required=True, type=Path)
    parser.add_argument("--pdb", required=True)
    parser.add_argument("--chain", required=True, help="Author chain of the zinc ions")
    parser.add_argument("--family", required=True)
    parser.add_argument("--node", required=True, help="PANTHER persistent tree node (PTN)")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    parser.add_argument("--cif", type=Path, help="Use an existing .cif.gz instead of downloading from RCSB")
    parser.add_argument("--cutoff", type=float, default=3.0, help="Inclusive within-chain distance in angstroms")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    if not 0 < args.cutoff < float("inf"):
        parser.error("Use a positive finite cutoff")
    with args.uniprot.open() as source:
        record = SwissProt.read(source)
    sites = sorted({int(f.location.start)+1 for f in record.features if f.type == "BINDING"
                    and f.qualifiers.get("ligand") == "Zn(2+)" and len(f.location) == 1})
    if not sites:
        raise ValueError("No single-position zinc-binding features found")
    cif = read_coordinates(args.pdb, args.cif)
    distances, within = contacts(cif, sites, args.chain, args.cutoff)
    if not within:
        raise ValueError("No within-chain ligands found at this cutoff")
    header, alignment = compare_alignment(PantherRelease(args.db), args.family, args.node, record, sites, within)
    args.out.mkdir(parents=True, exist_ok=True)
    write_table(args.out / "zinc-distances.tsv",
                ["Zn_chain", "Zn_number", "protein_chain", "position", "residue", "atom", "distance_A"], distances)
    write_table(args.out / "aligned-sites.tsv", header, alignment)
    print(f"{args.node}: {len(alignment)} leaves; "
          f"{sum(row[-2] for row in alignment)} match all {len(sites)} UniProt sites; "
          f"{sum(row[-1] for row in alignment)} match all {len(within)} within-chain sites.")


if __name__ == "__main__":
    main()
