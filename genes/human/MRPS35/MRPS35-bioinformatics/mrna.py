"""Measure the reported human mS35 Glu45 to mitochondrial mRNA contact in PDB 7QI4."""

import gzip
import hashlib
import io
from math import dist
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict

mapping = requests.get(
    "https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/7qi4", timeout=30
)
mapping.raise_for_status()
(entry,) = mapping.json()["7qi4"]["UniProt"]["P82673"]["mappings"]
chain = entry["chain_id"]
print(
    f"7QI4: P82673 residues {entry['unp_start']}–{entry['unp_end']} map to mS35 author chain {chain}."
)
response = requests.get("https://files.rcsb.org/download/7QI4.cif.gz", timeout=50)
response.raise_for_status()
data = gzip.decompress(response.content)
cif = MMCIF2Dict(io.StringIO(data.decode()))
entities = dict(zip(cif["_entity.id"], cif["_entity.pdbx_description"]))
atoms = [(chain, "GLU", "45", "N"), ("Az", "A", "21", "OP2")]
xyz = {}
columns = [
    "pdbx_PDB_model_num",
    "label_alt_id",
    "auth_asym_id",
    "auth_comp_id",
    "auth_seq_id",
    "auth_atom_id",
    "label_entity_id",
    "Cartn_x",
    "Cartn_y",
    "Cartn_z",
]
for model, alt, chain, base, position, atom, entity, x, y, z in zip(
    *(cif["_atom_site." + column] for column in columns)
):
    key = (chain, base, position, atom)
    if model == "1" and alt in (".", "A") and key in atoms:
        xyz[key] = tuple(map(float, (x, y, z)))
        print(key, entities[entity], xyz[key])
print("7QI4 SHA-256", hashlib.sha256(data).hexdigest())
print(
    f"7QI4, model 1: mS35 chain A1 GLU45 N to mRNA chain Az A21 OP2, {dist(xyz[atoms[0]], xyz[atoms[1]]):.2f} angstrom."
)
