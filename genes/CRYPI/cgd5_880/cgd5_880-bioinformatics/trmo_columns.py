"""Place the deposited Q5CRZ6 sequence in the fixed PANTHER 19.0 TrmO alignment."""

import argparse
import csv
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

from Bio import SeqIO
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease, embed_row


def place(sequence, start, family_file, columns):
    """Return one-based query positions and residues at the reference columns."""
    query = family_file.with_name("query.fa")
    query.write_text(f">Q5CRZ6\n{sequence}\n")
    subprocess.run(
        ["mafft", "--quiet", "--auto", "--thread", "1", "--add", str(query),
         "--keeplength", "--mapout", str(family_file)],
        check=True, stdout=subprocess.DEVNULL,
    )
    placed = {}
    with query.with_suffix(".fa.map").open() as handle:
        rows = csv.reader(line for line in handle if not line.startswith((">", "#")))
        for residue, query_pos, column in rows:
            if column.strip() != "-":
                pos = int(query_pos)
                assert sequence[pos - 1] == residue.strip().upper()
                placed[int(column)] = f"{residue.strip().upper()}{start + pos - 1}"
    return [placed.get(column, "-") for column in columns]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    release = PantherRelease(parser.parse_args().db)
    if release.manifest()["release"] != "19.0":
        raise ValueError("Expected PANTHER 19.0")
    family = "PTHR12818"
    tree = release.tree(family)
    rows = release.alignment(family)
    anchor = tree.find_leaf("UniProtKB:P28634")
    sequence = release.sequences(family)[tree.nodes[anchor].long_id]
    mapping = embed_row(rows[anchor], sequence)
    columns = [mapping.index((pos, True)) + 1 for pos in range(194, 200)]
    print("P28634 positions 194-199, PANTHER columns:", *columns)
    for acc in ("P28634", "Q9BU70", "Q54CD3", "F0ZXQ8"):
        row = rows[tree.find_leaf("UniProtKB:" + acc)]
        print(acc, "".join(row[col - 1] for col in columns))
    if tree.find_leaf("UniProtKB:Q5CRZ6") is not None:
        raise ValueError("Expected the query to be outside the fixed tree")
    record = Path(__file__).resolve().parents[1] / "cgd5_880-uniprot.txt"
    query = str(SeqIO.read(record, "swiss").seq)
    with TemporaryDirectory() as directory:
        family_file = Path(directory) / "PTHR12818.fa"
        family_file.write_text("".join(f">{node}\n{row}\n" for node, row in rows.items()))
        for start, end in ((1, len(query)), (137, 366)):
            result = place(query[start - 1:end], start, family_file, columns)
            print(f"Q5CRZ6 {start}-{end}", *result)


if __name__ == "__main__":
    main()
