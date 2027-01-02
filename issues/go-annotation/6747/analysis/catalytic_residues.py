"""Read Bud32 catalytic and autophosphorylation positions off the PTHR12209 alignment.

Positions are named on yeast Bud32 (UniProtKB:P53323). Each is mapped to an alignment
column by embedding the gapped row in the full sequence, so unaligned stretches that
PANTHER leaves out of a row cannot shift the count.

Run from the repository root, after `just fetch-panther-release`:
    python issues/go-annotation/6747/analysis/catalytic_residues.py > issues/go-annotation/6747/analysis/catalytic_residues.tsv
"""
import sqlite3
import sys

from ai_gene_review.etl import panther_release as pr

DB = "file:.cache/panther_release/PANTHER19.0.sqlite?mode=ro&immutable=1"
FAMILY = "PTHR12209"
YEAST = "P53323"
#: yeast position -> expected residue (PMID:25735745 names all five)
SITES = {52: "K", 161: "D", 182: "D", 187: "S", 189: "S"}


def main() -> None:
    con = sqlite3.connect(DB, uri=True)
    tree, msa, seqs = (
        pr._unpack(b)
        for b in con.execute("select tree, msa, sequences from family where family=?", (FAMILY,)).fetchone()
    )
    nodes, rows, full = pr.parse_tree(tree), pr.parse_fasta(msa), pr.parse_fasta(seqs)
    accession = dict(con.execute("select an, accession from leaf where family=?", (FAMILY,)))
    yeast = next(an for an, acc in accession.items() if acc == YEAST)
    sequence = full[nodes[yeast].long_id]
    embedding = pr.embed_row(rows[yeast], sequence)
    assert embedding is not None
    columns = {}
    for pos, expected in SITES.items():
        assert sequence[pos - 1] == expected, (pos, sequence[pos - 1])
        columns[pos] = pr.column_of_position(embedding, pos)
    out = sys.stdout
    out.write("accession\torganism\t" + "\t".join(f"{r}{p}" for p, r in SITES.items()) + "\n")
    for an in sorted(rows, key=lambda a: nodes[a].long_id):
        cells = ["unaligned" if c is None else rows[an][c] for c in columns.values()]
        out.write("\t".join([accession.get(an, an), nodes[an].long_id.split("|")[0], *cells]) + "\n")


if __name__ == "__main__":
    main()
