# /// script
# requires-python = ">=3.10"
# dependencies = ["biopython>=1.80"]
# ///
"""GH19 catalytic residues, domains and gene models of maize CHIB and the poplar WIN chitinases.

Reads data/sequences.fasta (UniProt) and data/X59995.embl (ENA), prints Markdown tables.
Run: uv run python analyze.py
"""
import re
from pathlib import Path

from Bio import Align, SeqIO
from Bio.Align import substitution_matrices
from Bio.Seq import Seq

HERE = Path(__file__).parent
SEQS = {r.id.split("|")[1]: str(r.seq) for r in SeqIO.parse(HERE / "data/sequences.fasta", "fasta")}
GENOMIC = str(next(SeqIO.parse(HERE / "data/X59995.embl", "embl")).seq).upper()

aligner = Align.PairwiseAligner()
aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
aligner.open_gap_score, aligner.extend_gap_score = -11, -1
aligner.end_gap_score = 0


def mapping(a: str, b: str) -> dict[int, int]:
    """1-based position in a -> 1-based position in b, for aligned pairs."""
    aln = aligner.align(a, b)[0]
    return {
        i + 1: j + 1
        for (a0, a1), (b0, _) in zip(*aln.aligned)
        for i, j in zip(range(a0, a1), range(b0, b0 + a1 - a0))
    }


def identity(a: str, b: str) -> str:
    m = mapping(a, b)
    same = sum(a[i - 1] == b[j - 1] for i, j in m.items())
    return f"{same}/{len(m)} aligned residues identical ({len(a)} and {len(b)} aa)"


def aligned_counts(a: str, b: str) -> str:
    """Identity over aligned pairs only, with no length suffix."""
    m = mapping(a, b)
    same = sum(a[i - 1] == b[j - 1] for i, j in m.items())
    return f"{same}/{len(m)} identical"


def prefix_identity(frag: str, full: str) -> str:
    """How well frag matches the first len(frag) residues of full, position for position.

    Reported beside the aligned identity because the two answer different questions: an
    exact prefix means the fragment could be the 5' part of that model, while the aligned
    identity says how similar the proteins are once indels are allowed.
    """
    same = sum(x == y for x, y in zip(frag, full))
    return (f"{same}/{len(frag)} identical position for position over the first {len(frag)} residues "
            f"of a {len(full)} aa protein")


# ChitA residues named in PMID:24616181 use the numbering of the truncated construct;
# UniProt places its Glu62 at Glu144 of P29022, an offset of 82.
ANCHOR = SEQS["P29022"]
SITES = {"proton donor": ("E", 62), "Ser103": ("S", 103), "Tyr106": ("Y", 106),
         "Glu165": ("E", 165), "Arg177": ("R", 177)}
# Second conserved glutamate, not named in that abstract: taken from the ChitA sequence
# motif H-E-T-G-H-F-C-Y-I-S-E-I-N, checked below.
motif = re.search("HETGHFCYISEIN", ANCHOR)
SITE_POS = {k: p + 82 for k, (_, p) in SITES.items()}
SITE_POS["second Glu"] = motif.start() + 11
for name, (aa, p) in SITES.items():
    assert ANCHOR[p + 82 - 1] == aa, (name, ANCHOR[p + 82 - 1])
assert ANCHOR[SITE_POS["second Glu"] - 1] == "E"

# --- WIN6.2B gene model ---------------------------------------------------
exon = lambda a, b: GENOMIC[a - 1:b]  # noqa: E731
filed = exon(507, 963) + exon(1136, 1187) + exon(1465, 1867)
assert str(Seq(filed).translate()).rstrip("*") == SEQS["P29031"]
candidates = []
for end in range(1188, 1464):
    cds = exon(507, 963) + exon(1136, end) + exon(1465, 1867)
    if len(cds) % 3:
        continue
    prot = str(Seq(cds).translate())
    donor = GENOMIC[end:end + 2]
    if prot.endswith("*") and "*" not in prot[:-1] and donor == "GT":
        candidates.append((end, prot[:-1]))
MODEL = "WIN6.2B re-spliced"
print("## WIN6.2B gene model (X59995)\n")
print(f"Filed CDS join(507..963,1136..1187,1465..1867): {len(SEQS['P29031'])} aa, identical to P29031.")
for n, (a, b) in {"1": (964, 1135), "2": (1188, 1464)}.items():
    print(f"Filed intron {n} ({a}..{b}) begins {exon(a, a + 1)} and ends {exon(b - 1, b)}.")
