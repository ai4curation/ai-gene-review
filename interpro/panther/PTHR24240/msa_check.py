"""Where the retinal Schiff-base lysine occurs in PTHR24240, read from PANTHER's family alignment.

Run from the repository root (after ``just fetch-panther-release``, once per machine):

    uv run python interpro/panther/PTHR24240/msa_check.py

Writes ``<FAMILY>-msa-check.txt`` beside this script. Nothing is hard-coded except the
choice of reference protein and of the PAINT node the report starts from. The reference
position is read from the reference protein's UniProt record in this repository (its
``MOD_RES`` feature ``N6-(retinylidene)lysine``); the alignment, tree and full-length
sequences are those of the pinned PANTHER release (``ai_gene_review.etl.panther_release``).

An opsin binds its retinal chromophore through a Schiff base with one lysine of
transmembrane helix 7. The report finds the alignment column that holds that lysine of
the reference protein and counts, for each node, the leaves below it that have lysine in
the same column, another residue, or a gap. PANTHER's rows hold only the residues in the
model's match columns and all have the same length, so a column is comparable between
rows; a row is laid back onto the leaf's full sequence to give positions in the protein's
own numbering.

Nodes reported: the starting PAINT node; every child of a reported node that has at least
``MIN_LEAVES`` leaves, as long as the parent is mixed (neither nearly all lysine nor nearly
none); and every PAINT node of the family's PAINT slice that lies below the starting node.
Human members are listed one by one.
"""

from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from ai_gene_review.etl import gene_phylo
from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FAMILY = HERE.name
REFERENCE = "P08100"  # human rhodopsin
REFERENCE_RECORD = ROOT / "genes" / "human" / "RHO" / "RHO-uniprot.txt"
FEATURE_NOTE = "N6-(retinylidene)lysine"
START_NODE = "PTN008398221"  # the PAINT node that carries the family's photoreceptor terms
MIN_LEAVES = 20
MIXED = (0.02, 0.90)  # a node is expanded while its lysine fraction lies between these


def reference_position() -> int:
    """Position of the retinylidene lysine, from the reference protein's UniProt record."""
    lines = REFERENCE_RECORD.read_text(encoding="utf-8").splitlines()
    for index, line in enumerate(lines):
        if FEATURE_NOTE in line:
            match = re.match(r"FT\s+MOD_RES\s+(\d+)\s*$", lines[index - 1])
            if match:
                return int(match.group(1))
    raise SystemExit(f"no MOD_RES {FEATURE_NOTE} feature in {REFERENCE_RECORD}")


def paint_nodes() -> list[str]:
    """PTN ids of the family's PAINT slice, in file order without repeats."""
    path = HERE / f"{FAMILY}-paint.tsv"
    seen: list[str] = []
    with path.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            for value in row.values():
                if value and re.fullmatch(r"PTN\d+", value) and value not in seen:
                    seen.append(value)
    return seen


def main() -> None:
    release = PantherRelease()
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} is not in the PANTHER release database")
    rows = release.alignment(FAMILY)
    full = release.sequences(FAMILY)
    names = gene_phylo.panther_names(ROOT)
    position = reference_position()

    reference_an = tree.find_leaf(f"UniProtKB:{REFERENCE}")
    if reference_an is None:
        raise SystemExit(f"{REFERENCE} is not a leaf of {FAMILY}")
    reference_sequence = full[tree.nodes[reference_an].long_id]
    embedding = embed_row(rows[reference_an], reference_sequence)
    if embedding is None:
        raise SystemExit("the reference row does not fit the reference sequence")
    column = column_of_position(embedding, position)
    if column is None or not embedding[column][1]:
        raise SystemExit(f"position {position} of {REFERENCE} cannot be tied to one alignment column")
    residue = reference_sequence[position - 1]

    def tally(an: str) -> Counter[str]:
        counts: Counter[str] = Counter()
        for leaf in tree.leaves_below(an):
            row = rows.get(leaf)
            char = row[column] if row else "?"
            counts["lysine" if char == "K" else "gap" if char == "-" else "no row" if char == "?" else "other"] += 1
        return counts

    def subfamilies(an: str, limit: int = 3) -> str:
        counts = Counter(tree.subfamily_of.get(leaf, "") for leaf in tree.leaves_below(an))
        counts.pop("", None)
        shown = "; ".join(
            f"{sf.split(':')[-1]} {names.get('PANTHER:' + sf, '')} x{n}" for sf, n in counts.most_common(limit)
        )
        more = len(counts) - limit
        return shown + (f"; and {more} more" if more > 0 else "")

    def line(an: str) -> str:
        counts = tally(an)
        total = sum(counts.values())
        return (
            f"{tree.ptn_of.get(an, an)} ({gene_phylo.place_phrase(tree, an)}; {total} leaves): "
            f"lysine {counts['lysine']}, other residue {counts['other']}, gap {counts['gap']}"
            + (f", no row {counts['no row']}" if counts["no row"] else "")
            + f" | {subfamilies(an)}"
        )

    release_name = release.manifest().get("release", "")
    out = [
        f"family {FAMILY}; PANTHER release {release_name}; {len(rows)} alignment rows of {len(next(iter(rows.values())))} columns",
        f"reference UniProtKB:{REFERENCE} {residue}{position} ({FEATURE_NOTE}) is alignment column {column + 1}",
        "",
        "# nodes: leaves below the node by the residue in that column",
    ]
    start = tree.an_of[START_NODE]
    reported: list[str] = []
    queue = [start]
    while queue:
        an = queue.pop(0)
        if an in reported:
            continue
        reported.append(an)
        counts = tally(an)
        fraction = counts["lysine"] / max(1, sum(counts.values()))
        if MIXED[0] < fraction < MIXED[1]:
            for child in tree.nodes[an].children:
                if tree.nodes[child].event != "LEAF" and len(tree.leaves_below(child)) >= MIN_LEAVES:
                    queue.append(child)
    for ptn in paint_nodes():
        an = tree.an_of.get(ptn)
        if an is not None and an not in reported and tree.is_ancestor(start, an):
            reported.append(an)
    wanted = set(reported)

    def outline(an: str, level: int) -> None:
        """Reported nodes in tree order, indented by the number of reported nodes above them."""
        if an in wanted:
            out.append("  " * level + line(an))
            level += 1
        for child in tree.nodes[an].children:
            if tree.nodes[child].event != "LEAF":
                outline(child, level)

    outline(start, 0)

    out += ["", "# human members: residue in that column, in the protein's own numbering"]
    human: list[tuple[str, str]] = []
    for leaf in tree.leaves_below(start):
        leaf_id = tree.leaf(leaf)
        if leaf_id.organism != "HUMAN":
            continue
        row = rows.get(leaf)
        sequence = full.get(tree.nodes[leaf].long_id)
        own = embed_row(row, sequence) if row and sequence else None
        char = row[column] if row else "?"
        if char == "-" or own is None:
            found = "gap" if char == "-" else f"{char} (position not resolved)"
        else:
            found = f"{char}{own[column][0]}" + ("" if own[column][1] else " (position ambiguous)")
        subfamily = tree.subfamily_of.get(leaf, "")
        human.append(
            (
                leaf_id.accession,
                f"UniProtKB:{leaf_id.accession} {subfamily.split(':')[-1]} {names.get('PANTHER:' + subfamily, '')}: {found}",
            )
        )
    out += [text for _, text in sorted(human)]
    target = HERE / f"{FAMILY}-msa-check.txt"
    target.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(target.read_text(encoding="utf-8"))


if __name__ == "__main__":
    main()
