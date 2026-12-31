"""Count aligned zinc ligands below PAINT nodes in the local PANTHER 19.0 release.

Run from the repository root with PYTHONPATH=src, after fetching the PANTHER
release. Positions use UniProt numbering, including the initiator.
"""
import csv
from pathlib import Path

from ai_gene_review.etl.gene_phylo import FamilyAlignment
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position

FAMILY = "PTHR12736"
ANCHOR = "O43813"
ZINC_POSITIONS = (276, 322, 323)  # UniProt O43813, PMID:19528316
HERE = Path(__file__).resolve().parent


def main():
    release = PantherRelease()
    tree = release.tree(FAMILY)
    alignment = FamilyAlignment(tree, release.alignment(FAMILY), release.sequences(FAMILY))
    anchor = tree.find_leaf(f"UniProtKB:{ANCHOR}")
    columns = [column_of_position(alignment.embedding(anchor), p) for p in ZINC_POSITIONS]
    assert all(i is not None for i in columns)
    assert "".join(alignment.rows[anchor][i] for i in columns) == "CCH"

    def triad(node):
        row = alignment.rows.get(node)
        return "".join(row[i].upper() for i in columns) if row else "???"

    leaves = tree.leaves_below(tree.root)
    with (HERE / "family.tsv").open("w") as stream:
        write = csv.writer(stream, delimiter="\t", lineterminator="\n").writerow
        write(["source", "subject", "result"])
        write(["PANTHER release", FAMILY, release.manifest()["release"]])
        for sf in sorted({tree.subfamily_of[an] for an in leaves}):
            group = [an for an in leaves if tree.subfamily_of[an] == sf]
            count = sum(triad(an) == "CCH" for an in group)
            write(["subfamily", sf, f"{len(group)} leaves; {count} with CCH at O43813-aligned positions 276/322/323"])
        for an in leaves:
            leaf = tree.leaf(an)
            if leaf.organism not in {"HUMAN", "MOUSE", "ARATH"}:
                continue
            embedded = alignment.embedding(an)
            positions = [str(embedded[i][0]) if embedded and embedded[i][1] and embedded[i][0] else "?" for i in columns]
            sequence = alignment.sequence(an) or ""
            write(["member", leaf.accession, f"{leaf.organism} {tree.subfamily_of[an]}; "
                   f"{len(sequence)} aa; N terminus {sequence[:8]}; aligned zinc sites {triad(an)} at {'/'.join(positions)}"])
        with (HERE / f"{FAMILY}-paint.tsv").open() as paint:
            nodes = sorted({r["node"] for r in csv.DictReader(paint, delimiter="\t")})
        lancl2 = tree.find_leaf("UniProtKB:Q9NS86")
        ancestor = tree.mrca(anchor, lancl2)
        descendants = tree.leaves_below(ancestor)
        labels = sorted({tree.subfamily_of[an] for an in descendants})
        write(["common ancestor", tree.ptn_of[ancestor],
               f"O43813 and Q9NS86; {len(descendants)} descendants; {', '.join(labels)}"])
        for node in nodes:
            group = tree.leaves_below(tree.an_of[node])
            cch = sum(triad(an) == "CCH" for an in group)
            gly = sum((alignment.sequence(an) or "")[1:2] == "G" for an in group)
            known = sum(bool(alignment.sequence(an)) for an in group)
            if node == "PTN002653565":
                for an in group:
                    seq = alignment.sequence(an)
                    if seq and seq[1:2] != "G":
                        leaf = tree.leaf(an)
                        write(["SF11 N terminus", leaf.accession, f"{leaf.organism}; {seq[:12]}"])
            write(["node", node, f"{len(group)} descendants; CCH in {cch}/{len(group)} aligned rows; "
                   f"Gly2 in {gly}/{known} available full-length sequences"])


if __name__ == "__main__":
    main()
