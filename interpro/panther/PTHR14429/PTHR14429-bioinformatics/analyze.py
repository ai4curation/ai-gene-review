#!/usr/bin/env python3
"""Non-circular comparative sequence and motif analysis of PANTHER family PTHR14429.

Data source: ONLY ``.cache/panther_release/PANTHER19.0.sqlite`` (compressed tree,
MSA, unaligned full-length sequences, and node/subfamily table). Does NOT read
``PTHR14429-entries.csv``, ``PTHR14429-paint.tsv``, ``PTHR14429-metadata.yaml``,
``panther.obo``, or any ``*-ai-review.yaml`` file.
"""

from __future__ import annotations

import csv
import re
import sqlite3
import statistics
import zlib
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    column_of_position,
    embed_row,
    parse_fasta,
    parse_long_id,
    parse_tree,
)

FAMILY_ID = "PTHR14429"
ANCHOR_ACC = "Q8WXX7"  # Homo sapiens AUTS2 (1,259 aa, sv=1)

# Anchor intervals in Q8WXX7 native numbering:
NTERM_MOTIF_RANGE = (79, 112)   # Conserved N-terminal region within PCGF3/5-binding aa 1-208
NTERM_CORE_RANGE = (84, 96)     # Acidic-hydrophobic core EEDIIDGFAMTSF
PR1_RANGE = (289, 471)          # Proline-rich region 1 (cytoplasmic Rac1 activation)
PY_POSITIONS = (516, 517, 518, 519)  # PPPY motif
HX_RANGE = (525, 542)           # Alternating HQ/HT repeat (EP300/P300 recruitment)
HX_KEY_POSITIONS = (534, 535, 538, 542)
AUTS2_DOMAIN_RANGE = (645, 840) # Conserved C-terminal AUTS2/Taybridge homology domain
WC_DYAD_POSITIONS = (649, 650)  # Exon-14 W649-C650 signature inside WCAMHVHIAWQIY

HX_TRACT_RE = re.compile(r"(?:H[QTSNAMIVHLR]){3,}")


def max_pro_window(seq: str, window: int = 100) -> float:
    """Maximum proline fraction in any sliding window of length ``window``."""
    if not seq:
        return 0.0
    if len(seq) <= window:
        return seq.count("P") / len(seq)
    best = 0
    cur = seq[:window].count("P")
    best = cur
    for i in range(window, len(seq)):
        cur += (seq[i] == "P") - (seq[i - window] == "P")
        if cur > best:
            best = cur
    return best / window


def longest_hx_tract(seq: str) -> tuple[int, int, str]:
    """Return (start_1based, length_aa, motif_str) of longest alternating HX tract."""
    best = (0, 0, "")
    for m in HX_TRACT_RE.finditer(seq):
        s = m.group(0)
        if len(s) > best[1]:
            best = (m.start() + 1, len(s), s)
    return best


def cols_for_anchor_span(anchor_emb: list[tuple[int, bool]], start: int, end: int) -> list[int]:
    """MSA columns corresponding to anchor native positions in [start, end]."""
    cols: list[int] = []
    for pos in range(start, end + 1):
        col = column_of_position(anchor_emb, pos)
        if col is not None:
            cols.append(col)
    return cols


def span_identity_and_cov(row: str, anchor_row: str, cols: list[int]) -> tuple[float, float]:
    """Return (coverage_vs_anchor_cols, identity_over_aligned_cols)."""
    if not cols:
        return 0.0, 0.0
    aligned = 0
    ident = 0
    for c in cols:
        a = anchor_row[c]
        b = row[c]
        if a != "-" and b != "-":
            aligned += 1
            if a == b:
                ident += 1
    cov = aligned / len(cols)
    pid = (ident / aligned) if aligned else 0.0
    return cov, pid


