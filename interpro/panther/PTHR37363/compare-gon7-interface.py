"""Report coverage and identity of the two ordered human GON7 interface segments.

Run from the repository root after installing the PANTHER 19.0 release.
Positions use the human GON7 sequence. PMID:31481669 defines the segments.
"""
import sqlite3
import zlib
from pathlib import Path


def fasta(blob):
    records = zlib.decompress(blob).decode().split(">")[1:]
    return {r.splitlines()[0]: "".join(r.splitlines()[1:]) for r in records}


family = "PTHR37363"
db_path = Path(".cache/panther_release/PANTHER19.0.sqlite").resolve()
with sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True) as db:
    seq_blob, aln_blob = db.execute(
        "SELECT sequences, msa FROM family WHERE family = ?", (family,)
    ).fetchone()
    leaves = dict(db.execute("SELECT accession, an FROM leaf WHERE family = ?", (family,)))

full = fasta(seq_blob)
aligned = fasta(aln_blob)
species = {key.split("=")[-1]: key.split("|")[0] for key in full}
anchor = aligned[leaves["Q9BXV9"]]
human_seq = next(seq for key, seq in full.items() if key.endswith("=Q9BXV9"))
columns = [i for i, aa in enumerate(anchor) if aa != "-"]
assert "".join(anchor[i] for i in columns[:50]) == human_seq[:50]
print("accession\torganism\thairpin_1_20\thelix_25_50\tidentical_of_46\tcovered_of_46")
for acc, node in sorted(leaves.items()):
    row = aligned[node]
    hairpin = "".join(row[i] for i in columns[:20])
    helix = "".join(row[i] for i in columns[24:50])
    region = hairpin + helix
    ref = human_seq[:20] + human_seq[24:50]
    identical = sum(a == b for a, b in zip(region, ref, strict=True))
    covered = sum(a not in "-X" for a in region)
    print(acc, species[acc], hairpin, helix, identical, covered, sep="\t")
