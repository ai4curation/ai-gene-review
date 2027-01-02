#!/usr/bin/env python3
"""Non-circular sequence, domain-architecture, and MSA conservation survey of PANTHER:PTHR46105.

Reads ONLY the PANTHER 19.0 release tree, alignment, and full-length leaf sequences from
``.cache/panther_release/PANTHER19.0.sqlite`` (303 leaves across 25 species and 26 subfamilies),
plus the raw ``SQ`` sequence blocks and ``DT ... sequence version`` headers of committed
``genes/*/*/*-uniprot.txt`` files for the 7 reviewed reference proteins (zero reads of GOA,
PAINT, Ensembl, InterPro2GO, or UniProt functional/comment/feature annotations).

Quantifies across all 303 PANTHER:PTHR46105 leaves:
1. N-terminal BTB/POZ homodimerization and corepressor-binding domain conservation across the
   entire family, anchored on human BACH1 (UniProtKB:O14867, sv=2) alignment columns including
   the hallmark BTB charged-pocket dyad/triad (Asp35 in beta1, His48 and Arg49 in alpha1) and
   hydrophobic dimer core (Asn25, Leu52, Tyr58, Phe59, Tyr92).
2. Mutually exclusive C-terminal DNA-binding and ligand-sensing effector architectures splitting
   PANTHER:PTHR46105 into three non-overlapping structural classes:
   - Class I (CNC-bZIP + disordered CP heme-sensor clade, PTN002918886: SF1 BACH1, SF8 BACH2,
     SF23 teleost/gar bach1b; 44 leaves): C-terminal CNC-bZIP basic motif (NxxAAxx[CS]R) plus
     multiple non-zinc-finger cysteine-proline (CP) heme-regulatory motifs, 0 C2H2/C2HC zinc
     fingers, 0 BEN domains.
   - Class II (BEN alpha-helical DNA/chromatin-binding clades: SF2 NACC2 at PTN002918899, 23
     leaves; SF3 NACC1 at PTN002918906, 21 leaves; 44 leaves total): C-terminal BEN domain
     core (LRRLLA..FFDRNTL / YCQNFAP / MCTNARR), 0 C2H2/C2HC zinc fingers, 0 CNC-bZIP domains.
   - Class III (C2H2/C2HC zinc-finger clades: remaining 21 ZBTB subfamilies, 215 leaves):
     C-terminal Cys2His2 / Cys2HisCys Zn2+-coordinating DNA-binding zinc-finger arrays (including
     explicit residue-level verification of all 7 human ZBTB paralogs ZBTB7A, ZBTB7B, ZBTB7C,
     ZBTB8A, ZBTB9, ZBTB22, ZBTB43 and length-stratification of C-terminally truncated TrEMBL
     fragments).
"""

from __future__ import annotations

import csv
import re
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    FamilyTree,
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

FAMILY = "PTHR46105"
OUT_DIR = Path("interpro/panther/PTHR46105/PTHR46105-bioinformatics")
TSV_PATH = OUT_DIR / "member_motifs.tsv"

BACH_SUBFAMILIES = frozenset({"PTHR46105:SF1", "PTHR46105:SF8", "PTHR46105:SF23"})
BEN_SUBFAMILIES = frozenset({"PTHR46105:SF2", "PTHR46105:SF3"})

# Sequence-only motif patterns (no GO or database annotations used):
# 1. CNC-bZIP basic DNA-contact motif (e.g. NRIAAQRCRKRK in human BACH1/BACH2)
CNC_BZIP_RE = re.compile(r"[NR]..AA..[CS]R[KR]")
# 2. BEN alpha-helical domain conserved core motifs (shared across NACC1/NACC2 orthologs)
BEN_CORE_RE = re.compile(r"(?:LRRLLA.{2}FFDRNTL|YC.NFAP.{5,9}MN.IAADMCTNARR|MCTNARR)")
# 3. Canonical PROSITE-type C2H2 zinc finger: C-x(2,4)-C-x(12)-H-x(3,5)-H
ZF_C2H2_CANON_RE = re.compile(r"C.{2,4}C.{12}H.{3,5}H")
# 4. Relaxed Zn2+-coordinating C2H2 / C2HC zinc finger (captures C-x(1,5)-C-x(11,14)-H-x(3,5)-[HC],
#    such as ZBTB7A ZF4 C2HC 468..490 CDSCCKTFVRSDHLHRHLKKDGC and ZBTB9/22/43 C2HC ZF3)
ZF_COORD_RELAX_RE = re.compile(r"C.{1,5}C.{11,14}H.{3,5}[HC]")
# 5. Degenerate non-canonical N-terminal pseudo-finger in ZBTB9/ZBTB22/ZBTB43 (C-x-C-x(12)-H-x(3,5)-[^HC])
ZF_DEGEN_CXC_RE = re.compile(r"C.C.{12}H.{3,5}[^HC]")
# 6. Cysteine-proline dipeptide (evaluated outside Zn2+-coordinating zinc-finger spans)
CP_RE = re.compile(r"CP")

