"""Measure mL44 contacts in three deposited human mt-LSU structures and one yeast comparator."""

import argparse
from collections import defaultdict
import csv
import gzip
import hashlib
from io import StringIO
from pathlib import Path
import re
import sys

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import requests
from scipy.spatial import cKDTree


ACCESSIONS = {"3j7y": "Q9H9J2", "7qi4": "Q9H9J2", "6zm5": "Q9H9J2", "3j6b": "P36516"}


def get(url):
    reply = requests.get(url, timeout=120)
    reply.raise_for_status()
    return reply


def read_model(pdb, directory, writer):
    accession = ACCESSIONS[pdb]
    path = directory / f"{pdb}.cif.gz" if directory else None
    compressed = path.read_bytes() if path and path.is_file() else get(
        f"https://files.rcsb.org/download/{pdb}.cif.gz"
    ).content
    plain = gzip.decompress(compressed)
    cif = MMCIF2Dict(StringIO(plain.decode()))
    api = "https://www.ebi.ac.uk/pdbe/api"
    entity_info = get(f"{api}/pdb/entry/molecules/{pdb}").json()[pdb]
    mappings = get(f"{api}/mappings/uniprot/{pdb}").json()[pdb]["UniProt"][accession]["mappings"]
    mapping, = mappings
    target_id = str(mapping["entity_id"])
    start, end = mapping["start"]["residue_number"], mapping["end"]["residue_number"]
    if end - start != mapping["unp_end"] - mapping["unp_start"] or mapping["identity"] != 1:
        raise ValueError(f"{pdb}: target numbering needs an alignment")
    if accession == "Q9H9J2" and (start != mapping["unp_start"] or end != mapping["unp_end"]):
        raise ValueError(f"{pdb}: human polymer and UniProt numbering differ")
    group = {target_id: "mL44"}
    for item in entity_info:
        key = str(item["entity_id"])
        name = item["molecule_name"][0]
        if re.search(r"\b(?:16S|21S)\b", name, re.I) and re.search(r"rRNA|ribosomal RNA", name, re.I):
            group[key] = "LSU rRNA"
        if re.search(r"\bOXA1L\b", name, re.I):
            group[key] = "OXA1L"
        for partner in ("mL39", "mL43", "mL50", "mL57", "uL22m"):
            if re.search(r"\b" + partner + r"\b", name, re.I):
                group[key] = partner
    writer.writerow((pdb, "mmCIF SHA-256", hashlib.sha256(plain).hexdigest()))
    writer.writerow((pdb, "SIFTS", accession, "polymer", start, end, "UniProt", mapping["unp_start"], mapping["unp_end"]))
    for item in entity_info:
        key = str(item["entity_id"])
        if key in group:
            writer.writerow((pdb, "entity", group[key], key, item["molecule_name"][0],
                             "author chains", ",".join(item["in_chains"])))

    fields = ("pdbx_PDB_model_num label_alt_id type_symbol label_entity_id auth_asym_id "
              "label_comp_id label_seq_id auth_seq_id label_atom_id Cartn_x Cartn_y Cartn_z")
    atoms = defaultdict(list)
    for model, alt, elem, ent, chain, res, poly, auth, atom, x, y, z in zip(
        *(cif["_atom_site." + k] for k in fields.split()), strict=True
    ):
        if model != "1" or alt not in (".", "A", "1") or elem in ("H", "D") or ent not in group:
            continue
        atoms[group[ent]].append(((chain, res, int(poly), auth, atom), (float(x), float(y), float(z))))
    if not atoms["LSU rRNA"] or not atoms["mL44"]:
        raise ValueError(f"{pdb}: missing LSU rRNA or mL44")
    return atoms


def distances(pdb, label, protein, name, partner, writer):
    tree = cKDTree([xyz for _, xyz in partner])
    coords = [xyz for _, xyz in protein]
    nearest, indices = tree.query(coords)
    first = nearest.argmin()
    pairs = set()
    for (a, _), neighbors in zip(protein, tree.query_ball_point(coords, 4.0), strict=True):
        for index in neighbors:
            b, _ = partner[index]
            pairs.add((a[:3], b[:3]))

    def atom_label(a):
        chain, residue, polymer, author, atom = a
        return f"{chain} {residue}{author} (polymer {polymer}) {atom}"

    lo, hi = min(a[2] for a, _ in protein), max(a[2] for a, _ in protein)
    writer.writerow((pdb, label, name, f"{len(pairs)} residue pairs within 4.0 Å",
                     f"{len({a for a, _ in pairs})} mL44 residues",
                     f"{len({b for _, b in pairs})} partner residues",
                     f"nearest {nearest[first]:.2f} Å",
                     atom_label(protein[first][0]), atom_label(partner[indices[first]][0]),
                     f"observed mL44 polymer range {lo}-{hi}"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cif-dir", type=Path, help="Optional directory of lowercase PDBID.cif.gz files")
    args = parser.parse_args()
    writer = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    for pdb, accession in ACCESSIONS.items():
        atoms = read_model(pdb, args.cif_dir, writer)
        target = atoms["mL44"]
        for name, partner in atoms.items():
            if name != "mL44":
                distances(pdb, "whole mL44", target, name, partner, writer)
        if accession == "Q9H9J2":
            domain = [a for a in target if 236 <= a[0][2] <= 306]
            site = [a for a in target if a[0][2] == 156]
            if not domain or not site or any(a[0][1] != "LEU" for a in site):
                raise ValueError(f"{pdb}: missing domain or mismatched reference residue")
            distances(pdb, "mL44 DRBM 236-306", domain, "LSU rRNA", atoms["LSU rRNA"], writer)
            distances(pdb, "mL44 Leu156", site, "LSU rRNA", atoms["LSU rRNA"], writer)


if __name__ == "__main__":
    main()
