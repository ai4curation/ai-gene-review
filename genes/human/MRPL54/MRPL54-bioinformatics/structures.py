"""Measure human, fungal and plant mL54 ribosomal contacts in deposited mmCIF models using SIFTS and named RNA entities."""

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
    all_maps = get(api + "mappings/uniprot/" + code).json()[code]["UniProt"]
    maps = all_maps[accession]["mappings"]
    (target,) = {m["chain_id"] for m in maps}
    molecules = get(api + "pdb/entry/molecules/" + code).json()[code]
    if accession == "Q6P161":
        (l11,) = {m["chain_id"] for m in all_maps["Q9Y3B7"]["mappings"]}
        partners = {l11: "uL11m (Q9Y3B7)"}
    else:
        (l11,) = {
            c
            for m in molecules
            if "uL11m" in m["molecule_name"][0]
            for c in m["in_chains"]
        }
        partners = {l11: "uL11m"}
    rna_labels = (
        "16S mitochondrial rRNA",
        "16S ribosomal RNA",
        "26S rRNA",
        "RNA (2820-MER)",
    )
    for m in molecules:
        label = m["molecule_name"][0]
        if (
            m["molecule_type"] == "polyribonucleotide" and label in rna_labels
        ) or "OXA1L" in label:
            for chain in m["in_chains"]:
                partners[chain] = label
    assert any(label in rna_labels for label in partners.values()), code
    url = f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{code[1:3]}/{code}.cif.gz"
    data = get(url).content
    print("mmCIF.gz", code, sha256(data).hexdigest(), sep="\t")
    atoms, cols = defaultdict(list), []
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
                if poly not in (".", "?") and (chain == target or chain in partners):
                    atoms[chain].append(
                        (res, int(num), atom, int(poly), (float(x), float(y), float(z)))
                    )
    protein = atoms[target]
    positions = {a[1]: a[0] for a in protein}
    if accession == "Q6P161":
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
        "ordered author residues",
        sep="\t",
    )
    for chain, label in partners.items():
        if not atoms[chain]:
            continue
        contacts(code, label, target, protein, chain, atoms[chain])
        if code == "7qi4" and chain == l11:
            for position, atom, other, second in [
                (77, "CB", 64, "CD1"),
                (78, "CD1", 59, "O"),
            ]:
                contacts(
                    code,
                    f"{label} site {position}",
                    target,
                    [a for a in protein if a[1:3] == (position, atom)],
                    chain,
                    [a for a in atoms[chain] if a[1:3] == (other, second)],
                )
        if accession == "Q6P161" and chain == l11:
            loop = [a for a in protein if 72 <= a[1] <= 90]
            if loop:
                contacts(
                    code,
                    "mL54 residues 72–90 / " + label,
                    target,
                    loop,
                    chain,
                    atoms[chain],
                )


for accession, codes in [
    ("Q6P161", ("7qi4", "5ool", "5oom", "6zm5")),
    ("Q7SCZ3", ("6yws",)),
    ("A0A0D3B980", ("9evs",)),
]:
    fasta = get("https://rest.uniprot.org/uniprotkb/" + accession + ".fasta").text
    sequence = SeqIO.read(StringIO(fasta), "fasta").seq
    for code in codes:
        particle(code, accession, sequence)