def mapped_site(row: str, seq: str, emb: list[tuple[int, bool]] | None, col: int) -> str:
    """Format native residue+position at MSA column ``col`` (or '-' if gap)."""
    aa = row[col]
    if aa == "-":
        return "-"
    if emb is None:
        return f"{aa}?"
    pos, _ = emb[col]
    return f"{seq[pos - 1]}{pos}" if pos > 0 else f"{aa}?"


def main() -> None:
    here = Path(__file__).resolve().parent
    repo_root = here.parents[3]
    db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    if not db_path.exists():
        raise FileNotFoundError(f"Missing PANTHER SQLite cache: {db_path}")

    conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    row = conn.execute(
        "SELECT tree, msa, sequences FROM family WHERE family = ?", (FAMILY_ID,)
    ).fetchone()
    if row is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {db_path}")

    tree_txt = zlib.decompress(row[0]).decode()
    msa_txt = zlib.decompress(row[1]).decode()
    seq_txt = zlib.decompress(row[2]).decode()

    node_rows = conn.execute(
        "SELECT an, ptn, subfamily FROM node WHERE family = ?", (FAMILY_ID,)
    ).fetchall()
    conn.close()

    nodes = parse_tree(tree_txt)
    msa = parse_fasta(msa_txt)
    seqs_raw = parse_fasta(seq_txt)

    an_to_ptn = {an: ptn for an, ptn, _ in node_rows}
    an_to_sf = {an: sf for an, _, sf in node_rows}

    acc_to_seq: dict[str, str] = {}
    for hdr, s in seqs_raw.items():
        lid = parse_long_id(hdr)
        acc_to_seq[lid.accession] = s

    # Locate anchor leaf
    anchor_an = next(
        an for an, tn in nodes.items()
        if tn.long_id and parse_long_id(tn.long_id).accession == ANCHOR_ACC
    )
    anchor_seq = acc_to_seq[ANCHOR_ACC]
    anchor_row = msa[anchor_an]
    anchor_emb = embed_row(anchor_row, anchor_seq)
    if anchor_emb is None:
        raise RuntimeError(f"Failed to embed anchor {ANCHOR_ACC}")

    nterm_cols = cols_for_anchor_span(anchor_emb, *NTERM_MOTIF_RANGE)
    nterm_core_cols = cols_for_anchor_span(anchor_emb, *NTERM_CORE_RANGE)
    pr1_cols = cols_for_anchor_span(anchor_emb, *PR1_RANGE)
    hx_cols = cols_for_anchor_span(anchor_emb, *HX_RANGE)
    auts2_cols = cols_for_anchor_span(anchor_emb, *AUTS2_DOMAIN_RANGE)

    py_cols = [column_of_position(anchor_emb, p) for p in PY_POSITIONS]
    hx_key_cols = {p: column_of_position(anchor_emb, p) for p in HX_KEY_POSITIONS}
    wc_cols = {p: column_of_position(anchor_emb, p) for p in WC_DYAD_POSITIONS}

    assert all(c is not None for c in py_cols)
    assert all(c is not None for c in hx_key_cols.values())
    assert all(c is not None for c in wc_cols.values())

    records: list[dict[str, object]] = []
    for an, tn in nodes.items():
        if not tn.long_id:
            continue
        lid = parse_long_id(tn.long_id)
        acc = lid.accession
        seq = acc_to_seq[acc]
        m_row = msa[an]
        emb = embed_row(m_row, seq)
        sf = an_to_sf.get(an, "")
        ptn = an_to_ptn.get(an, "")

        seq_len = len(seq)
        pro_pct = 100.0 * seq.count("P") / seq_len
        his_pct = 100.0 * seq.count("H") / seq_len
        net_charge_pct = 100.0 * (
            seq.count("K") + seq.count("R") - seq.count("D") - seq.count("E")
        ) / seq_len
        max_p100 = 100.0 * max_pro_window(seq, 100)

        nt_cov, nt_id = span_identity_and_cov(m_row, anchor_row, nterm_cols)
        nt_core_str = "".join(m_row[c] for c in nterm_core_cols)

        # PR1 aligned residues & Pro% within aligned PR1 columns
        pr1_res = [m_row[c] for c in pr1_cols if m_row[c] != "-"]
        pr1_cov = len(pr1_res) / len(pr1_cols)
        pr1_pro_pct = (100.0 * pr1_res.count("P") / len(pr1_res)) if pr1_res else 0.0

        py_motif = "".join(m_row[c] for c in py_cols if c is not None)
        hx_aligned_str = "".join(m_row[c] for c in hx_cols)
        t534_site = mapped_site(m_row, seq, emb, hx_key_cols[534])  # type: ignore[arg-type]
        h535_site = mapped_site(m_row, seq, emb, hx_key_cols[535])  # type: ignore[arg-type]
        t538_site = mapped_site(m_row, seq, emb, hx_key_cols[538])  # type: ignore[arg-type]
        t542_site = mapped_site(m_row, seq, emb, hx_key_cols[542])  # type: ignore[arg-type]

        hx_native_start, hx_native_len, hx_native_str = longest_hx_tract(seq)

        dom_cov, dom_id = span_identity_and_cov(m_row, anchor_row, auts2_cols)
        w649_site = mapped_site(m_row, seq, emb, wc_cols[649])  # type: ignore[arg-type]
        c650_site = mapped_site(m_row, seq, emb, wc_cols[650])  # type: ignore[arg-type]

        records.append(
            {
                "subfamily": sf,
                "an_id": an,
                "ptn_id": ptn,
                "organism": lid.organism,
                "gene_db": f"{lid.db}={lid.gene_id}",
                "uniprot_acc": acc,
                "seq_len": seq_len,
                "pro_pct": round(pro_pct, 2),
                "his_pct": round(his_pct, 2),
                "net_basic_pct": round(net_charge_pct, 2),
                "max_pro_100aa_pct": round(max_p100, 1),
                "nterm_79_112_cov": round(nt_cov, 3),
                "nterm_79_112_id": round(nt_id, 3),
                "nterm_84_96_aln": nt_core_str,
                "pr1_289_471_cov": round(pr1_cov, 3),
                "pr1_289_471_pro_pct": round(pr1_pro_pct, 1),
                "py_516_519_aln": py_motif,
                "hx_525_542_aln": hx_aligned_str,
                "t534_homolog": t534_site,
                "h535_homolog": h535_site,
                "t538_homolog": t538_site,
                "t542_homolog": t542_site,
                "longest_native_hx_start": hx_native_start,
                "longest_native_hx_len": hx_native_len,
                "longest_native_hx_seq": hx_native_str,
                "auts2_645_840_cov": round(dom_cov, 3),
                "auts2_645_840_id": round(dom_id, 3),
                "w649_homolog": w649_site,
                "c650_homolog": c650_site,
            }
        )

    sf_order = {
        "PTHR14429:SF5": 0,
        "PTHR14429:SF20": 1,
        "PTHR14429:SF24": 2,
        "PTHR14429:SF22": 3,
    }
    records.sort(key=lambda r: (sf_order.get(str(r["subfamily"]), 9), int(str(r["an_id"])[2:])))

    out_tsv = here / "survey.tsv"
    fieldnames = list(records[0].keys())
    with out_tsv.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(records)

    # Print deterministic summary by subfamily
    print(f"Wrote {len(records)} leaf rows to {out_tsv.name}")
    by_sf: dict[str, list[dict[str, object]]] = defaultdict(list)
    for r in records:
        by_sf[str(r["subfamily"])].append(r)

    for sf in ["PTHR14429:SF5", "PTHR14429:SF20", "PTHR14429:SF24", "PTHR14429:SF22"]:
        rows = by_sf[sf]
        lens = [int(r["seq_len"]) for r in rows]  # type: ignore[arg-type]
        pros = [float(r["pro_pct"]) for r in rows]  # type: ignore[arg-type]
        hiss = [float(r["his_pct"]) for r in rows]  # type: ignore[arg-type]
        nt_present = sum(1 for r in rows if float(r["nterm_79_112_cov"]) >= 0.5)  # type: ignore[arg-type]
        nt_ids = [float(r["nterm_79_112_id"]) for r in rows if float(r["nterm_79_112_cov"]) >= 0.5]  # type: ignore[arg-type]
        pr1_pros = [float(r["pr1_289_471_pro_pct"]) for r in rows if float(r["pr1_289_471_cov"]) >= 0.5]  # type: ignore[arg-type]
        pppy_exact = sum(1 for r in rows if r["py_516_519_aln"] == "PPPY")
        t534_aa = Counter(str(r["t534_homolog"])[0] for r in rows)
        t538_aa = Counter(str(r["t538_homolog"])[0] for r in rows)
        hx6_plus = sum(1 for r in rows if int(r["longest_native_hx_len"]) >= 6)  # type: ignore[arg-type]
        dom_ids = [float(r["auts2_645_840_id"]) for r in rows if float(r["auts2_645_840_cov"]) >= 0.5]  # type: ignore[arg-type]
        wc_intact = sum(
            1 for r in rows
            if str(r["w649_homolog"]).startswith("W") and str(r["c650_homolog"]).startswith("C")
        )
        print(
            f"\n=== {sf} (n={len(rows)}) ===\n"
            f"  Length median (min-max): {statistics.median(lens):.0f} ({min(lens)}-{max(lens)}) aa\n"
            f"  Pro% mean: {statistics.mean(pros):.2f}%, His% mean: {statistics.mean(hiss):.2f}%\n"
            f"  N-term aa79-112 (>=50% cov): {nt_present}/{len(rows)}, mean id vs Q8WXX7: {100*statistics.mean(nt_ids):.1f}%\n"
            f"  PR1 aa289-471 mean Pro% (>=50% cov): {statistics.mean(pr1_pros):.1f}%\n"
            f"  Exact PPPY (aa516-519): {pppy_exact}/{len(rows)}\n"
            f"  T534 column residues: {dict(t534_aa)}; T538 column residues: {dict(t538_aa)}\n"
            f"  Native alternating HX tract >=6 aa: {hx6_plus}/{len(rows)}\n"
            f"  AUTS2 domain aa645-840 mean id vs Q8WXX7: {100*statistics.mean(dom_ids):.1f}%; W649-C650 dyad intact: {wc_intact}/{len(rows)}"
        )

    print("\n=== Key Representative Leaves ===")
    for acc in ["Q8WXX7", "A0A087WPF7", "E7F4D0", "Q9HCM7", "E9Q9T0", "D3ZWF2", "F5HJF8", "A0A9J7LY47", "B7PVX6"]:
        r = next(x for x in records if x["uniprot_acc"] == acc)
        print(
            f"  {r['uniprot_acc']} ({r['organism']}, {r['subfamily']}, {r['seq_len']} aa): "
            f"Nterm_cov={r['nterm_79_112_cov']} id={r['nterm_79_112_id']} [{r['nterm_84_96_aln']}], "
            f"PR1_cov={r['pr1_289_471_cov']} PR1_Pro={r['pr1_289_471_pro_pct']}%, "
            f"PY={r['py_516_519_aln']}, T534={r['t534_homolog']}, H535={r['h535_homolog']}, "
            f"T538={r['t538_homolog']}, T542={r['t542_homolog']}, "
            f"nativeHX={r['longest_native_hx_start']}:{r['longest_native_hx_seq']}, "
            f"AUTS2dom_id={r['auts2_645_840_id']}, WC={r['w649_homolog']}/{r['c650_homolog']}"
        )


if __name__ == "__main__":
    main()
