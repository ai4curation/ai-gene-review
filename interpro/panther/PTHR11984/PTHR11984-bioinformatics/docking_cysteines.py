#!/usr/bin/env python3
"""Survey the connexin extracellular docking cysteines across PANTHER PTHR11984.

Connexin hemichannel docking depends on six invariant extracellular cysteines,
three in the first extracellular loop (E1) and three in the second (E2), which
form three intrachain E1-E2 disulfide bonds that brace the docking surface. Their canonical spacing is
three spaced cysteines clustered within a short span of each loop; the exact
spacing differs between subfamilies, so this script clusters rather than
pattern-matches and reports the spacing it observes.

The question this answers: PAINT asserts gap junction channel activity, the
connexin complex and cell-cell signaling at the PTHR11984 root node
(Craniata-Tunicata), while every seed sits in the vertebrate branch one step
below it. If the tunicate branch retains both docking-cysteine motifs, the
root placement is supported by sequence; if it does not, the assertion rests
on the vertebrate branch alone.

Nothing about the outcome is hardcoded. Membership, subfamilies, species and
sequences are read from the PANTHER release sqlite built by
`just fetch-panther-release`; the script reports whatever it finds, including
"motif absent" and "no sequences", and exits non-zero only on a missing input.

Usage:
    python3 docking_cysteines.py [--family PTHR11984] [--db PATH] [--out PATH]
"""

from __future__ import annotations

import argparse
import collections
import csv
import sqlite3
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
DEFAULT_DB = ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"

# A connexin extracellular loop carries three cysteines clustered within a
# short span. Their exact spacing varies between subfamilies -- human GJA1 and
# GJB2 space the E2 triplet C-x(4)-C-x(5)-C while GJB3 spaces it
# C-x(5)-C-x(5)-C -- so the triplet is detected by clustering, not by a fixed
# regex, and the observed spacings are reported rather than assumed.
TRIPLET_SPAN = 14  # max residues from the first to the third cysteine
MIN_CYS_GAP = 2    # cysteines must be spaced, not adjacent

# E1's third cysteine and E2's first must be separated by at least this much
# sequence (TM2 + cytoplasmic loop + TM3).
MIN_LOOP_GAP = 60

# References used only to show what the detector finds on connexins whose
# extracellular cysteines are already placed in UniProt; their positions are
# re-derived from the sequence, never asserted.
REFERENCES = [
    ("P17302", "human GJA1 / connexin 43"),
    ("P29033", "human GJB2 / connexin 26"),
    ("O75712", "human GJB3 / connexin 31"),
]


def load_family(db_path: Path, family: str) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """Return (accession -> sequence, accession -> subfamily, accession -> species)."""
    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    cur = con.cursor()

    cur.execute("SELECT sequences FROM family WHERE family = ?", (family,))
    row = cur.fetchone()
    if row is None or row[0] is None:
        raise SystemExit(f"no sequence blob for {family} in {db_path}")
    fasta = zlib.decompress(row[0]).decode("utf-8", "replace")

    seqs: dict[str, str] = {}
    species: dict[str, str] = {}
    acc = None
    buf: list[str] = []
    for line in fasta.splitlines():
        if line.startswith(">"):
            if acc:
                seqs[acc] = "".join(buf)
            buf = []
            header = line[1:].strip()
            acc = None
            for field in header.split("|"):
                if field.startswith("UniProtKB="):
                    acc = field.split("=", 1)[1]
            if acc is None:
                acc = header.split("|")[0]
            species[acc] = header.split("|")[0]
        else:
            buf.append(line.strip())
    if acc:
        seqs[acc] = "".join(buf)

    cur.execute(
        "SELECT l.accession, n.subfamily FROM leaf l JOIN node n"
        " ON n.family = l.family AND n.an = l.an WHERE l.family = ?",
        (family,),
    )
    subfam = {a: (s or "") for a, s in cur.fetchall()}
    con.close()
    return seqs, subfam, species


def cysteine_triplets(seq: str) -> list[tuple[int, int, int]]:
    """Positions (1-based) of every run of three spaced, clustered cysteines."""
    cys = [i + 1 for i, ch in enumerate(seq) if ch == "C"]
    out = []
    for a, b, c in zip(cys, cys[1:], cys[2:]):
        if c - a <= TRIPLET_SPAN and b - a >= MIN_CYS_GAP and c - b >= MIN_CYS_GAP:
            out.append((a, b, c))
    return out


def find_docking_motifs(seq: str):
    """The first E1 triplet followed by an E2 triplet at least MIN_LOOP_GAP later.

    Returns (e1, e2) as position triples, either of which may be None.
    """
    triplets = cysteine_triplets(seq)
    for i, e1 in enumerate(triplets):
        for e2 in triplets[i + 1 :]:
            if e2[0] - e1[2] >= MIN_LOOP_GAP:
                return e1, e2
    return (triplets[0] if triplets else None), None


