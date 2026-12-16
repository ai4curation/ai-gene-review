"""Compare the PPM metal-site residues of the TAB1 clade with those of its sister clade.

Reads the PANTHER 19.0 PTHR13832 tree and alignment from the local release database
(`uv run python -m ai_gene_review.etl.panther_release fetch`) and the UniProt features
of two proteins from the EBI Proteins API:

* human PP2Calpha (PPM1A, P35813), whose Mn2+ ligands UniProt records from the crystal
  structure (PMID:9003755). PPM1A is in PANTHER family PTHR47992, not PTHR13832, so it
  is printed only as the source of the ligand assignments.
* human PPM1L (Q5SGD2), the reference protein in PTHR13832 and the sister of the TAB1
  clade, whose Mn2+ ligands UniProt annotates by similarity (ECO:0000250).

The script reads, at the alignment columns of PPM1L's annotated Mn2+ ligands and of the
His of its DGHGG motif (which UniProt does not annotate as a ligand), the residue that
every leaf of the two clades carries, in each protein's own numbering, and counts the
residues at the same columns across the rest of the family. It also prints how the two
clades are related in the tree. Nothing is hard-coded except the accessions, the clade
nodes and the DGHGG motif string used to find the His.

Usage: uv run python interpro/panther/PTHR13832/PTHR13832-bioinformatics/motif_check.py
"""

from __future__ import annotations

import json
import urllib.request
from collections import Counter

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row

FAMILY = "PTHR13832"
REFERENCE = "Q5SGD2"  # human PPM1L, sister of the TAB1 clade
STRUCTURE = "P35813"  # human PP2Calpha (PPM1A), family PTHR47992
CLADES = {"TAB1 clade": "PTN007625279", "PPM1L clade": "PTN000353615"}
TAB1_BONY_VERTEBRATES = "PTN002675954"
MOTIF = "DGHGG"  # in the reference sequence; its His is the third residue
CONTROLS = ("O15355", "P49593", "Q15750")  # PPM1G, PPM1F (positive), TAB1 (negative)
PROTEINS_API = "https://www.ebi.ac.uk/proteins/api/proteins/"


