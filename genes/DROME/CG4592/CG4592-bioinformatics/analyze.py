"""Read the ECI1 catalytic-glutamate position in CG4592, its paralogs and Drosophilidae orthologs.

Run from the repository root, after `just fetch-panther-release`:

    uv run python genes/DROME/CG4592/CG4592-bioinformatics/analyze.py

Part 1 reads the position off the PANTHER 19.0 family alignment of PTHR11941 (local database).
Part 2 downloads every Drosophilidae UniProtKB entry classified in PTHR11941:SF45, aligns each
to the three D. melanogaster paralogs, and reports the residue at the same position.
Nothing below is hardcoded except the reference accessions and the anchor position, which is
the UniProtKB:P42126 site "Important for catalytic activity" (Glu178; Glu136 in the mature
numbering of PMID:15351645).
"""

import collections
import csv
import io
import sqlite3
import sys
import zlib
from pathlib import Path

import requests
from Bio import Align
from Bio.Align import substitution_matrices

from ai_gene_review.etl.panther_release import DEFAULT_DB, embed_row, parse_fasta

FAMILY, SUBFAMILY = "PTHR11941", "PTHR11941:SF45"
ANCHOR, ANCHOR_POS = "P42126", 178
FLY = {"CG4592": "Q9VL66", "CG4594": "Q9VL67", "CG4598": "Q9VL68"}
SHOW = {"human ECI1": ANCHOR, "rat Eci1": "P23965", "mouse Eci1": "P42125", **FLY}
HERE = Path(__file__).parent


def panther():
    con = sqlite3.connect(DEFAULT_DB)
    msa, seqs = (
        zlib.decompress(b).decode()
        for b in con.execute("select msa, sequences from family where family=?", (FAMILY,)).fetchone()
    )
    rows = parse_fasta(msa)
    full = {k.split("UniProtKB=")[-1]: v for k, v in parse_fasta(seqs).items()}
    leaf = dict(con.execute("select accession, an from leaf where family=?", (FAMILY,)))
    sub = dict(con.execute("select an, subfamily from node where family=?", (FAMILY,)))
    placed = {acc: embed_row(rows[an], full[acc]) for acc, an in leaf.items() if acc in full}
    col = [p for p, _ in placed[ANCHOR]].index(ANCHOR_POS)
    residue = {}
    for acc, an in leaf.items():
        if sub.get(an) == SUBFAMILY and placed.get(acc):
            pos = placed[acc][col][0]
            residue[acc] = (full[acc][pos - 1], pos) if pos else ("-", 0)
    return residue, full


def main():
    out = []
    residue, full = panther()
    out.append("## Catalytic position in the PANTHER 19.0 alignment\n")
    out.append("| Protein | Accession | Residue | Context (5 either side) | Arg+Lys / Asp+Glu in residues 1-30 |")
    out.append("|---|---|---|---|---|")
    for name, acc in SHOW.items():
        aa, pos = residue[acc]
        s = full[acc]
        nt = s[:30]
        charge = f"{sum(map(nt.count, 'RK'))} / {sum(map(nt.count, 'DE'))}"
        out.append(f"| {name} | {acc} | {aa}{pos} | {s[pos - 6:pos + 5]} | {charge} |")
    tally = collections.Counter(aa for aa, _ in residue.values())
    others = sorted(a for a, (aa, _) in residue.items() if aa != "E")
    out.append(
        f"\n{tally['E']} of {len(residue)} {SUBFAMILY} leaves have Glu at this position; "
        f"the others are {', '.join(f'{a} ({residue[a][0]})' for a in others)}.\n"
    )

    r = requests.get(
        "https://rest.uniprot.org/uniprotkb/stream",
        params={
            "query": f"(taxonomy_id:7214) AND (xref:panther-{FAMILY})",
            "format": "tsv",
            "fields": "accession,organism_name,length,xref_panther,sequence",
        },
        timeout=60,
    )
    r.raise_for_status()
    al = Align.PairwiseAligner(mode="global", open_gap_score=-11, extend_gap_score=-1, end_gap_score=0)
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    table = []
    for row in csv.DictReader(io.StringIO(r.text), delimiter="\t"):
        if SUBFAMILY not in row["PANTHER"].rstrip(";").split(";"):
            continue
        q, best = row["Sequence"], None
        for gene, acc in FLY.items():
            target, site = full[acc], residue[acc][1] - 1
            aln = al.align(target, q)[0]
            pairs = {t0 + i: q0 + i for (t0, t1), (q0, _) in zip(*aln.aligned) for i in range(t1 - t0)}
            ident = sum(target[t] == q[u] for t, u in pairs.items()) / len(pairs)
            if best is None or ident > best[0]:
                u = pairs.get(site)
                best = (ident, gene, "-" if u is None else f"{q[u]}{u + 1}", "" if u is None else q[max(0, u - 5):u + 6])
        table.append(
            {
                "nearest_paralog": best[1],
                "organism": row["Organism"].split(" (")[0].strip(),
                "accession": row["Entry"],
                "length": row["Length"],
                "identity": f"{best[0]:.2f}",
                "residue": best[2],
                "context": best[3],
            }
        )
    table.sort(key=lambda d: (d["nearest_paralog"], d["organism"], d["accession"]))
    if not table:
        sys.exit("UniProt returned no entries")
    with (HERE / "drosophilidae_catalytic_site.tsv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, table[0].keys(), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(table)
    out.append("## Same position in Drosophilidae\n")
    out.append(
        f"{len(table)} UniProtKB entries (release {r.headers.get('X-UniProt-Release')}), "
        "each assigned to the most identical D. melanogaster paralog.\n"
    )
    out.append("| Nearest paralog | Entries | Species | Residue counts |")
    out.append("|---|---|---|---|")
    for gene in FLY:
        sel = [d for d in table if d["nearest_paralog"] == gene]
        c = collections.Counter(d["residue"][0] for d in sel)
        out.append(
            f"| {gene} | {len(sel)} | {len({d['organism'] for d in sel})} | "
            f"{', '.join(f'{k}: {v}' for k, v in c.most_common())} |"
        )
    odd = [d for d in table if d["nearest_paralog"] == "CG4592" and d["residue"][0] != "A"]
    for d in odd:
        out.append(f"\nCG4592-assigned entry without Ala: {d['accession']} ({d['organism']}, identity {d['identity']}, {d['residue']}, {d['context']}).")
    print("\n".join(out))


if __name__ == "__main__":
    main()
