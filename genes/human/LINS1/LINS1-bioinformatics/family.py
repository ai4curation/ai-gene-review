"""Tabulate the PTHR16057 release-19 tree leaves with their sequence lengths."""
import argparse
import io
import sqlite3
import zlib
from pathlib import Path

from Bio import SeqIO

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("release_database", type=Path)
args = parser.parse_args()
family = "PTHR16057"
with sqlite3.connect(f"{args.release_database.resolve().as_uri()}?mode=ro", uri=True) as db:
    blob, = db.execute("SELECT sequences FROM family WHERE family = ?", (family,)).fetchone()
    assignments = dict(db.execute(
        "SELECT leaf.accession, node.subfamily FROM leaf JOIN node USING (family, an) WHERE leaf.family = ?",
        (family,),
    ))
sequences = list(SeqIO.parse(io.StringIO(zlib.decompress(blob).decode()), "fasta"))
print("accession\torganism_code\tsubfamily\tsequence_length")
seen = set()
for record in sorted(sequences, key=lambda entry: entry.id):
    organism, _, entry = record.id.split("|")
    accession = entry.removeprefix("UniProtKB=")
    print(accession, organism, assignments[accession], len(record.seq), sep="\t")
    seen.add(accession)
assert set(assignments) == seen
