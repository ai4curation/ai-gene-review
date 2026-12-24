"""Tabulate the NRAMP metal-coordinating columns across the PTHR11706 alignment.

Anchor: human SLC11A2 (P49281) D86/N89 (TM1 DPGN) and M265 (TM6 MPH), the positions
aligned with DraNramp D56/N59/M230, which coordinate Mn2+ (PMID:37039477).
Needs `just fetch-panther-release`. Run from the repository root:
  uv run python interpro/panther/PTHR11706/PTHR11706-bioinformatics/nramp_metal_site.py
"""

import sqlite3
import zlib
from collections import Counter

from ai_gene_review.etl.panther_release import parse_fasta, parse_tree

DB = ".cache/panther_release/PANTHER19.0.sqlite"
FAMILY = "PTHR11706"
ANCHOR = "P49281"
ANCHOR_MOTIFS = ("DPGN", "MPH")
FOCUS = {
    "SLC11A2": "P49281", "AtEIN2": "Q9S814", "EIN2.1": "A0A3N7G677", "EIN2.2": "A0A2K2A1B1",
    "NRAMP1": "B9N9Y7", "NRAMP2": "B9GNS0", "NRAMP3.1": "B9NAE4", "NRAMP3.2": "A0A2K1ZPK4",
    "NRAMP6.1": "A0A2K2BF92", "NRAMP6.2": "U5GKY6", "NRAMP7.1": "A0A2K2AIF4", "NRAMP7.2": "B9H7I1",
}
EIN2_NODES = ("PTN000917413", "PTN002270269", "PTN000194559")  # nested, on the EIN2 lineage
PAIRS = [("NRAMP6.1", "AtNRAMP6", "Q9S9N8"), ("NRAMP6.1", "AtNRAMP1", "Q9SAH8"),
         ("NRAMP6.1", "OsNRAMP5", "Q8H4H5"), ("NRAMP7.2", "OsNRAMP5", "Q8H4H5"),
         ("NRAMP7.2", "AtNRAMP6", "Q9S9N8"), ("NRAMP1", "AtNRAMP1", "Q9SAH8"),
         ("NRAMP1", "AtNRAMP6", "Q9S9N8"), ("NRAMP2", "AtNRAMP2", "Q9C6B2")]


def main() -> None:
    con = sqlite3.connect(DB)
    row = con.execute("select tree, msa, sequences from family where family=?", (FAMILY,)).fetchone()
    tree_text, msa_text, seq_text = (zlib.decompress(b).decode() for b in row)
    msa = {k.split(":")[-1]: v for k, v in parse_fasta(msa_text).items()}
    full = {k: v for k, v in parse_fasta(seq_text).items()}
    acc_an = {a: an.split(":")[-1] for a, an in
              con.execute("select accession, an from leaf where family=?", (FAMILY,))}
    an_acc = {an: a for a, an in acc_an.items()}
    subfamily, ptn = {}, {}
    for p, an, sf in con.execute("select ptn, an, subfamily from node where family=?", (FAMILY,)):
        subfamily[an.split(":")[-1]] = sf.split(":")[-1]
        ptn[an.split(":")[-1]] = p

    sequences = {an: full[k] for an, k in
                 ((an, next((f for f in full if f.endswith("UniProtKB=" + a)), "")) for a, an in acc_an.items()) if k}

    anchor = msa[acc_an[ANCHOR]].upper()
    columns = [i for i, c in enumerate(anchor) if c not in "-."]
    ungapped = "".join(anchor[i] for i in columns)
    cols = []
    for motif in ANCHOR_MOTIFS:
        if ungapped.count(motif) != 1:
            raise SystemExit(f"anchor motif {motif} not unique")
        start = ungapped.index(motif)
        cols.append(columns[start:start + len(motif)])

    def motifs(an: str) -> tuple[str, ...]:
        return tuple("".join(msa[an][i] for i in c).upper() for c in cols)

    print("## Reviewed proteins")
    for name, acc in FOCUS.items():
        an = acc_an[acc]
        print(name, acc, subfamily[an], *motifs(an))

    print("## Residue in the Asn column (DraNramp N59)")
    groups: dict[str, Counter] = {"SF75 (EIN2)": Counter(), "all other subfamilies": Counter()}
    ein2_asn = []
    for an in msa:
        tm1 = motifs(an)[0]
        is_ein2 = subfamily.get(an) == "SF75"
        groups["SF75 (EIN2)" if is_ein2 else "all other subfamilies"][tm1[3]] += 1
        if is_ein2 and tm1[3] == "N":
            ein2_asn.append(an)
    for name, counts in groups.items():
        print(name, sum(counts.values()), dict(counts.most_common()))

    tree = parse_tree(tree_text)
    nodes = {k.split(":")[-1]: v for k, v in tree.items()}
    print("## SF75 leaves that keep Asn")
    for an in ein2_asn:
        print(an_acc.get(an), nodes[an].long_id.split("|")[0])

    print("## Asn column by EIN2 lineage node")
    by_ptn = {p: an for an, p in ptn.items()}

    def leaves(an: str) -> list[str]:
        kids = [k.split(":")[-1] for k in nodes[an].children]
        return [leaf for k in kids for leaf in leaves(k)] if kids else [an]

    for p in EIN2_NODES:
        below = leaves(by_ptn[p])
        lengths = sorted(len(sequences[x]) for x in below if x in sequences)
        print(p, nodes[by_ptn[p]].event, nodes[by_ptn[p]].taxon, len(below), "leaves",
              dict(Counter(motifs(x)[0][3] for x in below).most_common()),
              "lengths", lengths[0], "median", lengths[len(lengths) // 2], lengths[-1])
        by_sf: dict[str, list[int]] = {}
        for x in below:
            if x in sequences:
                by_sf.setdefault(subfamily[x], []).append(len(sequences[x]))
        print("  subfamily: leaves, shortest, median, longest")
        for sf, lens in sorted(by_sf.items(), key=lambda kv: -len(kv[1])):
            lens.sort()
            col = Counter(motifs(x)[0][3] for x in below if subfamily[x] == sf)
            print(f"    {sf}: {len(lens)}, {lens[0]}, {lens[len(lens) // 2]}, {lens[-1]},"
                  f" Asn column {dict(col.most_common())}")
    inside = set(leaves(by_ptn[EIN2_NODES[0]]))
    print("Lys outside", EIN2_NODES[0],
          [an_acc[x] for x in msa if x not in inside and motifs(x)[0][3] == "K"])

    print("## Last common node of selected pairs")

    def path(an: str) -> list[str]:
        out = [an]
        while nodes[out[-1]].parent:
            out.append(nodes[out[-1]].parent.split(":")[-1])
        return out

    for a, b_name, b_acc in PAIRS:
        above = path(acc_an[FOCUS[a]])
        mrca = next(n for n in path(acc_an[b_acc]) if n in above)
        print(a, b_name, subfamily[acc_an[b_acc]], ptn.get(mrca), nodes[mrca].event, nodes[mrca].taxon)


if __name__ == "__main__":
    main()
