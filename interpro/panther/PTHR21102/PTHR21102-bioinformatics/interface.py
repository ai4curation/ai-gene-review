"""Read the two mouse ligand-binding sites in the PANTHER 19 family alignment."""
from pathlib import Path
import sqlite3
import zlib

from ai_gene_review.etl.panther_release import parse_fasta

database = Path(".cache/panther_release/PANTHER19.0.sqlite").resolve()
with sqlite3.connect(f"file:{database}?mode=ro&immutable=1", uri=True) as db:
    blob, = db.execute("SELECT msa FROM family WHERE family = 'PTHR21102'").fetchone()
    alignment = parse_fasta(zlib.decompress(blob).decode())
    accessions = dict(db.execute("SELECT accession, an FROM leaf WHERE family = 'PTHR21102'"))

mouse = alignment[accessions["Q7M750"]]
columns = [i for i, residue in enumerate(mouse) if residue != "-"]
sites = [columns[position - 1] for position in (23, 26)]
assert [mouse[i] for i in sites] == ["K", "D"]
print("Accession | Mouse K23 column | Mouse D26 column")
print("--- | --- | ---")
for accession in ("Q7M750", "Q96PE5", "F6T2B6"):
    row = alignment[accessions[accession]]
    print(" | ".join([accession, *(row[i] for i in sites)]))
