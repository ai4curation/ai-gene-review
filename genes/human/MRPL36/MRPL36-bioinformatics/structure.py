"""Measure bL36m zinc and large-subunit RNA contacts in human and yeast PDB entries."""

from collections import defaultdict
from dataclasses import dataclass
import gzip
from hashlib import sha256
from io import BytesIO, StringIO

from Bio import SeqIO
from Bio.Data.PDBData import protein_letters_3to1_extended
import requests
from scipy.spatial import cKDTree


@dataclass
class Atom:
    chain: str
    residue: str
    author_position: int
    polymer_position: str
    name: str
    xyz: tuple

    def describe(self):
        return f"{self.chain} {self.residue}{self.author_position} {self.name} (polymer {self.polymer_position})"


def fetch(url):
    response = requests.get(url, timeout=120)
    response.raise_for_status()
    return response


def particle(code, accession, ligand_positions, rna_site):
    base = "https://www.ebi.ac.uk/pdbe/api/"
    maps = fetch(base + "mappings/uniprot/" + code).json()[code]["UniProt"]
    entities = fetch(base + "pdb/entry/molecules/" + code).json()[code]
    mappings = maps[accession]["mappings"]
    (protein_id,) = {m["entity_id"] for m in mappings}
    chains = {m["chain_id"] for m in mappings}
    (rna,) = [m for m in entities if m["molecule_type"] == "polyribonucleotide"
              and m["molecule_name"][0].startswith(("16S ", "21S "))]
    (zinc,) = [m for m in entities if m["molecule_name"][0].upper() == "ZINC ION"]
    ids = {protein_id: accession, rna["entity_id"]: "rRNA", zinc["entity_id"]: "Zn"}
    for m in entities:
        if m["entity_id"] in ids:
            print("PDBe molecule", code, m["entity_id"], ids[m["entity_id"]],
                  m["molecule_name"][0], ",".join(sorted(m["in_chains"])), sep="\t")
    if code == "3j6b":
        for other in sorted({m["chain_id"] for m in maps["P36531"]["mappings"]}):
            print("distinct yeast Mrpl36", code, "P36531", other, sep="\t")
    seq = SeqIO.read(StringIO(fetch(f"https://rest.uniprot.org/uniprotkb/{accession}.fasta").text), "fasta").seq
    data = fetch(f"https://files.wwpdb.org/pub/pdb/data/structures/divided/mmCIF/{code[1:3]}/{code}.cif.gz").content
    print("mmCIF.gz", code, sha256(data).hexdigest(), sep="\t")
    wanted = "pdbx_PDB_model_num label_alt_id type_symbol label_entity_id auth_asym_id label_comp_id auth_seq_id label_seq_id label_atom_id Cartn_x Cartn_y Cartn_z".split()
    columns, indices, atoms = [], [], defaultdict(list)
    with gzip.open(BytesIO(data), "rt") as source:
        for line in source:
            if line.startswith("_atom_site."):
                columns.append(line.strip().split(".", 1)[1])
            elif columns and line.startswith("#"):
                break
            elif columns and line.startswith(("ATOM ", "HETATM ")):
                if not indices:
                    indices = [columns.index(field) for field in wanted]
                row = line.split()
                model, alt, element, entity, chain, residue, number, poly, name, x, y, z = (row[i].strip('"') for i in indices)
                if model != "1" or alt not in (".", "A") or element in ("H", "D"):
                    continue
                kind = ids.get(int(entity))
                if kind and (kind != accession or chain in chains):
                    atoms[kind].append(Atom(chain, residue, int(number), poly, name, tuple(map(float, (x, y, z)))))
    protein = atoms[accession]
    assert all(protein_letters_3to1_extended[a.residue] == seq[a.author_position - 1] for a in protein)
    for group in ("Zn", "rRNA"):
        partner = atoms[group]
        index = cKDTree([atom.xyz for atom in partner])
        sites = [(position, "SG" if seq[position - 1] == "C" else "ND1") for position in ligand_positions]
        groups = [[a for a in protein if (a.author_position, a.name) == site] for site in sites] if group == "Zn" else [protein]
        if group == "rRNA" and rna_site is not None:
            groups.append([a for a in protein if (a.author_position, a.name) == rna_site])
        ion_ids = set()
        for selected in groups:
            distances, indices = index.query([a.xyz for a in selected])
            i = int(distances.argmin())
            a, b = selected[i], partner[indices[i]]
            print("contact", code, accession, a.describe(), group, b.describe(), f"{distances[i]:.3f} Å", sep="\t")
            if group == "Zn":
                ion_ids.add(b.describe())
        if group == "Zn" and len(ion_ids) != 1:
            raise ValueError(f"Donors in {code} approach different ions: {ion_ids}")


particle("7qi4", "Q9P0J6", (76, 79, 92, 98), (88, "NE1"))
particle("5ool", "Q9P0J6", (76, 79, 92, 98), (85, "NH2"))
particle("3j6b", "O14464", (66, 69, 82, 88), None)
