"""Measure bL32m contacts in deposited mmCIF models using SIFTS and named RNA entities."""

from collections import defaultdict
from hashlib import sha256
from io import BytesIO, StringIO
from itertools import combinations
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


def zinc_sites(code, target, atoms, ions):
    sulfurs = [a for a in atoms if a[0] == "CYS" and a[2] == "SG"]
    for chain, ion in ions:
        vectors = xyz(sulfurs) - ion[-1]
        bonds = np.linalg.norm(vectors, axis=1)
        hits = np.flatnonzero(bonds < 3.0)
        if not hits.size:
            continue
        angles = []
        for i, j in combinations(hits, 2):
            cosine = np.dot(vectors[i], vectors[j]) / (bonds[i] * bonds[j])
            angles.append(np.degrees(np.arccos(np.clip(cosine, -1, 1))))
        print(
            "zinc",
            code,
            target,
            f"{chain}:ZN{ion[1]}",
            ", ".join(f"Cys{sulfurs[i][1]} SG {bonds[i]:.2f} Å" for i in hits),
            "S-Zn-S angles " + ", ".join(f"{a:.1f}" for a in angles),
            sep="\t",
        )


def particle(code, accession, sequence):
    api = "https://www.ebi.ac.uk/pdbe/api/"
    maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"][accession][
        "mappings"
    ]
    (target,) = {m["chain_id"] for m in maps}
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    partners = {}
    for m in molecules:
        label = m["molecule_name"][0]
        if (
            m["molecule_type"] == "polyribonucleotide"
            and label.startswith(("16S", "21S"))
        ) or "OXA1L" in label:
            for chain in m["in_chains"]:
                partners[chain] = label
    assert any(label.startswith(("16S", "21S")) for label in partners.values()), code
    url = f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{code[1:3]}/{code}.cif.gz"
    data = get(url).content
    print("mmCIF.gz", code, sha256(data).hexdigest(), sep="\t")
    atoms, ions, cols = defaultdict(list), [], []
    fields = "pdbx_PDB_model_num label_alt_id type_symbol auth_asym_id label_seq_id auth_seq_id label_comp_id label_atom_id Cartn_x Cartn_y Cartn_z".split()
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
                model, alt, el, chain, poly, num, res, atom, x, y, z = (
                    row[i].strip('"') for i in indices
                )
                if model != "1" or alt not in (".", "A") or el in ("H", "D"):
                    continue
                if el == "ZN":
                    ions.append(
                        (
                            chain,
                            (res, int(num), atom, poly, (float(x), float(y), float(z))),
                        )
                    )
                elif poly not in (".", "?") and (chain == target or chain in partners):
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
    for chain, label in partners.items():
        contacts(code, label, target, protein, chain, atoms[chain])
        if code == "7qi4" and label.startswith("16S"):
            contacts(
                code,
                label + " Arg84 NH2 to A2306 O2'",
                target,
                [a for a in protein if a[1:3] == (84, "NH2")],
                chain,
                [a for a in atoms[chain] if a[:3] == ("A", 2306, "O2'")],
            )
    zinc_sites(code, target, protein, ions)


for accession, codes in [
    ("Q9BYC8", ("7qi4", "5ool", "5oom", "6zm5")),
    ("P25348", ("5mrc",)),
]:
    fasta = get("https://rest.uniprot.org/uniprotkb/" + accession + ".fasta").text
    sequence = SeqIO.read(StringIO(fasta), "fasta").seq
    for code in codes:
        particle(code, accession, sequence)
