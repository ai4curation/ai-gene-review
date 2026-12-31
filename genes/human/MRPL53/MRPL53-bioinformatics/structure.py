"""Measure stalk and rRNA contacts of human mL53 in the 3J7Y and 7QI4 deposits."""

from collections import defaultdict
from hashlib import sha256
from io import BytesIO, StringIO
import gzip

import numpy as np
import requests
from Bio import SeqIO
from Bio.Data.PDBData import protein_letters_3to1_extended
from scipy.spatial import cKDTree


def get(url):
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    return response


def atom_text(atom):
    residue, number, name, polymer, _ = atom
    return f"{residue}{number} {name} (polymer {polymer})"


def xyz(atoms):
    return np.array([atom[-1] for atom in atoms])


def contacts(code, label, target, a, partner, b):
    p, q = cKDTree(xyz(a)), cKDTree(xyz(b))
    distances, indices = q.query(p.data)
    i = int(distances.argmin())
    pairs = {
        (a[i][1], b[j][1]) for i, js in enumerate(p.query_ball_tree(q, 4.0)) for j in js
    }
    print(
        "contact",
        code,
        label,
        target,
        atom_text(a[i]),
        partner,
        atom_text(b[indices[i]]),
        f"{distances[i]:.2f} Å",
        len(pairs),
        sep="\t",
    )


def particle(code, accession, sequences):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"]

    def chain_for(accession):
        ((chain, entity),) = {
            (m["chain_id"], str(m["entity_id"])) for m in maps[accession]["mappings"]
        }
        return chain, entity

    target, target_entity = chain_for(accession)

    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    partner_accessions = {}
    for partner in ("Q7Z7H8", "Q9NVS2", "P52815"):
        if partner in maps:
            for mapping in maps[partner]["mappings"]:
                partner_accessions[mapping["chain_id"], str(mapping["entity_id"])] = partner
    partners = {}
    for mol in molecules:
        label, entity = mol["molecule_name"][0], str(mol["entity_id"])
        for chain in mol["in_chains"]:
            key = (chain, entity)
            if label.startswith("16S") or key in partner_accessions:
                partners[chain] = (label, entity)
    if len(partners) != len(partner_accessions) + 1:
        raise ValueError(f"Unresolved RNA or protein partner in {code}")
    url = f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{code[1:3]}/{code}.cif.gz"
    data = get(url).content
    print("mmCIF.gz", code, sha256(data).hexdigest(), sep="\t")
    atoms, cols = defaultdict(list), []
    fields = "pdbx_PDB_model_num label_alt_id type_symbol auth_asym_id label_entity_id label_seq_id auth_seq_id label_comp_id label_atom_id Cartn_x Cartn_y Cartn_z".split()
    indices = None
    with gzip.open(BytesIO(data), "rt") as lines:
        for line in lines:
            if line.startswith("_atom_site."):
                cols.append(line.strip().split(".", 1)[1])
            elif cols and line.startswith("#"):
                break
            elif cols and line.startswith(("ATOM ", "HETATM ")):
                if indices is None:
                    indices = [cols.index(k) for k in fields]
                row = line.split()
                model, alt, el, chain, entity, poly, num, res, atom, x, y, z = (
                    row[i].strip('"') for i in indices
                )
                if model != "1" or alt not in (".", "A") or el in ("H", "D"):
                    continue
                if poly not in (".", "?") and (
                    (chain == target and entity == target_entity)
                    or (chain in partners and entity == partners[chain][1])
                ):
                    atoms[chain].append(
                        (res, int(num), atom, int(poly), (float(x), float(y), float(z)))
                    )
    protein = atoms[target]
    positions = {a[1]: a[0] for a in protein}
    for number, name in positions.items():
        assert protein_letters_3to1_extended[name] == sequences[accession][number - 1], (code, accession, name, number)
    print("protein", code, accession, target, min(positions), max(positions),
          len(positions), "author numbering verified against canonical sequence", sep="\t")
    for chain, (label, entity) in partners.items():
        partner = atoms[chain]
        print("PDBe molecule", code, entity, chain, label, sep="\t")
        contacts(code, label, target, protein, chain, partner)
        key = partner_accessions.get((chain, entity))
        if key:
            print("SIFTS partner", code, key, chain, label, sep="\t")
        if key == "Q7Z7H8" or label.startswith("16S"):
            position = 31 if key else 41
            site = [atom for atom in protein if atom[1] == position]
            contacts(code, f"{label} vs mL53 residue {position}", target, site, chain, partner)


accession = "Q96EL3"
response = get(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta")
sequences = {accession: SeqIO.read(StringIO(response.text), "fasta").seq}
for code in ("3j7y", "7qi4"):
    particle(code, accession, sequences)
