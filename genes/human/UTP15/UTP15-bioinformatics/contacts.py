# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython==1.85", "scipy==1.16.1"]
# ///
"""Report polymer contacts in PDB 7MQA. Run with uv run contacts.py [7MQA.cif.gz]."""

import argparse
import gzip
import hashlib
import io
from collections import defaultdict
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from scipy.spatial import cKDTree

GENE = "UTP15"
ACCESSION = "Q8TED0"
URL = "https://files.rcsb.org/download/7MQA.cif.gz"
CUTOFF = 4.0


def report(data):
    with gzip.open(io.BytesIO(data), "rt") as stream:
        cif = MMCIF2Dict(stream)
    if cif["_entry.id"] != ["7MQA"]:
        raise ValueError("Expected entry 7MQA")

    names = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"], strict=True))
    polymers = dict(zip(cif["_entity_poly.entity_id"], cif["_entity_poly.type"], strict=True))
    references = zip(cif["_struct_ref.entity_id"], cif["_struct_ref.pdbx_db_accession"], strict=True)
    target, = {entity for entity, accession in references if accession == ACCESSION}

    columns = ("pdbx_PDB_model_num", "type_symbol", "label_entity_id", "auth_asym_id",
               "label_seq_id", "Cartn_x", "Cartn_y", "Cartn_z")
    chains = defaultdict(list)
    residues = defaultdict(list)
    for model, element, entity, chain, seq, x, y, z in zip(
        *(cif["_atom_site." + key] for key in columns), strict=True
    ):
        if model == "1" and element not in {"H", "D", "T"} and entity in polymers:
            chains[entity, chain].append((float(x), float(y), float(z)))
            residues[entity, chain].append(seq)
    target_key, = [key for key in chains if key[0] == target]
    tree = cKDTree(chains[target_key])
    yield f"# {GENE} in the human small-subunit processome"
    yield (f"The deposited human post-A1 SSU processome structure assigns entity {target} to {GENE} "
           f"(UniProt {ACCESSION}, author chain {target_key[1]}). [PDB 7MQA](https://www.rcsb.org/structure/7MQA)")
    yield (f"Reproduce with `uv run contacts.py` or supply the downloaded 7MQA.cif.gz as its argument. "
           f"Distances use model 1, deposited Cartesian coordinates and non-hydrogen atoms. Each partner "
           f"residue is counted once per chain using its polymer sequence ID. All contacting polymer chains "
           f"and all RNA chains are reported. [Coordinates]({URL})")
    yield f"Input mmCIF SHA-256 (uncompressed) `{hashlib.sha256(gzip.decompress(data)).hexdigest()}`."
    for key in sorted(chains, key=lambda k: (int(k[0]), k[1])):
        if key == target_key:
            continue
        entity, chain = key
        distances, _ = tree.query(chains[key])
        touching = np.asarray(residues[key])[distances <= CUTOFF]
        count = len(set(touching))
        name = names[entity].strip()
        if name == "5'ETS rRNA":
            name = "5′ external transcribed spacer"
        if count:
            unit = "residue" if count == 1 else "residues"
            yield f"{GENE} contacts {count} {unit} of {name} within {CUTOFF:.1f} Å. Author chain {chain}."
        elif "ribonucleotide" in polymers[entity]:
            yield f"The nearest modeled {name} atom is {min(distances):.2f} Å from {GENE}. Author chain {chain}."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("coordinates", nargs="?", type=Path)
    args = parser.parse_args()
    if args.coordinates:
        data = args.coordinates.read_bytes()
    else:
        with urlopen(URL, timeout=90) as response:
            data = response.read()
    print("\n\n".join(report(data)))
