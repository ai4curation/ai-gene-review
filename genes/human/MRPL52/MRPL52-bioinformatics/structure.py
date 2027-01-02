"""Measure mL52 RNA and protein contacts and the cross-linked lysines in two human particles."""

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
    partner_accessions = {
        chain_for(acc): acc for acc in ("Q96DV4", "Q8TCC3", "Q9BQC6")
    }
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
        assert seq1(name) == sequences[accession][number - 1], (code, accession, name, number)
    print("protein", code, accession, target, min(positions), max(positions),
          len(positions), "author numbering verified against canonical sequence", sep="\t")
    for chain, (label, entity) in partners.items():
        partner = atoms[chain]
        print("PDBe molecule", code, entity, chain, label, sep="\t")
        contacts(code, label, target, protein, chain, partner)
        key = partner_accessions.get((chain, entity))
        if key:
            for residue, number, _, _, _ in partner:
                assert seq1(residue) == sequences[key][number - 1]
        if label.startswith("16S"):
            for start, end, part in ((23, 59, "residues 23-59"), (36, 36, "Asn36")):
                selected = [atom for atom in protein if start <= atom[1] <= end]
                contacts(code, label + " vs mL52 " + part, target, selected, chain, partner)
        elif key == "Q96DV4":
            segment = [atom for atom in protein if atom[1] > 87]
            contacts(code, label + " vs mL52 residues after 87", target, segment, chain, partner)
            for atom_name in ("CA", "NZ"):
                a, = [v for v in protein if v[:3] == ("LYS", 104, atom_name)]
                b, = [v for v in partner if v[:3] == ("LYS", 305, atom_name)]
                distance = np.linalg.norm(np.array(a[-1]) - np.array(b[-1]))
                print("Cross-linked lysines", code, accession, target, atom_text(a), key,
                      chain, atom_text(b), f"{distance:.2f} Å", sep="\t")
        else:
            selected = [atom for atom in protein if atom[1] == 83]
            contacts(code, label + " vs mL52 Glu83", target, selected, chain, partner)


sequences = {}
for accession in ("Q86TS9", "Q96DV4", "Q8TCC3", "Q9BQC6"):
    fasta = get(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta").text
    sequences[accession] = SeqIO.read(StringIO(fasta), "fasta").seq
for code in ("7qi4", "6zm5"):
    particle(code, "Q86TS9", sequences)
