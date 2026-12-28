"""Count polymer residue contacts in the deposited human pre-60S structure."""
import argparse
import gzip
import hashlib
import io
from pathlib import Path

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree


def table(cif, category, columns):
    return zip(*(cif[f"_{category}.{column}"] for column in columns.split()), strict=True)


def contacts(cif):
    chains = {"FB": [], "F": []}
    author = {"FB": "1", "F": "2"}
    columns = ("label_asym_id auth_asym_id label_seq_id auth_comp_id auth_seq_id "
               "pdbx_PDB_ins_code type_symbol occupancy pdbx_PDB_model_num Cartn_x Cartn_y Cartn_z")
    for asym, chain, seq, name, res, ins, element, occupancy, model, x, y, z in table(cif, "atom_site", columns):
        if asym not in chains or model != "1" or seq in {".", "?"}:
            continue
        if element in {"H", "D"} or float(occupancy) <= 0:
            continue
        assert chain == author[asym] and ins in {".", "?"}
        chains[asym].append((name + res, np.array([float(x), float(y), float(z)])))

    rna = chains["F"]
    tree = cKDTree([xyz for _, xyz in rna])
    pairs = set()
    for amino_acid, xyz in chains["FB"]:
        for idx in tree.query_ball_point(xyz, 4):
            nucleotide, other_xyz = rna[idx]
            if np.linalg.norm(xyz - other_xyz) < 4:
                pairs.add((amino_acid, nucleotide))
    return pairs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("structure", type=Path, help="8INF.cif.gz from the PDB archive")
    raw = gzip.decompress(parser.parse_args().structure.read_bytes())
    cif = MMCIF2Dict(io.StringIO(raw.decode()))
    assert cif["_entry.id"] == ["8INF"] and "37491604" in cif["_citation.pdbx_database_id_PubMed"]
    entities = dict(table(cif, "struct_asym", "id entity_id"))
    names = dict(table(cif, "entity", "id pdbx_description"))
    accessions = dict(table(cif, "struct_ref", "entity_id pdbx_db_accession"))
    assert accessions[entities["FB"]] == "E9PRG8" and names[entities["F"]] == "28S rRNA"
    revisions = table(cif, "pdbx_audit_revision_history", "data_content_type major_revision minor_revision revision_date")
    _, major, minor, date = [row for row in revisions if row[0] == "Structure model"][-1]
    pairs = contacts(cif)
    assert ("ARG70", "G207") in pairs and ("ARG23", "A2M4571") in pairs
    print("# RSMC contacts with 28S rRNA in human pre-60S state F′\n")
    print(f"The coordinate depositors are {' and '.join(cif['_audit_author.name'])} "
          f"(mmCIF field `_audit_author.name`). The deposited structure model is revision {major}.{minor} "
          f"({date}). [PDB:8INF](https://doi.org/10.2210/pdb8INF/pdb) · "
          "[PMID:37491604](https://pubmed.ncbi.nlm.nih.gov/37491604/)\n")
    print("In PDB 8INF model 1, RSMC (E9PRG8) is label chain FB, author chain 1, "
          "and 28S rRNA is label chain F, author chain 2.\n")
    print(f"Reanalysis of PDB 8INF found {len(pairs)} distinct RSMC residue–28S nucleotide pairs "
          "with heavy atoms less than 4 Å apart, including RSMC Arg70 and 28S G207.\n")
    print(f"The pairs span {len({aa for aa, _ in pairs})} protein residues and "
          f"{len({nt for _, nt in pairs})} RNA residues. This review counted positive-occupancy "
          "atoms in the two polymers, including modified nucleotides. Restricting the calculation "
          "to standard ATOM records omits the Arg23 contact with 2′-O-methyladenosine 4571. "
          "These counts are calculated from the deposited coordinates.\n")
    print("To reproduce, save the [archived coordinate file](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/in/pdb_00008inf/pdb_00008inf_xyz_v2-0.cif.gz) as `8INF.cif.gz` and run "
          "`python check_8inf.py 8INF.cif.gz` with Biopython, NumPy and SciPy. "
          f"The SHA-256 of the uncompressed mmCIF is `{hashlib.sha256(raw).hexdigest()}`.")


if __name__ == "__main__":
    main()
