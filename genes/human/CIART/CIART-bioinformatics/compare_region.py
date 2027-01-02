"""Compare the experimentally mapped CHRONO repression region in PANTHER 19.0."""
import io
import sqlite3
import zlib
from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.panther_release import embed_row


def fasta(blob):
    return list(SeqIO.parse(io.StringIO(zlib.decompress(blob).decode()), "fasta"))


database = Path(".cache/panther_release/PANTHER19.0.sqlite")
family = "PTHR35441"
with sqlite3.connect(f"file:{database}?mode=ro&immutable=1", uri=True) as connection:
    msa, sequences = connection.execute(
        "SELECT msa, sequences FROM family WHERE family = ?", (family,)
    ).fetchone()
    leaves = connection.execute(
        "SELECT accession, leaf.an, subfamily FROM leaf JOIN node USING (family, an) "
        "WHERE family = ? ORDER BY subfamily, accession", (family,)
    ).fetchall()

full = {record.id.split("|")[-1].split("=")[-1]: record for record in fasta(sequences)}
aligned = {record.id: str(record.seq) for record in fasta(msa)}
human_node = next(node for accession, node, _ in leaves if accession == "Q8N365")
reference = aligned[human_node]
mapping = embed_row(reference, str(full["Q8N365"].seq))
assert mapping is not None
columns = [i for i, (position, certain) in enumerate(mapping) if certain and 111 <= position <= 264]
print(f"{len(columns)} of 154 human residues map unambiguously to alignment columns.")
print()
print("| Accession | Organism | Subfamily | Length | Aligned residues | Identical residues |")
print("|---|---|---|---:|---:|---:|")
for accession, node, subfamily in leaves:
    record = full[accession]
    organism = record.id.split("|")[0]
    row = aligned[node]
    covered = sum(row[i] != "-" for i in columns)
    identical = sum(row[i] == reference[i] for i in columns)
    print(f"| {accession} | {organism} | {subfamily} | {len(record.seq)} | {covered} | {identical} |")
