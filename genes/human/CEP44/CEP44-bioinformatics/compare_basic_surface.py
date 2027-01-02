"""Compare the five experimentally mutated basic residues of CEP44 in PANTHER 19.0."""
import io
import sqlite3
import zlib
from pathlib import Path

from Bio import SeqIO

from ai_gene_review.etl.panther_release import embed_row


def fasta(blob):
    return list(SeqIO.parse(io.StringIO(zlib.decompress(blob).decode()), "fasta"))


database = Path(".cache/panther_release/PANTHER19.0.sqlite")
family = "PTHR31477"
with sqlite3.connect(f"file:{database}?mode=ro&immutable=1", uri=True) as connection:
    tree, msa, sequences = connection.execute(
        "SELECT tree, msa, sequences FROM family WHERE family = ?", (family,)
    ).fetchone()
# The tree blob includes an accession mapping for each alignment row.
leaves = []
for line in zlib.decompress(tree).decode().splitlines():
    if line.startswith("AN") and "|UniProtKB=" in line:
        node, description = line.rstrip(";").split(":", 1)
        leaves.append((description.rsplit("|UniProtKB=", 1)[1], node))
leaves.sort()

full = {record.id.split("|")[-1].split("=")[-1]: record for record in fasta(sequences)}
aligned = {record.id: str(record.seq) for record in fasta(msa)}
human_node = next(node for accession, node in leaves if accession == "Q9C0F1")
reference = aligned[human_node]
mapping = embed_row(reference, str(full["Q9C0F1"].seq))
assert mapping is not None
sites = (68, 72, 79, 82, 88)
columns = {position: i for i, (position, certain) in enumerate(mapping) if certain and position in sites}
assert len(columns) == len(sites)
assert "".join(reference[columns[p]] for p in sites) == "KRKRK"
print("| Accession | Organism | Length | Aligned residues at human 68, 72, 79, 82, 88 | Basic residues |")
print("|---|---|---:|---|---:|")
for accession, node in leaves:
    record = full[accession]
    organism = record.id.split("|")[0]
    residues = "".join(aligned[node][columns[p]] for p in sites)
    basic = sum(aa in "KR" for aa in residues)
    print(f"| {accession} | {organism} | {len(record.seq)} | {residues} | {basic} |")
