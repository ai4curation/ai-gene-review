"""Residues that separate motor (mammalian) prestin from transporter prestins and paralogs.

All positions are reported in human prestin numbering (UniProtKB:P58743, sequence version 1).
Writes results/sequence_determinants.txt and results/panel_tree.nwk.
"""
import collections, pathlib, subprocess, sys, tempfile, urllib.request
import numpy as np
import pyfamsa
from Bio import SeqIO

HERE = pathlib.Path(__file__).resolve().parent.parent
OUT = HERE / "results"
OUT.mkdir(exist_ok=True)

# Positions named in the literature (human/gerbil/rat/mouse numbering is identical here).
SITES = {
    97: "core, TM2 anion site", 101: "TM1 region anion site", 136: "TM3 N-term (P136)", 137: "TM3 N-term",
    396: "TM10 N-term", 398: "TM10 N-term, anion contact", 399: "TM10 N-term, basic residue",
    499: "TM14 dimer interface", 500: "TM14 dimer interface", 501: "after TM14 (Y501H knock-in)",
    130: "R130S (DFNB61)", 100: "A100T (DFNB61)", 119: "P119S (DFNB61)", 70: "W70X (DFNB61)",
}


def read(path):
    return {r.id: str(r.seq).replace("*", "").replace("U", "C") for r in SeqIO.parse(path, "fasta")}


def align(seqs):
    out = pyfamsa.Aligner(threads=4).align([pyfamsa.Sequence(k.encode(), s.encode()) for k, s in seqs.items()])
    return {s.id.decode(): s.sequence.decode() for s in out}


def columns(row):
    pos, cols = 0, {}
    for i, c in enumerate(row):
        if c != "-":
            pos += 1
            cols[pos] = i
    return cols


def identity(a, b):
    pairs = [(x, y) for x, y in zip(a, b) if x != "-" and y != "-"]
    return 100 * sum(x == y for x, y in pairs) / max(1, len(pairs))


def human_features():
    text = urllib.request.urlopen("https://rest.uniprot.org/uniprotkb/P58743.txt", timeout=60).read().decode()
    feats = []
    for line in text.split("\n"):
        p = line.split()
        if line.startswith("FT   ") and len(p) >= 3 and p[1] in ("TRANSMEM", "DOMAIN", "REGION", "TOPO_DOM", "INTRAMEM"):
            if ".." in p[2]:
                a, b = p[2].strip("<>").split("..")
                feats.append([p[1], int(a), int(b), ""])
        elif feats and "/note=" in line and not feats[-1][3]:
            feats[-1][3] = line.split('"')[1]
    return feats


def main():
    panel = read(HERE / "data/panel.fasta")
    orth = read(HERE / "data/orthologs.fasta")
    log = open(OUT / "sequence_determinants.txt", "w")

    def say(*a):
        print(*a)
        print(*a, file=log)

    # 1. Panel alignment, identity to human prestin and an ML tree.
    A = align(panel)
    names = {k.split("|")[0]: k for k in A}
    ref = A[names["A5_human"]]
    say("# 1. Identity to human prestin over aligned columns (%)")
    for n, k in names.items():
        say(f"  {n:12s} {identity(ref, A[k]):5.1f}")
    keep = [i for i in range(len(ref)) if sum(A[k][i] == "-" for k in A) / len(A) <= 0.2]
    with tempfile.NamedTemporaryFile("w", suffix=".fa", delete=False) as fh:
        for n, k in names.items():
            fh.write(f">{n}\n{''.join(A[k][i] for i in keep)}\n")
    code = f"import veryfasttree;print(veryfasttree.run(alignment={fh.name!r},lg=True,gamma=True,threads=2,quiet=True))"
    tree = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, check=True).stdout
    tree = [l for l in tree.split("\n") if l.startswith("(")][-1]
    (OUT / "panel_tree.nwk").write_text(tree + "\n")
    say(f"\n# ML tree (LG+gamma, {len(keep)} columns, SH-like supports)\n{tree}")

    # 2. Named functional sites across the panel.
    cols = columns(ref)
    seq = panel[names["A5_human"]]
    say("\n# 2. Named sites (human prestin numbering) across the panel")
    order = [n for n in names]
    say("  site   " + " ".join(f"{n[:9]:>9s}" for n in order))
    for p, note in sorted(SITES.items()):
        say(f"  {seq[p-1]}{p:<4d}  " + " ".join(f"{A[names[n]][cols[p]]:>9s}" for n in order) + f"  {note}")

    # 3. Ortholog set: keep sequences closer to human prestin than to any human paralog.
    merged = dict(orth)
    for n in ("A5_human", "A3", "A4", "A6", "A7", "A9"):
        merged[names[n]] = panel[names[n]]
    M = align(merged)
    href = M[names["A5_human"]]
    groups, dropped = collections.defaultdict(list), []
    for k in orth:
        own = identity(href, M[k])
        other = max(identity(M[names[n]], M[k]) for n in ("A3", "A4", "A6", "A7", "A9"))
        (groups[k.split("|")[0]] if own > other else dropped).append(k)
    mam = groups["mammal"]
    mono = [k for k in mam if "Ornithorhynchus" in k or "Tachyglossus" in k]
    ther = [k for k in mam if k not in mono]
    non = groups["sauropsid"] + groups["amphibian"] + groups["teleost"]
    say(f"\n# 3. Orthologs kept: {len(ther)} therian, {len(mono)} monotreme, "
        + ", ".join(f"{len(groups[g])} {g}" for g in ("sauropsid", "amphibian", "teleost"))
        + f"; dropped as closer to a paralog: {len(dropped)}")

    hcols = columns(href)
    feats = human_features()

    def where(p):
        f = [f"{t}:{n.split(';')[0]}" for t, a, b, n in feats if a <= p <= b]
        return " ".join(f) or "-"

    def dist(keys, col):
        c = collections.Counter(M[k][col] for k in keys if M[k][col] != "-")
        return c, sum(c.values())

    say("\n# Positions fixed (>=95%) in therian prestin and nearly absent (<=5%) from non-mammalian prestins")
    say("  pos  therian        non-mammalian (top residues)      monotreme  A3 A4 A6 A7 A9  location")
    hits = []
    for p, c in hcols.items():
        t, nt = dist(ther, c)
        o, no = dist(non, c)
        if nt < 0.8 * len(ther) or no < 0.7 * len(non):
            continue
        aa, k = t.most_common(1)[0]
        if k / nt >= 0.95 and o[aa] / no <= 0.05:
            hits.append(p)
            say(f"  {aa}{p:<4d} {k/nt:5.0%}   " + f"{', '.join(f'{x}:{v/no:.0%}' for x, v in o.most_common(3)):32s} "
                + "".join(sorted({M[m][c] for m in mono})).ljust(10)
                + "  ".join(M[names[n]][c] for n in ("A3", "A4", "A6", "A7", "A9")) + "  " + where(p))
    tm = [p for p in hits if any(t == "TRANSMEM" and a <= p <= b for t, a, b, _ in feats)]
    say(f"\n  {len(hits)} positions; {len(tm)} in annotated transmembrane helices")

    say("\n# Named sites in the ortholog set")
    for p, note in sorted(SITES.items()):
        c = hcols[p]
        t, nt = dist(ther, c); o, no = dist(non, c)
        say(f"  {seq[p-1]}{p:<4d} therian {dict(t.most_common(2))} of {nt}; non-mammalian {dict(o.most_common(3))} of {no}  {note}")
    log.close()


if __name__ == "__main__":
    main()