# Conserved N-terminal BTB/POZ pocket & dimerization positions anchored on human BACH1 (O14867, sv=2)
BTB_SITES_BACH1: list[tuple[str, int, tuple[str, ...]]] = [
    ("N25", 25, ("N",)),
    ("D35", 35, ("D",)),
    ("H48", 48, ("H",)),
    ("R49", 49, ("R", "K")),
    ("L52", 52, ("L", "M", "I", "V")),
    ("Y58", 58, ("Y", "F")),
    ("F59", 59, ("F", "Y", "L")),
    ("Y92", 92, ("Y", "F")),
]

CURATED_TARGETS: list[tuple[str, str, str]] = [
    ("human", "BACH1", "O14867"),
    ("human", "BACH2", "Q9BYV9"),
    ("mouse", "Bach2", "P97303"),
    ("human", "NACC1", "Q96RE7"),
    ("human", "NACC2", "Q96BF6"),
    ("human", "ZBTB7A", "O95365"),
    ("human", "ZBTB7B", "O15156"),
]


def read_uniprot_sq_and_sv(path: Path) -> tuple[str, int]:
    """Extract only the raw SQ amino-acid sequence and DT sequence version from a UniProt flatfile."""
    text = path.read_text(encoding="utf-8")
    sv_match = re.search(r"^DT\s+.*sequence version (\d+)\.", text, re.MULTILINE)
    sv = int(sv_match.group(1)) if sv_match else 0
    sq_match = re.search(r"^SQ\s+SEQUENCE.*\n((?:^\s+.*\n)+)^//", text, re.MULTILINE)
    seq = re.sub(r"\s+", "", sq_match.group(1)) if sq_match else ""
    return seq, sv


def non_overlapping_spans(pattern: re.Pattern[str], seq: str) -> list[tuple[int, int, str]]:
    """Return 1-based inclusive (start, end, match_str) non-overlapping regex hits."""
    return [(m.start() + 1, m.end(), m.group(0)) for m in pattern.finditer(seq)]


def count_non_zf_cp_motifs(seq: str, zf_spans: list[tuple[int, int, str]], btb_end: int = 135) -> tuple[int, list[int]]:
    """Count CP dipeptides that do NOT lie inside C2H2/C2HC zinc-finger spans or the folded BTB core.

    In ZBTB proteins (e.g. ZBTB7A Cys384-Pro385 in CPICE..., ZBTB7B Cys348-Pro349 in CPVCH...),
    Cys-Pro occurs as the structural C-P-x-C Zn2+-chelation knuckle of a zinc finger rather than a
    disordered heme-regulatory CP motif. Filtering out zinc-finger spans and the N-terminal folded
    BTB core (>135 aa) cleanly isolates C-terminal/IDR CP motifs.
    """
    positions: list[int] = []
    for m in CP_RE.finditer(seq):
        pos1 = m.start() + 1
        if pos1 <= btb_end:
            continue
        in_zf = any((s - 2) <= pos1 <= (e + 2) for s, e, _ in zf_spans)
        if not in_zf:
            positions.append(pos1)
    return len(positions), positions


def subfamily_sort_key(sf: str) -> tuple[int, str]:
    """Sort PTHR46105:SF<N> numerically by N."""
    if ":SF" in sf:
        return (int(sf.split(":SF", 1)[1]), sf)
    return (999, sf)


