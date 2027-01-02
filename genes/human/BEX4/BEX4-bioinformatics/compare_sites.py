"""Compare BEX4 interaction regions and the putative FEM1B-contact Cys in PANTHER 19."""
import zlib
import io
import sqlite3
from pathlib import Path

from Bio import SeqIO

family = "PTHR13987"
db = Path(".cache/panther_release/PANTHER19.0.sqlite")
with sqlite3.connect(f"file:{db}?mode=ro&immutable=1", uri=True) as conn:
    blob, = conn.execute("SELECT msa FROM family WHERE family=?", (family,)).fetchone()
    leaves = dict(conn.execute("SELECT accession, an FROM leaf WHERE family=?", (family,)))
aligned = {r.id: str(r.seq) for r in SeqIO.parse(io.StringIO(zlib.decompress(blob).decode()), "fasta")}
human = aligned[leaves["Q9NWD9"]]
columns = [i for i, aa in enumerate(human) if aa != "-"]
assert len(columns) == 120 and human[columns[116]] == "C"
print("| Accession | BEX4 31–90 identical / 60 | BEX4 61–120 identical / 60 | Human 115–120 aligned |")
print("|---|---:|---:|---|")
for accession, node in sorted(leaves.items()):
    seq = aligned[node]
    def identical(start, stop):
        return sum(seq[i] == human[i] for i in columns[start - 1:stop])
    tail = "".join(seq[i] for i in columns[114:120])
    print(f"| {accession} | {identical(31, 90)} | {identical(61, 120)} | {tail} |")
