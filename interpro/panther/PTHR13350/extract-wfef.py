"""Print the PANTHER 19.0 alignment at the human INTS8 PP2A docking motif."""
import sqlite3
import zlib
from pathlib import Path


def fasta(blob):
    entries = zlib.decompress(blob).decode().split(">")[1:]
    return {s.splitlines()[0]: "".join(s.splitlines()[1:]) for s in entries}


path = Path(".cache/panther_release/PANTHER19.0.sqlite").resolve()
with sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True) as db:
    sequences, alignment = db.execute(
        "SELECT sequences, msa FROM family WHERE family = 'PTHR13350'"
    ).fetchone()
    leaves = db.execute(
        "SELECT accession, an FROM leaf WHERE family = 'PTHR13350' ORDER BY accession"
    ).fetchall()
sequences = fasta(sequences)
alignment = fasta(alignment)
organisms = {k.split("=")[-1]: k.split("|")[0] for k in sequences}
human = next(seq for key, seq in sequences.items() if key.endswith("=Q75QN2"))
assert human[23:29] == "WFEFLL"
anchor = alignment[dict(leaves)["Q75QN2"]]
column = anchor.index("CWFEFLLEES") + 1
print("accession\torganism\taligned_human_24_29")
for accession, node in leaves:
    print(accession, organisms[accession], alignment[node][column:column + 6], sep="\t")