def mrca_of_nodes(tree: FamilyTree, ans: list[str]) -> str:
    """Compute the MRCA AN identifier of one or more tree nodes."""
    cur = ans[0]
    for nxt in ans[1:]:
        cur = tree.mrca(cur, nxt)
    return cur


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    rel = PantherRelease()
    tree = rel.tree(FAMILY)
    if tree is None:
        raise RuntimeError(f"Family {FAMILY} not found in PANTHER release database")
    seqs = rel.sequences(FAMILY)
    msa = rel.alignment(FAMILY)

    leaves = tree.leaves_below(tree.root)
    acc_to_an: dict[str, str] = {}
    for an in leaves:
        parsed = parse_long_id(tree.nodes[an].long_id)
        if parsed.accession:
            acc_to_an[parsed.accession] = an

    # Map BTB anchor columns from human BACH1 (UniProtKB:O14867)
    b1_an = acc_to_an["O14867"]
    b1_lid = tree.nodes[b1_an].long_id
    b1_seq = seqs[b1_lid]
    b1_emb = embed_row(msa[b1_an], b1_seq)
    if b1_emb is None:
        raise RuntimeError("Failed to embed BACH1 alignment row")

    btb_cols: list[tuple[str, int, int, tuple[str, ...]]] = []
    for label, pos, expected in BTB_SITES_BACH1:
        col = column_of_position(b1_emb, pos)
        if col is None:
            raise RuntimeError(f"BACH1 {label} (pos {pos}) has no match column in MSA")
        if b1_seq[pos - 1] not in expected:
            raise RuntimeError(f"BACH1 {label} expected {expected}, observed {b1_seq[pos - 1]}")
        btb_cols.append((label, pos, col, expected))

    # Verify committed UniProt SQ blocks against PANTHER 19.0 sequences
    print("=== 1. COMMITTED UNIPROT SQ vs PANTHER 19.0 VERIFICATION ===")
    for org_dir, sym, acc in CURATED_TARGETS:
        up_file = Path("genes") / org_dir / sym / f"{sym}-uniprot.txt"
        up_seq, sv = read_uniprot_sq_and_sv(up_file)
        an = acc_to_an[acc]
        p_seq = seqs[tree.nodes[an].long_id]
        emb = embed_row(msa[an], p_seq)
        assert emb is not None
        mapped = []
        for lbl, _, col, _ in btb_cols:
            p_pos, _ = emb[col]
            aa = p_seq[p_pos - 1] if p_pos > 0 else "-"
            mapped.append(f"{lbl}->{aa}{p_pos}" if p_pos > 0 else f"{lbl}->gap")
        print(
            f"  {org_dir}/{sym} ({acc}, sv={sv}, {an}, {tree.ptn_of.get(an, '')}): "
            f"len={len(up_seq)} aa, exact_match={up_seq == p_seq} | BTB: {', '.join(mapped)}"
        )

    # Evaluate every leaf and write member_motifs.tsv
    rows_out: list[dict[str, str | int]] = []
    sf_groups: dict[str, list[dict[str, str | int]]] = defaultdict(list)

    for an in sorted(leaves, key=lambda x: (subfamily_sort_key(tree.subfamily_of.get(x, "")), x)):
        nd = tree.nodes[an]
        parsed = parse_long_id(nd.long_id)
        sf = tree.subfamily_of.get(an, "")
        ptn = tree.ptn_of.get(an, "")
        seq = seqs[nd.long_id]
        row_msa = msa[an]
        emb = embed_row(row_msa, seq)
        if emb is None:
            raise RuntimeError(f"Failed to embed {an} ({nd.long_id})")

        # BTB pocket & core conservation
        btb_present = 0
        btb_conserved = 0
        d35_res = "-"
        h48_res = "-"
        r49_res = "-"
        for lbl, _, col, expected in btb_cols:
            p_pos, _ = emb[col]
            aa = seq[p_pos - 1] if p_pos > 0 else "-"
            if aa != "-":
                btb_present += 1
            if aa in expected:
                btb_conserved += 1
            if lbl == "D35":
                d35_res = f"{aa}{p_pos}" if p_pos > 0 else "-"
            elif lbl == "H48":
                h48_res = f"{aa}{p_pos}" if p_pos > 0 else "-"
            elif lbl == "R49":
                r49_res = f"{aa}{p_pos}" if p_pos > 0 else "-"

        # C-terminal architecture motifs
        bzip_hits = non_overlapping_spans(CNC_BZIP_RE, seq)
        ben_hits = non_overlapping_spans(BEN_CORE_RE, seq)
        zf_canon_hits = non_overlapping_spans(ZF_C2H2_CANON_RE, seq)
        zf_relax_hits = non_overlapping_spans(ZF_COORD_RELAX_RE, seq)
        non_zf_cp_n, non_zf_cp_pos = count_non_zf_cp_motifs(seq, zf_relax_hits)

        if sf in BACH_SUBFAMILIES:
            clade_class = "CNC_BZIP_HEME"
        elif sf in BEN_SUBFAMILIES:
            clade_class = "BEN_DOMAIN"
        else:
            clade_class = "ZBTB_C2H2_ZF"

        rec: dict[str, str | int] = {
            "an_id": an,
            "leaf_ptn": ptn,
            "subfamily": sf,
            "clade_class": clade_class,
            "organism": parsed.organism,
            "gene_db_id": f"{parsed.db}:{parsed.gene_id}",
            "uniprot_acc": parsed.accession,
            "seq_len": len(seq),
            "btb_aligned_8": btb_present,
            "btb_conserved_8": btb_conserved,
            "btb_D35_equiv": d35_res,
            "btb_H48_equiv": h48_res,
            "btb_R49_equiv": r49_res,
            "has_cnc_bzip": int(bool(bzip_hits)),
            "cnc_bzip_span": f"{bzip_hits[0][0]}-{bzip_hits[0][1]}:{bzip_hits[0][2]}" if bzip_hits else "",
            "non_zf_cp_count": non_zf_cp_n,
            "non_zf_cp_positions": ",".join(str(p) for p in non_zf_cp_pos),
            "has_ben_core": int(bool(ben_hits)),
            "zf_c2h2_canon_count": len(zf_canon_hits),
            "zf_coord_relax_count": len(zf_relax_hits),
            "zf_coord_spans": ";".join(f"{s}-{e}" for s, e, _ in zf_relax_hits),
        }
        rows_out.append(rec)
        sf_groups[sf].append(rec)

    fieldnames = list(rows_out[0].keys())
    with TSV_PATH.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    # Summarize family-wide BTB conservation and 3-class architecture separation
    total_n = len(rows_out)
    orgs_all = {str(r["organism"]) for r in rows_out}
    d35_ok = sum(1 for r in rows_out if str(r["btb_D35_equiv"]).startswith("D"))
    d35_present = sum(1 for r in rows_out if r["btb_D35_equiv"] != "-")
    h48_ok = sum(1 for r in rows_out if str(r["btb_H48_equiv"]).startswith("H"))
    h48_present = sum(1 for r in rows_out if r["btb_H48_equiv"] != "-")
    r49_ok = sum(1 for r in rows_out if str(r["btb_R49_equiv"])[:1] in ("R", "K"))
    r49_only_r = sum(1 for r in rows_out if str(r["btb_R49_equiv"]).startswith("R"))
    r49_present = sum(1 for r in rows_out if r["btb_R49_equiv"] != "-")
    btb_ge6 = sum(1 for r in rows_out if int(r["btb_conserved_8"]) >= 6)
    btb_full_present = sum(1 for r in rows_out if int(r["btb_aligned_8"]) == 8)

    print(f"\n=== 2. GLOBAL FAMILY SUMMARY ({total_n} leaves, {len(orgs_all)} species, {len(sf_groups)} subfamilies) ===")
    print(f"  BTB 8-position panel fully aligned (no N-terminal gap): {btb_full_present}/{total_n}")
    print(f"  BTB >=6/8 conserved positions: {btb_ge6}/{total_n}")
    print(f"  BTB pocket Asp35-equiv: D in {d35_ok}/{d35_present} aligned leaves (gaps={total_n - d35_present})")
    print(f"  BTB pocket His48-equiv: H in {h48_ok}/{h48_present} aligned leaves (gaps={total_n - h48_present})")
    print(f"  BTB pocket Arg49-equiv: R in {r49_only_r}/{r49_present}, R/K in {r49_ok}/{r49_present} aligned leaves (gaps={total_n - r49_present})")

    print("\n=== 3. THREE MUTUALLY EXCLUSIVE C-TERMINAL ARCHITECTURES ===")
    for cls in ("CNC_BZIP_HEME", "BEN_DOMAIN", "ZBTB_C2H2_ZF"):
        sub = [r for r in rows_out if r["clade_class"] == cls]
        n_cls = len(sub)
        n_bzip = sum(int(r["has_cnc_bzip"]) for r in sub)
        n_cp2 = sum(1 for r in sub if int(r["non_zf_cp_count"]) >= 2)
        n_cp3 = sum(1 for r in sub if int(r["non_zf_cp_count"]) >= 3)
        n_ben = sum(int(r["has_ben_core"]) for r in sub)
        n_zf_can = sum(1 for r in sub if int(r["zf_c2h2_canon_count"]) >= 1)
        n_zf_rel = sum(1 for r in sub if int(r["zf_coord_relax_count"]) >= 1)
        zero_zf = [r for r in sub if int(r["zf_coord_relax_count"]) == 0]
        print(
            f"  {cls:15s}: leaves={n_cls:3d} | cnc_bzip={n_bzip:3d}/{n_cls} | "
            f"non_zf_CP>=2={n_cp2:3d}/{n_cls} (>=3={n_cp3:3d}/{n_cls}) | "
            f"ben_core={n_ben:3d}/{n_cls} | zf_canon>=1={n_zf_can:3d}/{n_cls} | zf_relax>=1={n_zf_rel:3d}/{n_cls}"
        )
        if cls == "ZBTB_C2H2_ZF" and zero_zf:
            print(f"    ZBTB leaves with 0 relaxed ZF hits ({len(zero_zf)}):")
            for zr in zero_zf:
                print(
                    f"      {zr['subfamily']} {zr['organism']} {zr['uniprot_acc']} "
                    f"(len={zr['seq_len']} aa, AN={zr['an_id']}, PTN={zr['leaf_ptn']})"
                )
        if cls == "CNC_BZIP_HEME":
            no_bzip = [r for r in sub if int(r["has_cnc_bzip"]) == 0]
            if no_bzip:
                print(f"    BACH-clade leaves without CNC-bZIP hit ({len(no_bzip)}):")
                for br in no_bzip:
                    print(
                        f"      {br['subfamily']} {br['organism']} {br['uniprot_acc']} "
                        f"(len={br['seq_len']} aa, CP_n={br['non_zf_cp_count']})"
                    )
        if cls == "BEN_DOMAIN":
            no_ben = [r for r in sub if int(r["has_ben_core"]) == 0]
            if no_ben:
                print(f"    BEN-clade leaves without BEN core hit ({len(no_ben)}):")
                for nr in no_ben:
                    print(
                        f"      {nr['subfamily']} {nr['organism']} {nr['uniprot_acc']} "
                        f"(len={nr['seq_len']} aa)"
                    )

    print("\n=== 4. PER-SUBFAMILY BREAKDOWN (ALL 26 SUBFAMILIES) ===")
    for sf in sorted(sf_groups, key=subfamily_sort_key):
        items = sf_groups[sf]
        ans = [str(r["an_id"]) for r in items]
        mrca_an = mrca_of_nodes(tree, ans)
        mrca_ptn = tree.ptn_of.get(mrca_an, "")
        mrca_nd = tree.nodes[mrca_an]
        orgs = {str(r["organism"]) for r in items}
        humans = [str(r["uniprot_acc"]) for r in items if r["organism"] == "HUMAN"]
        lens = [int(r["seq_len"]) for r in items]
        bzip_c = sum(int(r["has_cnc_bzip"]) for r in items)
        ben_c = sum(int(r["has_ben_core"]) for r in items)
        zfr_counts = Counter(int(r["zf_coord_relax_count"]) for r in items)
        cp_min = min(int(r["non_zf_cp_count"]) for r in items)
        cp_max = max(int(r["non_zf_cp_count"]) for r in items)
        print(
            f"  {sf:16s} mrca={mrca_ptn} ({mrca_nd.event}:{mrca_nd.taxon or 'NA'}, cov={len(tree.leaves_below(mrca_an)):3d}) "
            f"n={len(items):2d} sp={len(orgs):2d} len={min(lens):3d}-{max(lens):4d} "
            f"bzip={bzip_c:2d} cp={cp_min}-{cp_max:2d} ben={ben_c:2d} zf_dist={dict(sorted(zfr_counts.items()))} human={humans}"
        )

    print("\n=== 5. ALL 11 HUMAN PROTEINS IN PTHR46105 ===")
    for r in sorted([x for x in rows_out if x["organism"] == "HUMAN"], key=lambda x: subfamily_sort_key(str(x["subfamily"]))):
        acc = str(r["uniprot_acc"])
        lid = tree.nodes[str(r["an_id"])].long_id
        seq = seqs[lid]
        degen = non_overlapping_spans(ZF_DEGEN_CXC_RE, seq)
        print(
            f"  {r['subfamily']:16s} {acc:8s} len={r['seq_len']:3d} cls={r['clade_class']:14s} "
            f"BTB={r['btb_D35_equiv']}/{r['btb_H48_equiv']}/{r['btb_R49_equiv']} "
            f"bzip={r['cnc_bzip_span'] or 'none'} non_zf_CP={r['non_zf_cp_count']}({r['non_zf_cp_positions']}) "
            f"ben={r['has_ben_core']} zf_canon={r['zf_c2h2_canon_count']} zf_relax={r['zf_coord_relax_count']}({r['zf_coord_spans']}) "
            f"degen_CxC={[(s, e, m) for s, e, m in degen]}"
        )


if __name__ == "__main__":
    main()
