from Bio import Align
from Bio.Align import substitution_matrices
import requests

m = requests.get("https://www.ebi.ac.uk/pdbe/api/pdb/entry/molecules/9gyt", timeout=20)
m.raise_for_status()
(model,) = [
    x
    for x in m.json()["9gyt"]
    if x.get("molecule_name") == ["mS35"] and "a" in x.get("in_chains", ())
]
aligner = Align.PairwiseAligner(
    mode="global",
    substitution_matrix=substitution_matrices.load("BLOSUM62"),
    open_gap_score=-10,
    extend_gap_score=-0.5,
)
for ac in ["A0A1P8B5A6", "Q9LJQ6"]:
    u = requests.get("https://rest.uniprot.org/uniprotkb/" + ac + ".json", timeout=20)
    u.raise_for_status()
    data = u.json()
    seq = data["sequence"]["value"]
    hit = aligner.align(model["sequence"], seq)[0]
    count = hit.counts()
    aligned = count.identities + count.mismatches
    print(
        f"9GYT chain a (mS35), {model['length']} residues: {ac} sequence version {data['entryAudit']['sequenceVersion']}, {len(seq)} residues; {count.identities} identical of {aligned} aligned residue pairs."
    )