def reference_check(seqs: dict[str, str]) -> list[str]:
    lines = []
    for acc, label in REFERENCES:
        seq = seqs.get(acc)
        if seq is None:
            lines.append(f"  {acc} ({label}): not among this family's sequences")
            continue
        e1, e2 = find_docking_motifs(seq)
        if e1 is None or e2 is None:
            lines.append(f"  {acc} ({label}, {len(seq)} aa): E1={e1} E2={e2}")
            continue
        lines.append(
            f"  {acc} ({label}, {len(seq)} aa): E1 {e1} spacing "
            f"x{e1[1] - e1[0] - 1}/x{e1[2] - e1[1] - 1}, E2 {e2} spacing "
            f"x{e2[1] - e2[0] - 1}/x{e2[2] - e2[1] - 1}"
        )
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--family", default="PTHR11984")
    ap.add_argument("--db", type=Path, default=DEFAULT_DB)
    ap.add_argument("--out", type=Path, default=HERE / "docking_cysteines.tsv")
    args = ap.parse_args()

    if not args.db.exists():
        raise SystemExit(
            f"{args.db} not found; run `just fetch-panther-release` first"
        )

    seqs, subfam, species = load_family(args.db, args.family)
    print(f"{args.family}: {len(seqs)} sequences, {len(subfam)} leaves indexed")
    print("detector on connexins with curated extracellular cysteines:")
    for line in reference_check(seqs):
        print(line)

    # The window in which a canonical E1 triplet starts, taken from whichever
    # reference sequences this family actually contains.
    ref_e1 = []
    for acc, _ in REFERENCES:
        if acc in seqs:
            e1, _ = find_docking_motifs(seqs[acc])
            if e1:
                ref_e1.append(e1[0])
    if ref_e1:
        lo, hi = min(ref_e1) - 5, max(ref_e1) + 5
    else:
        lo = hi = None
    print(
        f"canonical E1 start window from the references: {lo}-{hi}"
        if lo
        else "no reference E1 found; canonical window not defined"
    )

    rows = []
    for acc in sorted(seqs):
        seq = seqs[acc]
        e1, e2 = find_docking_motifs(seq)
        canonical_e1 = bool(e1 and lo and lo <= e1[0] <= hi)
        rows.append(
            {
                "accession": acc,
                "species": species.get(acc, ""),
                "subfamily": subfam.get(acc, ""),
                "length": len(seq),
                "total_cys": seq.count("C"),
                "e1_cys": ",".join(str(p) for p in e1) if e1 else "",
                "e2_cys": ",".join(str(p) for p in e2) if e2 else "",
                "e1_in_canonical_window": canonical_e1,
                "both_motifs": bool(e1 and e2),
            }
        )

    with args.out.open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {args.out} ({len(rows)} rows)")

    by_species: dict[str, list[bool]] = collections.defaultdict(list)
    by_subfam: dict[str, list[bool]] = collections.defaultdict(list)
    for r in rows:
        by_species[r["species"]].append(r["both_motifs"])
        by_subfam[r["subfamily"] or "(unindexed)"].append(r["both_motifs"])

    total = sum(r["both_motifs"] for r in rows)
    print(f"\nboth docking motifs: {total}/{len(rows)} sequences")

    print("\nper species (both / total, median length):")
    for sp in sorted(by_species, key=lambda s: (-len(by_species[s]), s)):
        hits = by_species[sp]
        lens = sorted(r["length"] for r in rows if r["species"] == sp)
        print(f"  {sp:8s} {sum(hits):3d}/{len(hits):3d}  {lens[len(lens) // 2]:4d}")

    print("\nper subfamily (both motifs / canonical E1 / total):")
    for sf in sorted(by_subfam, key=lambda s: (-len(by_subfam[s]), s)):
        members = [r for r in rows if (r["subfamily"] or "(unindexed)") == sf]
        both = sum(r["both_motifs"] for r in members)
        cano = sum(r["e1_in_canonical_window"] for r in members)
        print(f"  {sf:22s} {both:3d} / {cano:3d} / {len(members):3d}")

    print("\nsequences missing one or both motifs:")
    missing = [r for r in rows if not r["both_motifs"]]
    if not missing:
        print("  none")
    for r in missing:
        print(
            f"  {r['accession']:12s} {r['species']:8s} {r['subfamily']:22s}"
            f" {r['length']:4d} aa  cys={r['total_cys']}"
            f" E1={r['e1_cys'] or '-'} E2={r['e2_cys'] or '-'}"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
