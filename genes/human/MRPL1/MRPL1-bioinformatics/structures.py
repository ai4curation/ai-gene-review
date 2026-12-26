"""Measure human uL1m contacts in deposited particles and compare two elongation states."""

import argparse
import gzip
from collections import defaultdict
from hashlib import sha256
from io import StringIO
from pathlib import Path

import numpy as np
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def fetch(url):
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    return response


def read_particle(pdb, directory):
    code = pdb.lower()
    name = code + ".cif.gz"
    path = directory / name if directory else None
    data = (
        path.read_bytes()
        if path and path.exists()
        else fetch(
            f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{code[1:3]}/{name}"
        ).content
    )
    print("mmCIF.gz", pdb, sha256(data).hexdigest(), sep="\t", flush=True)
    cif = MMCIF2Dict(StringIO(gzip.decompress(data).decode()))
    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
    atoms = defaultdict(list)
    fields = "pdbx_PDB_model_num label_alt_id type_symbol label_seq_id auth_asym_id label_entity_id auth_seq_id label_comp_id label_atom_id Cartn_x Cartn_y Cartn_z".split()
    for model, alt, elem, poly, chain, entity, n, res, atom, x, y, z in zip(
        *(cif["_atom_site." + k] for k in fields)
    ):
        if (
            model == "1"
            and alt in (".", "A")
            and elem not in ("H", "D")
            and poly not in ("?", ".")
        ):
            atoms[chain, entity].append(
                ((int(n), res, atom, int(poly)), (float(x), float(y), float(z)))
            )
    maps = fetch(f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{code}").json()[
        code
    ]["UniProt"]
    (target,) = {
        (m["chain_id"], str(m["entity_id"])) for m in maps["Q9BYD6"]["mappings"]
    }
    return names, atoms, target


def measure(pdb, label, target, protein, partner, ligand):
    a, b = (cKDTree([xyz for _, xyz in items]) for items in (protein, ligand))
    distance, nearest = b.query(a.data)
    i = int(np.argmin(distance))

    def atom(spec):
        n, res, at, poly = spec
        return f"{res}{n} {at} (polymer {poly})"

    pairs = {
        (protein[i][0][0], ligand[j][0][0])
        for i, js in enumerate(a.query_ball_tree(b, 4.0))
        for j in js
    }
    print(
        "contact",
        pdb,
        label,
        target,
        atom(protein[i][0]),
        partner,
        atom(ligand[nearest[i]][0]),
        f"{distance[i]:.2f} Å",
        len(pairs),
        sep="\t",
    )


def report(pdb, directory):
    names, atoms, target = read_particle(pdb, directory)
    protein = atoms[target]
    print("protein", pdb, target[0], names[target[1]], "Q9BYD6", sep="\t")
    phosphates = {}
    for (chain, entity), ligand in atoms.items():
        label = names[entity]
        if pdb == "7A5K":
            keep = "OXA1L" in label or label == "mt-tRNA"
        else:
            keep = (
                "16S" in label
                or label in ("E/E-tRNA", "P/E-tRNA", "mRNA", "mitochondrial tRNAVal")
                or label.startswith("39S ribosomal protein L9,")
            )
        if not keep:
            continue
        measure(pdb, label, target[0], protein, chain, ligand)
        if pdb == "7QI5" and "16S" in label:
            p = [a for a in protein if a[0][0] == 292 and a[0][2] == "NH2"]
            r = [a for a in ligand if a[0][0] == 2784 and a[0][2] == "O2'"]
            measure(pdb, label + " / Arg292", target[0], p, chain, r)
        if pdb == "7QI5" and label == "E/E-tRNA":
            for n, at, nt, bond in [(211, "NH2", 21, "OP2"), (221, "CD2", 57, "C2")]:
                p = [a for a in protein if a[0][0] == n and a[0][2] == at]
                r = [a for a in ligand if a[0][0] == nt and a[0][2] == bond]
                measure(pdb, f"{label} / position {n}", target[0], p, chain, r)
        if "16S" in label:
            phosphates = {s[0]: xyz for s, xyz in ligand if s[2] == "P"}
    ca = {s[0]: xyz for s, xyz in protein if s[2] == "CA"}
    return phosphates, ca


def fit_states(first, second):
    ref, ref_ca = first
    mob, mob_ca = second
    shared = sorted(ref.keys() & mob.keys())
    x, y = (np.array([chain[i] for i in shared]) for chain in (mob, ref))
    mask = np.ones(len(x), dtype=bool)
    for label in ("all matched 16S phosphates", "initial residual below 2 Å"):
        xc, yc = x[mask].mean(axis=0), y[mask].mean(axis=0)
        u, _, vt = np.linalg.svd((x[mask] - xc).T @ (y[mask] - yc))
        u[:, -1] *= np.linalg.det(u @ vt)
        rotation = u @ vt
        residual = np.linalg.norm((x - xc) @ rotation + yc - y, axis=1)
        for i in (211, 292):
            delta = np.linalg.norm((mob_ca[i] - xc) @ rotation + yc - ref_ca[i])
            print(
                "7QI6 onto 7QI5",
                label,
                int(mask.sum()),
                f"phosphate RMSD {np.sqrt(np.mean(residual[mask] ** 2)):.3f} Å",
                f"Arg{i} CA",
                f"{delta:.2f} Å",
                sep="\t",
            )
        mask = residual < 2


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--coordinate-dir", type=Path)
    directory = parser.parse_args().coordinate_dir
    fit_states(report("7QI5", directory), report("7QI6", directory))
    report("7A5K", directory)
