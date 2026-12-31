"""Measure human bL27m contacts with RNA and proteins in three deposited mitoribosome structures."""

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


def particle(code, accession, sequence):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][accession][
        "mappings"
    ]
    ((target, target_entity),) = {(m["chain_id"], str(m["entity_id"])) for m in maps}
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    partners = {}
    for molecule in molecules:
        label = molecule["molecule_name"][0]
        for chain in molecule["in_chains"]:
            if molecule["molecule_type"] == "polyribonucleotide" or any(
                text in label for text in ("OXA1L", "mL38")
            ):
                partners[chain] = (label, str(molecule["entity_id"]))
    assert any(label.startswith("16S") for label, entity in partners.values()), code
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
    for num, name in positions.items():
        assert seq1(name) == sequence[num - 1], (code, accession, name, num)
    print(
        "protein",
        code,
        accession,
        target,
        min(positions),
        max(positions),
        len(positions),
        "ordered residues match canonical sequence by author number",
        sep="\t",
    )
    for chain, (label, entity) in partners.items():
        contacts(code, label, target, protein, chain, atoms[chain])
        if code == "7qi4" and label.startswith("16S"):
            for name, position, atom in [("ARG", 49, "NH1"), ("SER", 39, "OG")]:
                site = [a for a in protein if a[:3] == (name, position, atom)]
                assert len(site) == 1
                contacts(
                    code,
                    f"{label}, {name}{position} {atom}",
                    target,
                    site,
                    chain,
                    atoms[chain],
                )
        if label in ("P/P-tRNA", "P-site tRNA"):
            for name, position in [("LYS", 33), ("SER", 35)]:
                site = [a for a in protein if a[:2] == (name, position)]
                if site:
                    contacts(
                        code,
                        f"{label}, {name}{position}",
                        target,
                        site,
                        chain,
                        atoms[chain],
                    )
            if code == "7qi4":
                serine_og = [a for a in protein if a[:3] == ("SER", 35, "OG")]
                uracil_o2 = [a for a in atoms[chain] if a[:3] == ("U", 1, "O2")]
                assert len(serine_og) == len(uracil_o2) == 1
                contacts(
                    code,
                    f"{label}, SER35 OG to U1 O2",
                    target,
                    serine_og,
                    chain,
                    uracil_o2,
                )
            cytidine = [a for a in atoms[chain] if a[:2] == ("C", 74)]
            lysine = [a for a in protein if a[:2] == ("LYS", 33)]
            if cytidine and lysine:
                contacts(
                    code, f"{label}, Lys33 to C74", target, lysine, chain, cytidine
                )


accession = "Q9P0M9"
fasta = get("https://rest.uniprot.org/uniprotkb/" + accession + ".fasta").text
sequence = SeqIO.read(StringIO(fasta), "fasta").seq
for code in ("7qi4", "6zm5", "6zsa"):
    particle(code, accession, sequence)
