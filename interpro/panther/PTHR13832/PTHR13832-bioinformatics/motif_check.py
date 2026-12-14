"""Check the PPM metal-binding motifs of the TAB1 clade against its sister clade.

Reads the PANTHER 19.0 PTHR13832 tree and alignment from the local release database
(`uv run python -m ai_gene_review.etl.panther_release fetch`) and prints, for every leaf
of two clades, the residues it has at the alignment columns of two metal-binding
motifs of the PPM (PP2C) fold, as found in the PPM1L sequence:

* the DGHGG motif, whose first Asp bridges the two metal ions;
* the DGxxD motif, whose last Asp binds a metal ion.

Positions are given in each protein's own numbering. It also counts, across every leaf
of the family, how many have Asp at the last position of the DGxxD motif. Nothing is
hard-coded except the motif strings and the reference accession.

Usage: uv run python interpro/panther/PTHR13832/PTHR13832-bioinformatics/motif_check.py
"""

from __future__ import annotations

from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR13832"
REFERENCE = "Q5SGD2"  # human PPM1L, sister of the TAB1 clade
CLADES = {"TAB1 clade": "PTN007625279", "PPM1L clade": "PTN000353615"}
MOTIFS = {"DGHGG": "DGHGG", "DGxxD": "DGLWD"}  # as spelled in the reference sequence


def accession(tree, an: str) -> str:
    for tok in (tree.nodes[an].long_id or "").split("|"):
        if tok.startswith("UniProtKB="):
            return tok.split("=", 1)[1]
    return ""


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
    an_of_acc = {accession(tree, an): an for an in tree.nodes if not tree.nodes[an].children}

    def embedding(an: str):
        full = seqs.get(accession(tree, an))
        row = aln.get(an)
        if not full or not row:
            return None
        return embed_row(row.upper().replace(".", "-"), full)

    ref_an = an_of_acc[REFERENCE]
    ref_full = seqs[REFERENCE]
    ref_emb = embedding(ref_an)
    columns: dict[str, list[int]] = {}
    for name, motif in MOTIFS.items():
        start = ref_full.find(motif) + 1  # 1-based position of the motif's first residue
        cols = [column_of_position(ref_emb, start + i) for i in range(len(motif))]
        columns[name] = cols
        print(f"{name}: {REFERENCE} {motif} at {start}-{start + len(motif) - 1}; columns {cols}")

    def residues(an: str, cols: list[int]) -> str:
        row = aln[an].upper().replace(".", "-")
        emb = embedding(an)
        out = []
        for c in cols:
            res = row[c] if c is not None else "?"
            pos = emb[c][0] if emb and c is not None and res != "-" else 0
            out.append(f"{res}{pos}" if pos else res)
        return " ".join(out)

    for name, ptn in CLADES.items():
        print(f"\n== {name} ({ptn}, {len(tree.leaves_below(an_of_ptn[ptn]))} leaves)")
        print("organism\taccession\tDGHGG motif\tDGxxD motif")
        for an in tree.leaves_below(an_of_ptn[ptn]):
            org = (tree.nodes[an].long_id or "").split("|")[0]
            print(f"{org}\t{accession(tree, an)}\t{residues(an, columns['DGHGG'])}\t"
                  f"{residues(an, columns['DGxxD'])}")

    groups = {
        "TAB1 Euteleostomi node PTN002675954": set(tree.leaves_below(an_of_ptn["PTN002675954"])),
    }
    tab1 = set(tree.leaves_below(an_of_ptn[CLADES["TAB1 clade"]]))
    groups["rest of the TAB1 clade"] = tab1 - groups["TAB1 Euteleostomi node PTN002675954"]
    groups["rest of the family"] = {an for an in aln if an not in tab1}
    checks = (
        ("DGHGG first Asp (metal bridge)", columns["DGHGG"][0]),
        ("DGHGG His", columns["DGHGG"][2]),
        ("DGxxD last Asp", columns["DGxxD"][-1]),
    )
    print()
    for label, col in checks:
        print(f"{label}, column {col}:")
        for gname, members in groups.items():
            counts = Counter(aln[an].upper()[col] for an in members if an in aln)
            print(f"  {gname} ({sum(counts.values())} rows): {dict(counts.most_common(6))}")

if __name__ == "__main__":
    main()
