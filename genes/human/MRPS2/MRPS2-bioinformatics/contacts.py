"""Map human uS2m to the deposited chain and count its RNA contacts in model 1."""

import argparse
from collections import defaultdict
import gzip
from hashlib import sha256
from io import StringIO
from pathlib import Path

from Bio.PDB.MMCIF2Dict import MMCIF2Dict
import requests
from scipy.spatial import cKDTree


def record(url):
    response = requests.get(url, timeout=90)
    response.raise_for_status()
    return response


def source(pdb, path):
    data = (
        path.read_bytes()
        if path
        else record(f"https://files.rcsb.org/download/{pdb}.cif.gz").content
    )
    plain = gzip.decompress(data)
    cif = MMCIF2Dict(StringIO(plain.decode()))
    pdbe = "https://www.ebi.ac.uk/pdbe/api"
    mappings = record(f"{pdbe}/mappings/uniprot/{pdb}").json()[pdb]["UniProt"]["Q9Y399"]["mappings"]
    target = {str(row["entity_id"]) for row in mappings}
    if len(target) != 1:
        raise ValueError(f"Expected one human MRPS2 entity: {target}")
    entities = record(f"{pdbe}/pdb/entry/molecules/{pdb}").json()[pdb]
    names = {str(row["entity_id"]): row["molecule_name"][0] for row in entities}
    groups = {target.pop(): "uS2m"}
    for entity, name in names.items():
        low = name.lower()
        if "12s" in low and ("rrna" in low or "ribosomal rna" in low):
            groups[entity] = "12S rRNA"
        elif low in {"messenger rna", "mrna"}:
            groups[entity] = "mRNA"
    print(f"{pdb.upper()}\tmmCIF SHA-256\t{sha256(plain).hexdigest()}")
    atoms = defaultdict(list)
    fields = (
        "pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id "
        "auth_seq_id label_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z"
    ).split()
    for model, alt, entity, chain, residue, auth_id, label_id, atom, elem, x, y, z in zip(
        *(cif["_atom_site." + f] for f in fields)
    ):
        if model == "1" and alt in {".", "A"} and elem not in {"H", "D"} and entity in groups:
            key = (chain, residue, int(auth_id), int(label_id), atom)
            atoms[groups[entity]].append((key, (float(x), float(y), float(z))))
    for entity, kind in sorted(groups.items(), key=lambda p: p[1]):
        if not atoms[kind]:
            raise ValueError(f"No modelled atoms for {kind} in {pdb}")
        chains = ",".join(sorted({a[0] for a, _ in atoms[kind]}))
        print(f"{pdb.upper()}\t{kind}\tentity {entity}\t{names[entity]}\tauthor chain {chains}")
    return atoms


def measure(pdb, label, protein, partner):
    tree = cKDTree([xyz for _, xyz in partner])
    ds, nearest = tree.query([xyz for _, xyz in protein])
    i = ds.argmin()

    def fmt(atom):
        ch, res, auth, poly, name = atom
        return f"{ch} {res}{auth} (polymer {poly}) {name}"

    pairs = {
        (atom[:3], partner[j][0][:3])
        for atom, xyz in protein
        for j in tree.query_ball_point(xyz, 4.0)
    }
    print(
        f"{pdb.upper()}\t{label}\t{len(pairs)} residue pairs within 4.0 Å\tnearest {ds[i]:.2f} Å"
        f"\t{fmt(protein[i][0])} to {fmt(partner[nearest[i]][0])}"
    )


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--cif-dir",
        type=Path,
        help="Optional directory of lowercase PDBID.cif.gz files; download any missing file",
    )
    args = ap.parse_args()
    for pdb in ("3j9m", "7qi4", "6zm5"):
        path = args.cif_dir / (pdb + ".cif.gz") if args.cif_dir else None
        groups = source(pdb, path if path and path.exists() else None)
        for kind in ("12S rRNA", "mRNA"):
            if kind not in groups:
                print(f"{pdb.upper()}\t{kind}\tno corresponding RNA entity")
                continue
            measure(pdb, "uS2m / " + kind, groups["uS2m"], groups[kind])
            for residue, index in (
                ("ARG", 100),
                ("ARG", 110),
                ("ASP", 114),
                ("ARG", 138),
                ("ASN", 178),
                ("ASN", 201),
            ):
                site = [atom for atom in groups["uS2m"] if atom[0][1:3] == (residue, index)]
                if site:
                    measure(pdb, f"uS2m {residue}{index} / " + kind, site, groups[kind])
                else:
                    print(
                        f"{pdb.upper()}\tuS2m {residue}{index}\tresidue absent from deposited model"
                    )


if __name__ == "__main__":
    main()
