"""Measure interfaces between SIFTS-mapped proteins in one deposited model."""
import argparse
import csv
import gzip
import io
import json
import sys
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def mapped_atoms(sites, mappings, accession, model):
    """Resolve one copy of a protein, retaining only its mapped segments."""
    segments = mappings[accession]["mappings"]
    chains = {(s["struct_asym_id"], s["chain_id"]) for s in segments}
    if len(chains) != 1:
        raise ValueError(f"{accession} must map to exactly one copy, found {chains}")
    label, author = chains.pop()
    ranges = [(s["start"]["residue_number"], s["end"]["residue_number"]) for s in segments]
    coords, residues = [], []
    for i, chain in enumerate(sites["_atom_site.label_asym_id"]):
        if chain != label or sites["_atom_site.auth_asym_id"][i] != author:
            continue
        if sites["_atom_site.pdbx_PDB_model_num"][i] != str(model):
            continue
        if sites["_atom_site.group_PDB"][i] != "ATOM" or sites["_atom_site.type_symbol"][i] in ("H", "D"):
            continue
        if sites["_atom_site.label_alt_id"][i] not in (".", "A"):
            continue
        residue = int(sites["_atom_site.label_seq_id"][i])
        if any(start <= residue <= end for start, end in ranges):
            coords.append([float(sites["_atom_site.Cartn_" + axis][i]) for axis in "xyz"])
            residues.append(residue)
    if not coords:
        raise ValueError(f"No mapped protein atoms for {accession} in model {model}")
    return author, cKDTree(coords), residues


def read_input(path, url):
    if path:
        return path.read_bytes()
    with urlopen(url, timeout=90) as response:
        return response.read()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdb_id")
    parser.add_argument("query", help="query UniProt accession")
    parser.add_argument("partners", nargs="+", help="partner UniProt accessions")
    parser.add_argument("--coordinates", type=Path, help="local mmCIF.gz instead of RCSB download")
    parser.add_argument("--sifts", type=Path, help="local PDBe UniProt mapping JSON")
    parser.add_argument("--model", type=int, default=1)
    parser.add_argument("--cutoff", type=float, default=4.0, help="contact cutoff in angstroms")
    args = parser.parse_args()
    if args.cutoff <= 0 or not np.isfinite(args.cutoff) or args.query in args.partners:
        parser.error("Use a positive finite cutoff and distinct query and partner proteins")
    pdb = args.pdb_id.lower()
    cif = gzip.decompress(read_input(args.coordinates, f"https://files.rcsb.org/download/{pdb.upper()}.cif.gz"))
    raw = read_input(args.sifts, f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{pdb}")
    sites = MMCIF2Dict(io.StringIO(cif.decode()))
    if sites["_entry.id"][0].lower() != pdb:
        raise ValueError("Coordinate entry does not match the requested PDB accession")
    mappings = json.loads(raw)[pdb]["UniProt"]
    for name, data in (("mmCIF", cif), ("SIFTS JSON", raw)):
        print(f"{name} SHA256 {sha256(data).hexdigest()}", file=sys.stderr)
    query_chain, query_tree, query_residues = mapped_atoms(sites, mappings, args.query, args.model)
    table = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    table.writerow(["pdb", "model", "query", "query_chain", "partner", "partner_chain",
                    "minimum_A", "cutoff_A", "atom_pairs", "residue_pairs"])
    for partner in args.partners:
        chain, tree, residues = mapped_atoms(sites, mappings, partner, args.model)
        minimum = query_tree.query(tree.data)[0].min()
        neighbors = query_tree.query_ball_tree(tree, args.cutoff)
        residue_pairs = {(query_residues[i], residues[j]) for i, hits in enumerate(neighbors) for j in hits}
        table.writerow([pdb.upper(), args.model, args.query, query_chain, partner, chain,
                        f"{minimum:.2f}", args.cutoff, sum(map(len, neighbors)), len(residue_pairs)])


if __name__ == "__main__":
    main()