def uniprot_entry(acc: str) -> dict:
    req = urllib.request.Request(PROTEINS_API + acc, headers={"Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def metal_ligands(entry: dict) -> list[tuple[int, str, str]]:
    """(position, ligand, evidence) for every single-residue metal BINDING feature."""
    seen = []
    for feat in entry.get("features", []):
        if feat.get("type") != "BINDING" or feat.get("begin") != feat.get("end"):
            continue
        ligand = feat.get("ligand", {}).get("name", "")
        if "(2+)" not in ligand:
            continue
        evid = ", ".join(
            e["code"] + (f" {e['source']['name']}:{e['source']['id']}" if e.get("source") else "")
            for e in feat.get("evidences", [])
        )
        row = (int(feat["begin"]), ligand, evid)
        if row not in seen:
            seen.append(row)
    return seen


def accession(tree, an: str) -> str:
    for tok in (tree.nodes[an].long_id or "").split("|"):
        if tok.startswith("UniProtKB="):
            return tok.split("=", 1)[1]
    return ""


def main() -> None:  # noqa: PLR0915 - one linear report
    print("UniProt metal-binding features (EBI Proteins API):")
    ref_ligands: list[int] = []
    for acc in (STRUCTURE, REFERENCE):
        entry = uniprot_entry(acc)
        name = entry["protein"]["recommendedName"]["fullName"]["value"]
        seq = entry["sequence"]["sequence"]
        print(f"{acc} ({name}), sequence version {entry['sequence']['version']}:")
        for pos, ligand, evid in metal_ligands(entry):
            print(f"  {seq[pos - 1]}{pos} binds {ligand} [{evid}]")
            if acc == REFERENCE and pos not in ref_ligands:
                ref_ligands.append(pos)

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

    ref_full = seqs[REFERENCE]
    ref_emb = embedding(an_of_acc[REFERENCE])
    his = ref_full.find(MOTIF) + 3
    positions = sorted({*ref_ligands, his})
    columns = {p: column_of_position(ref_emb, p) for p in positions}
    labels = {p: f"{ref_full[p - 1]}{p}" for p in positions}
    print(f"\nReference {REFERENCE} positions read: "
          + ", ".join(f"{labels[p]} (column {columns[p]})" for p in positions))
    print(f"{labels[his]} is the His of the {MOTIF} motif and is not annotated as a metal ligand.")

    clade_ans = {name: an_of_ptn[ptn] for name, ptn in CLADES.items()}
    tab1_an, ppm1l_an = clade_ans["TAB1 clade"], clade_ans["PPM1L clade"]
    common = tree.mrca(tab1_an, ppm1l_an)
    print(f"\nCommon ancestor of the two clades: {tree.ptn_of.get(common, common)} "
          f"({tree.nodes[common].event or 'no event'}, taxon {tree.nodes[common].taxon or 'not given'}, "
          f"{len(tree.leaves_below(common))} leaves)")
    for name, an in clade_ans.items():
        parent = tree.nodes[an].parent
        print(f"  parent of the {name} ({CLADES[name]}): {tree.ptn_of.get(parent, parent)}")
    print("  the two clades are sisters: "
          f"{tree.nodes[tab1_an].parent == tree.nodes[ppm1l_an].parent == common}")

    def residue(an: str, col: int | None) -> str:
        if col is None or an not in aln:
            return "?"
        res = aln[an].upper().replace(".", "-")[col]
        emb = embedding(an)
        pos = emb[col][0] if emb and res != "-" else 0
        return f"{res}{pos}" if pos else res

    print("\nControl proteins of the residue site, read at the same columns:")
    print("accession\t" + "\t".join(labels[p] for p in positions))
    for acc in CONTROLS:
        an = an_of_acc.get(acc)
        cells = "\t".join(residue(an, columns[p]) if an else "not in family" for p in positions)
        print(f"{acc}\t{cells}")

    for name, ptn in CLADES.items():
        leaves = tree.leaves_below(an_of_ptn[ptn])
        print(f"\n== {name} ({ptn}, {len(leaves)} leaves)")
        print("organism\taccession\t" + "\t".join(labels[p] for p in positions))
        for an in leaves:
            org = (tree.nodes[an].long_id or "").split("|")[0]
            cells = "\t".join(residue(an, columns[p]) for p in positions)
            print(f"{org}\t{accession(tree, an)}\t{cells}")

    bony = set(tree.leaves_below(an_of_ptn[TAB1_BONY_VERTEBRATES]))
    tab1 = set(tree.leaves_below(tab1_an))
    groups = {
        f"TAB1 bony-vertebrate node {TAB1_BONY_VERTEBRATES}": bony,
        "rest of the TAB1 clade": tab1 - bony,
        "rest of the family": {an for an in aln if an not in tab1},
    }
    print()
    for p in positions:
        print(f"{REFERENCE} {labels[p]} column {columns[p]}:")
        for gname, members in groups.items():
            counts = Counter(aln[an].upper()[columns[p]] for an in members if an in aln)
            ranked = dict(sorted(counts.items(), key=lambda kv: (-kv[1], kv[0])))
            print(f"  {gname} ({sum(counts.values())} rows): {ranked}")

    first_asp = ref_full.find(MOTIF) + 1
    for gname, members in groups.items():
        rows = [an for an in members if an in aln]
        lacking = [
            an for an in rows
            if aln[an].upper()[columns[first_asp]] != "D" or aln[an].upper()[columns[his]] != "H"
        ]
        print(f"{gname}: rows lacking Asp at the {labels[first_asp]} column or His at the "
              f"{labels[his]} column: {len(lacking)} of {len(rows)}")


if __name__ == "__main__":
    main()
