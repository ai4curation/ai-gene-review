"""Read the NEMO ubiquitin-binding residues across the PTHR31553 alignment.

Reads the PANTHER 19.0 PTHR31553 tree and alignment from the local release database
(`uv run python -m ai_gene_review.etl.panther_release fetch`) and prints, for every
leaf of the family, the residue it has at the alignment column of each of these human
NEMO (Q9Y6K9) positions:

* UBAN (CC2-LZ) positions where Lo et al. 2009 (PMID:19185524) found that substitution
  nearly abolished tandem di-ubiquitin binding: V300, I307, Y308, D311, F312, E315,
  Q317, A323; and L329, whose L329P mutant is ubiquitin-binding defective
  (PMID:18287044);
* the four zinc ligands of the C-terminal CCHC NOA-type zinc finger: C397, C400, H413,
  C417 (UniProt Q9Y6K9 FT BINDING).

Positions are reported in each protein's own numbering. It also reports, for every leaf
below the NEMO speciation node PTN002835062, its identity to human NEMO over the aligned
columns and the stretches of human NEMO that have no aligned residue in it, and for
each leaf of the subfamily SF4 the nodes from it up to PTN002835062, with each node's
event, taxon and the leaves below it. Nothing is
hard-coded except the family, the reference accession and the NEMO positions.

Usage: uv run python interpro/panther/PTHR31553/PTHR31553-bioinformatics/uban_check.py
"""

from __future__ import annotations

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    pairwise_alignment_stats,
)

FAMILY = "PTHR31553"
REFERENCE = "Q9Y6K9"  # human NEMO
UBAN = [300, 307, 308, 311, 312, 315, 317, 323, 329]
ZINC = [397, 400, 413, 417]
NEMO_NODE = "PTN002835062"
SUBFAMILY = "PTHR31553:SF4"


def accession(tree, an: str) -> str:
    for tok in (tree.nodes[an].long_id or "").split("|"):
        if tok.startswith("UniProtKB="):
            return tok.split("=", 1)[1]
    return ""


def species(tree, an: str) -> str:
    return (tree.nodes[an].long_id or "?").split("|")[0]


def ranges(positions: list[int]) -> str:
    out: list[list[int]] = []
    for p in positions:
        if out and p == out[-1][1] + 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    return ",".join(f"{a}-{b}" if a != b else str(a) for a, b in out) or "none"


def main() -> None:
    release = PantherRelease()
    tree = release.tree(FAMILY)
    aln = release.alignment(FAMILY)
    seqs = {}
    for long_id, seq in release.sequences(FAMILY).items():
        for tok in long_id.split("|"):
            if tok.startswith("UniProtKB="):
                seqs[tok.split("=", 1)[1]] = seq
    an_of_ptn = {ptn: an for an, ptn in tree.ptn_of.items()}
    leaves = [an for an in tree.nodes if not tree.nodes[an].children]

    def row(an: str) -> str | None:
        if an in aln:
            return aln[an]
        return aln.get(tree.ptn_of.get(an, ""))

    ref_an = next(an for an in leaves if accession(tree, an) == REFERENCE)
    ref_row = row(ref_an)
    ref_seq = seqs[REFERENCE]
    ref_emb = embed_row(ref_row, ref_seq)
    columns = {p: column_of_position(ref_emb, p) for p in UBAN + ZINC}

    header = ["species", "accession", "subfamily"]
    header += [f"{ref_seq[p - 1]}{p}" for p in UBAN + ZINC]
    print("\t".join(header))
    for an in sorted(leaves, key=lambda a: (tree.subfamily_of.get(a, ""), species(tree, a))):
        acc = accession(tree, an)
        r = row(an)
        full = seqs.get(acc)
        emb = embed_row(r, full) if r and full else None
        cells = [species(tree, an), acc, tree.subfamily_of.get(an, "")]
        for p in UBAN + ZINC:
            col = columns[p]
            if emb is None or col is None:
                cells.append("?")
                continue
            pos, certain = emb[col]
            cells.append(f"{full[pos - 1]}{pos}{'' if certain else '~'}" if pos else "-")
        print("\t".join(cells))

    print()
    print(f"Leaves below the NEMO node {NEMO_NODE}, against human NEMO:")
    for an in sorted(tree.leaves_below(an_of_ptn[NEMO_NODE]), key=lambda a: species(tree, a)):
        acc = accession(tree, an)
        r = row(an)
        stats = pairwise_alignment_stats(r, ref_row)
        missing = [
            pos
            for (pos, _), ch in zip(ref_emb, r)
            if pos and ch == "-"
        ]
        print(
            f"{species(tree, an)}\t{acc}\t{tree.subfamily_of.get(an, '')}\t"
            f"length {len(seqs.get(acc, ''))}\tidentity {stats.identity:.3f}\t"
            f"NEMO residues with no aligned residue: {ranges(missing)}"
        )

    print()
    print(f"Lineage of each {SUBFAMILY} leaf up to {NEMO_NODE}:")
    for an in sorted(tree.leaves_below(an_of_ptn[NEMO_NODE]), key=lambda a: species(tree, a)):
        if tree.subfamily_of.get(an, "") != SUBFAMILY:
            continue
        print(f"{species(tree, an)}\t{accession(tree, an)}")
        node = tree.nodes[an].parent
        while node:
            below = sorted(
                f"{species(tree, leaf)} {accession(tree, leaf)}"
                for leaf in tree.leaves_below(node)
            )
            n = tree.nodes[node]
            print(
                f"  {tree.ptn_of.get(node, node)}\t{n.event}\t{n.taxon}\t"
                f"{len(below)} leaves: {', '.join(below) if len(below) <= 8 else '...'}"
            )
            if tree.ptn_of.get(node) == NEMO_NODE:
                break
            node = n.parent


if __name__ == "__main__":
    main()
