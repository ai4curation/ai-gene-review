"""Measure human mL48, mL40 and the structural and translating RNAs in two human mitoribosomes."""

from collections import defaultdict
from hashlib import sha256
from io import BytesIO, StringIO
import gzip

import numpy as np
import requests
from Bio import SeqIO
from Bio.SeqUtils import seq1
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


def particle(code, sequences):
    accession = "Q96GC5"
    api = "https://www.ebi.ac.uk/pdbe/api/"
    maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"]

    def chain_for(accession):
        ((chain, entity),) = {
            (m["chain_id"], str(m["entity_id"])) for m in maps[accession]["mappings"]
        }
        return chain, entity

    target, target_entity = chain_for(accession)
    ml40, ml40_entity = chain_for("Q9NQ50")
    protein_partners = {(ml40, ml40_entity)}
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    partners = {}
    for mol in molecules:
        label, entity = mol["molecule_name"][0], str(mol["entity_id"])
        for chain in mol["in_chains"]:
            if (
                mol["molecule_type"] == "polyribonucleotide"
                or "OXA1L" in label
                or (chain, entity) in protein_partners
            ):
                partners[chain] = (label, entity)
    assert any(label.startswith("16S") for label, _ in partners.values())
    assert any("val" in label.lower() and "rna" in label.lower() for label, _ in partners.values())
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
    for key, chain in [(accession, target), ("Q9NQ50", ml40)]:
        positions = {a[1]: a[0] for a in atoms[chain]}
        for num, name in positions.items():
            assert seq1(name) == sequences[key][num - 1], (code, key, name, num)
        print("protein", code, key, chain, min(positions), max(positions), len(positions),
              "ordered residues match canonical sequence by author number", sep="\t")
    for chain, (label, entity) in partners.items():
        contacts(code, label, target, protein, chain, atoms[chain])
        if chain != ml40 and "rna" in label.lower():
            contacts(code, label, ml40, atoms[ml40], chain, atoms[chain])
        site = None
        if label.startswith("16S"):
            site = 60, "NZ"
        elif "val" in label.lower() and "rna" in label.lower():
            site = 108, "NE2"
        if site:
            selected = [v for v in protein if (v[1], v[2]) == site]
            assert len(selected) == 1, (code, site)
            contacts(code, f"{label}, residue {site[0]} {site[1]}", target, selected, chain, atoms[chain])


sequences = {}
for accession in ("Q96GC5", "Q9NQ50"):
    fasta = get(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta").text
    sequences[accession] = SeqIO.read(StringIO(fasta), "fasta").seq
for code in ("7qi4", "6zm5"):
    particle(code, sequences)