for end, prot in candidates:
    print(f"Exon 2 extended to {end} (next bases {GENOMIC[end:end+2]}): {len(prot)} aa; versus POPTR_009G142000 "
          f"A0A2K1Z7S7: {identity(prot, SEQS['A0A2K1Z7S7'])}.")
    print(f"Versus WIN6 P16579: {identity(prot, SEQS['P16579'])}.")
best = max(candidates, key=lambda c: sum(c[1][i - 1] == SEQS["A0A2K1Z7S7"][j - 1]
           for i, j in mapping(c[1], SEQS["A0A2K1Z7S7"]).items()))
SEQS[MODEL] = best[1]
pre = next(i for i, (x, y) in enumerate(zip(SEQS["P29031"], best[1])) if x != y)
print(f"P29031 and the re-spliced protein agree up to residue {pre}; "
      f"the re-spliced protein then has {len(best[1]) - len(SEQS['P29031'])} more residues.")
print(f"Residues {pre+1} onward of the re-spliced protein: {best[1][pre:pre+45]}")

# --- WIN6.2C fragment -----------------------------------------------------
print("\n## WIN6.2C fragment\n")
for acc, label in {"B9HQY4": "POPTR_009G141800 model v4", "B9HQZ1": "POPTR_009G141800 model",
                   "P16579": "WIN6", MODEL: "re-spliced WIN6.2B"}.items():
    s = SEQS[acc]
    frag = SEQS["P29032"]
    print(f"P29032 residues 1-121 versus {label} ({acc}): {prefix_identity(frag, s)}; "
          f"aligned over the same region, {aligned_counts(frag, s[:len(frag) + 20])}; "
          f"exact prefix: {'yes' if s.startswith(frag) else 'no'}.")

# --- Catalytic residues ---------------------------------------------------
TARGETS = {"CHIB P29023": "P29023", "WIN8 P16061": "P16061", "WIN6 P16579": "P16579",
           "WIN6.2B P29031 as filed": "P29031", MODEL: MODEL,
           "WIN6.2B locus A0A2K1Z7S7": "A0A2K1Z7S7", "WIN6.2C P29032 fragment": "P29032",
           "WIN6.2C locus B9HQY4": "B9HQY4",
           "At2g43600 O24654 (UniProt: inactive)": "O24654",
           "Eutrema A0A078I503 (same 3-leaf clade)": "A0A078I503",
           "Brassica M4C7Y4 (same 3-leaf clade)": "M4C7Y4",
           "At2g43620 O22841 (sister clade)": "O22841",
           "At2g43610 O22842 (sister clade)": "O22842"}
print("\n## Residues aligned to maize ChitA P29022\n")
names = list(SITE_POS)
print("| Protein | " + " | ".join(f"{n} ({ANCHOR[SITE_POS[n]-1]}{SITE_POS[n]})" for n in names) + " |")
print("|" + "---|" * (len(names) + 1))
for label, acc in TARGETS.items():
    s, mp = SEQS[acc], mapping(ANCHOR, SEQS[acc])
    cells = [f"{s[mp[SITE_POS[n]]-1]}{mp[SITE_POS[n]]}" if SITE_POS[n] in mp else "absent" for n in names]
    print(f"| {label} | " + " | ".join(cells) + " |")

# --- N-terminal domain and C-terminal tail --------------------------------
print("\n## Hevein-like domain and C-terminal tail\n")
print("| Protein | hevein-like cysteine core | C-terminal sequence after last Cys |")
print("|---|---|---|")
for label, acc in {**TARGETS, "tobacco chitinase A P08252 (vacuolar)": "P08252",
                   "tobacco acidic endochitinase Q P17514 (secreted)": "P17514",
                   "ChitA P29022": "P29022", "barley 26 kDa P23951": "P23951"}.items():
    s = SEQS[acc]
    h = re.search(r"C.{4,5}CCS.{2}G.CG.{4}[FYW]C", s)
    tail = s[s.rfind("C") + 1:]
    print(f"| {label} | {f'{h.start()+1}-{h.end()}' if h else 'not found'} | {tail or '(ends in Cys)'} |")
