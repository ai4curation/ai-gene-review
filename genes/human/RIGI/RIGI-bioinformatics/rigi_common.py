"""Shared helpers for the RIG-I structural analysis (no results are hardcoded here)."""
import json, pathlib, time
import requests
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from Bio.PDB.MMCIFParser import MMCIFParser
from Bio.SeqUtils import seq1

HERE = pathlib.Path(__file__).parent
DATA = HERE / "data"
RES = HERE / "results"
RES.mkdir(exist_ok=True)
ACC = "O95786"

def canonical_seq():
    lines = (DATA / f"{ACC}.fasta").read_text().splitlines()
    return "".join(l.strip() for l in lines[1:])

def fetch_cif(pdb_id):
    p = DATA / f"{pdb_id.lower()}.cif"
    if not p.exists():
        for i in range(5):
            r = requests.get(f"https://files.rcsb.org/download/{pdb_id.upper()}.cif", timeout=120)
            if r.status_code == 200:
                p.write_text(r.text)
                break
            time.sleep(3)
        else:
            r.raise_for_status()
    return p

def load(pdb_id, path=None):
    path = path or fetch_cif(pdb_id)
    s = MMCIFParser(QUIET=True, auth_residues=True).get_structure(pdb_id, str(path))
    return s[0], MMCIF2Dict(str(path))

def aslist(x):
    return x if isinstance(x, list) else [x]

def polymer_residues(chain):
    """Standard amino-acid residues of a chain as {author_number: (resname1, residue)}."""
    out = {}
    for r in chain:
        if r.id[0] == " " and r.id[2] == " ":
            a = seq1(r.get_resname(), undef_code="X")
            if a != "X":
                out[r.id[1]] = (a, r)
    return out

def numbering_check(chain, seq):
    """Compare author residue numbers with the canonical UniProt sequence.

    Returns (n_compared, n_identical, mismatches) where mismatches is a list of
    (position, uniprot_aa, structure_aa). Engineered or disease substitutions show up here.
    """
    res = polymer_residues(chain)
    mism, n, ok = [], 0, 0
    for num, (a, _) in sorted(res.items()):
        if 1 <= num <= len(seq):
            n += 1
            if seq[num - 1] == a:
                ok += 1
            else:
                mism.append((num, seq[num - 1], a))
    return n, ok, mism

def uniprot_features():
    u = json.loads((DATA / f"{ACC}.json").read_text())
    return u["features"]
