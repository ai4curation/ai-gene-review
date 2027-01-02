"""Map human bS6m to the deposited chain and measure its ribosomal interfaces in model 1."""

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
    mappings = record(f"{pdbe}/mappings/uniprot/{pdb}").json()[pdb]["UniProt"][
        "P82932"
    ]["mappings"]
    target = {str(row["entity_id"]) for row in mappings}
    if len(target) != 1:
        raise ValueError(f"Expected one human MRPS6 entity: {target}")
    entities = record(f"{pdbe}/pdb/entry/molecules/{pdb}").json()[pdb]
    names = {str(row["entity_id"]): row["molecule_name"][0] for row in entities}
    components = {str(row["entity_id"]): row.get("chem_comp_ids") or [] for row in entities}
    groups = {target.pop(): "bS6m"}
    for entity, name in names.items():
        low = name.lower()
        entity_chem = components[entity]
        if "FES" in entity_chem:
            groups[entity] = "2Fe-2S"
        elif "12s" in low and ("rrna" in low or "ribosomal rna" in low):
            groups[entity] = "12S rRNA"
        elif low in {"messenger rna", "mrna"}:
            groups[entity] = "mRNA"
        elif "bs18m" in low or "protein s18c" in low:
            groups[entity] = "bS18m"
    print(f"{pdb.upper()}\tmmCIF SHA-256\t{sha256(plain).hexdigest()}")
    atoms = defaultdict(list)
    fields = (
        "pdbx_PDB_model_num label_alt_id label_entity_id auth_asym_id auth_comp_id "
        "auth_seq_id label_seq_id auth_atom_id type_symbol Cartn_x Cartn_y Cartn_z"
    ).split()
    for (
        model,
        alt,
        entity,
        chain,
        residue,
        auth_id,
        label_id,
        atom,
        elem,
        x,
        y,
        z,
    ) in zip(*(cif["_atom_site." + f] for f in fields)):
        if (
            model == "1"
            and alt in {".", "A"}
            and elem not in {"H", "D"}
            and entity in groups
        ):
            key = (chain, residue, int(auth_id), int(label_id) if label_id.isdigit() else None, atom)
            atoms[groups[entity]].append((key, (float(x), float(y), float(z))))
    for entity, kind in sorted(groups.items(), key=lambda p: p[1]):
        if not atoms[kind]:
            raise ValueError(f"No modelled atoms for {kind} in {pdb}")
        chains = ",".join(sorted({a[0] for a, _ in atoms[kind]}))
        print(
            f"{pdb.upper()}\t{kind}\tentity {entity}\t{names[entity]}\tauthor chain {chains}"
        )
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


def cluster_ligands(pdb, groups):
    if "2Fe-2S" not in groups:
        print(f"{pdb.upper()}\tno deposited FES entity")
        return
    irons = [(key, xyz) for key, xyz in groups["2Fe-2S"] if key[4].startswith("FE")]
    cys105 = [xyz for key, xyz in groups["bS6m"] if key[1:3] == ("CYS", 105) and key[4] == "SG"]
    if len(cys105) != 1:
        raise ValueError(f"Expected one bS6m Cys105 sulfur in {pdb}")
    tree = cKDTree([xyz for _, xyz in irons])
    distance, index = tree.query(cys105[0])
    if distance > 3.0:
        raise ValueError(f"No modeled Fe within 3.0 Å of bS6m Cys105 in {pdb}")
    cluster = irons[index][0][:3]
    same_cluster = [(key, xyz) for key, xyz in irons if key[:3] == cluster]
    sites = cKDTree([xyz for _, xyz in same_cluster])
    for name in ("bS6m", "bS18m"):
        for key, xyz in groups[name]:
            if key[1] == "CYS" and key[4] == "SG":
                d, i = sites.query(xyz)
                if d <= 3.0:
                    iron = same_cluster[i][0]
                    print(f"{pdb.upper()}\t{name} {key[0]} Cys{key[2]} SG\t"
                          f"{iron[0]} FES{iron[2]} {iron[4]}\t{d:.2f} Å")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cif-dir", type=Path, help="Directory of cached lowercase PDBID.cif.gz files"
    )
    args = parser.parse_args()
    for pdb in ("3j9m", "7qi4", "6zm5"):
        path = args.cif_dir / (pdb + ".cif.gz") if args.cif_dir else None
        groups = source(pdb, path if path and path.exists() else None)
        protein = groups["bS6m"]
        measure(pdb, "bS6m / 12S rRNA", protein, groups["12S rRNA"])
        if "bS18m" in groups:
            measure(pdb, "bS6m / bS18m", protein, groups["bS18m"])
        cluster_ligands(pdb, groups)
        if "mRNA" in groups:
            measure(pdb, "bS6m / mRNA", protein, groups["mRNA"])
        else:
            print(f"{pdb.upper()}\tmRNA\tno corresponding RNA entity")


if __name__ == "__main__":
    main()
