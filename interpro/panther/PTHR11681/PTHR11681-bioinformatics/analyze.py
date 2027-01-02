#!/usr/bin/env python3
"""Standalone non-circular sequence & phylogenetic architecture survey of PANTHER:PTHR11681.

Reads ONLY `.cache/panther_release/PANTHER19.0.sqlite` (zero reads of PTHR11681-entries.csv,
PTHR11681-paint.tsv, PTHR11681-metadata.yaml, or any *-ai-review.yaml).

Outputs:
  - survey.tsv: Per-leaf architectural, motif, disulfide, salt-bridge, and copeptin table (47 leaves).
  - Prints summary statistics across subfamilies and tree clades to stdout.
"""

from __future__ import annotations

import csv
import pathlib
import re
import sqlite3
import zlib
from collections import Counter, defaultdict

FAMILY_ID = "PTHR11681"
ANCHOR_ACC = "P01178"  # Human OXT (125 aa; 1:1 with the 125 PANTHER match columns)

# Canonical 1-based coordinates on human P01178 (= 1-based PANTHER match columns)
NONAPEPTIDE_COLS = list(range(20, 29))  # Cys20-Tyr21-Ile22-Gln23-Asn24-Cys25-Pro26-Leu27-Gly28
CYS1_COL = 20
ASN5_COL = 24
CYS6_COL = 25
PRO7_COL = 26
POS8_COL = 27
GLY9_COL = 28
GKR_COLS = [29, 30, 31]  # Gly29-Lys30-Arg31 amidation/prohormone convertase site
NP_CYS_COLS = [41, 44, 52, 58, 59, 65, 75, 85, 92, 98, 104, 105, 110, 116]  # 14 Cys (7 disulfides)
SALT_BRIDGE_COL = 78  # P01178 Glu78 = mature Neurophysin-I Glu47
TYR_POCKET_COL = 80   # P01178 Tyr80 = mature Neurophysin-I Tyr49


def parse_fasta(text: str) -> dict[str, str]:
    records: dict[str, str] = {}
    header: str | None = None
    chunks: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith(">"):
            if header is not None:
                records[header] = "".join(chunks)
            header = line[1:].strip()
            chunks = []
        else:
            chunks.append(line)
    if header is not None:
        records[header] = "".join(chunks)
    return records


def map_msa_to_full_coords(msa_row: str, full_seq: str) -> tuple[dict[int, int], int, int]:
    """Map 1-based match column -> 1-based full-sequence coordinate via subsequence DP.

    PANTHER19.0.sqlite stores the 125 uppercase match states (or '-') in `msa`, while
    `sequences` stores the full unaligned protein sequence (including N/C extensions and
    any internal insert states omitted from `msa`). Because every non-gap match-state
    residue in `msa_row` comes verbatim from `full_seq` in order, we align the ungapped
    match characters to `full_seq` maximizing contiguous runs so insertions land cleanly.
    """
    match_chars: list[tuple[int, str]] = [
        (col_idx, ch)
        for col_idx, ch in enumerate(msa_row, start=1)
        if ch != "-"
    ]
    m = len(match_chars)
    n = len(full_seq)
    if m == 0:
        return {}, 0, 0

    # Standard DP aligning match_chars (length m, all must match identical AA in full_seq)
    # with affine preference for contiguous matches (avoiding spurious splits across repeats).
    neg_inf = -10**9
    # dp_match[i][j]: match_chars[i-1] aligned to full_seq[j-1]
    # Use two-row traceback over i=1..m, j=1..n
    back: list[bytearray] = [bytearray(n + 1) for _ in range(m + 1)]
    prev_match = [neg_inf] * (n + 1)
    prev_best = [0] * (n + 1)
    prev_best_j = list(range(n + 1))

    for i in range(1, m + 1):
        _, target_aa = match_chars[i - 1]
        cur_match = [neg_inf] * (n + 1)
        for j in range(1, n + 1):
            if full_seq[j - 1] == target_aa:
                if i == 1:
                    # Prefer earliest start unless later is much more contiguous
                    cur_match[j] = 10
                    back[i][j] = 0
                else:
                    # Either contiguous from j-1 (bonus +5) or gapped from best k < j-1 (penalty -2)
                    contig_score = prev_match[j - 1] + 15 if prev_match[j - 1] > neg_inf // 2 else neg_inf
                    gap_score = prev_best[j - 2] + 8 if j >= 2 and prev_best[j - 2] > neg_inf // 2 else neg_inf
                    if contig_score >= gap_score and contig_score > neg_inf // 2:
                        cur_match[j] = contig_score
                        back[i][j] = 1  # came from j-1
                    elif gap_score > neg_inf // 2:
                        cur_match[j] = gap_score
                        back[i][j] = 2  # came from prev_best_j[j-2]
        # Recompute prefix maxima of cur_match for next row's gapped transitions
        best_val = neg_inf
        best_idx = 0
        cur_best = [neg_inf] * (n + 1)
        cur_best_j = [0] * (n + 1)
        for j in range(1, n + 1):
            if cur_match[j] > best_val:
                best_val = cur_match[j]
                best_idx = j
            cur_best[j] = best_val
            cur_best_j[j] = best_idx
        prev_match = cur_match
        prev_best = cur_best
        # Store prev_best_j snapshot for traceback if needed
        if i == 1:
            best_j_history = [prev_best_j, cur_best_j]
        else:
            best_j_history.append(cur_best_j)

    end_j = best_j_history[m][n]
    if end_j == 0 or prev_match[end_j] <= neg_inf // 2:
        raise RuntimeError(f"Failed to align MSA match states to full sequence (len={n})")

    col_to_seq: dict[int, int] = {}
    j = end_j
    for i in range(m, 0, -1):
        col_idx, _ = match_chars[i - 1]
        col_to_seq[col_idx] = j
        code = back[i][j]
        if code == 1:
            j = j - 1
        elif code == 2:
            j = best_j_history[i - 1][j - 2]
        else:
            j = 0

    first_seq_pos = col_to_seq[match_chars[0][0]]
    last_seq_pos = col_to_seq[match_chars[-1][0]]
    return col_to_seq, first_seq_pos, last_seq_pos


def parse_newick_clades(tree_str: str) -> tuple[dict[str, set[str]], dict[str, dict[str, str]]]:
    """Extract AN_id -> descendant leaf AN set and NHX metadata from PANTHER Newick tree."""
    # Tokenize parentheses, commas, and node labels + [&&NHX:...]
    pos = 0
    length = len(tree_str)
    clade_leaves: dict[str, set[str]] = {}
    nhx_meta: dict[str, dict[str, str]] = {}

    def parse_subtree() -> set[str]:
        nonlocal pos
        leaves_here: set[str] = set()
        if pos < length and tree_str[pos] == "(":
            pos += 1  # consume '('
            while True:
                leaves_here |= parse_subtree()
                if pos < length and tree_str[pos] == ",":
                    pos += 1
                elif pos < length and tree_str[pos] == ")":
                    pos += 1
                    break
                else:
                    break
        # Read label:branch_length[&&NHX:...]
        start = pos
        while pos < length and tree_str[pos] not in ",);":
            if tree_str[pos] == "[":
                end_br = tree_str.find("]", pos)
                pos = end_br + 1 if end_br != -1 else length
            else:
                pos += 1
        token = tree_str[start:pos]
        label_part = token.split("[", 1)[0]
        label = label_part.split(":", 1)[0].strip()
        meta: dict[str, str] = {}
        nhx_match = re.search(r"\[&&NHX:([^\]]+)\]", token)
        if nhx_match:
            for kv in nhx_match.group(1).split(":"):
                if "=" in kv:
                    k, v = kv.split("=", 1)
                    meta[k] = v
        node_an = meta.get("ID") or label
        if not leaves_here and label.startswith("AN"):
            leaves_here = {label}
        if node_an:
            clade_leaves[node_an] = set(leaves_here)
            nhx_meta[node_an] = meta
        return leaves_here

    parse_subtree()
    return clade_leaves, nhx_meta


def classify_pos8(aa: str, has_ring: bool) -> str:
    if not has_ring or aa == "-":
        return "ABSENT_OR_NONCYCLIC"
    if aa in {"L", "I", "V"}:
        return "NEUTRAL_ALIPHATIC"
    if aa in {"R", "K"}:
        return "BASIC"
    if aa == "P":
        return "PROLINE"
    return f"OTHER({aa})"


def main() -> None:
    out_dir = pathlib.Path(__file__).resolve().parent
    repo_root = out_dir.parents[3]
    db_path = repo_root / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    if not db_path.exists():
        raise FileNotFoundError(f"PANTHER SQLite cache not found at {db_path}")

    con = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
    cur = con.cursor()

    row = cur.execute(
        "SELECT family, tree, msa, sequences FROM family WHERE family = ?",
        (FAMILY_ID,),
    ).fetchone()
    if row is None:
        raise RuntimeError(f"{FAMILY_ID} not found in {db_path}")

    _, tree_blob, msa_blob, seq_blob = row
    tree_txt = zlib.decompress(tree_blob).decode("utf-8")
    msa_txt = zlib.decompress(msa_blob).decode("utf-8")
    seq_txt = zlib.decompress(seq_blob).decode("utf-8")

    leaves_an_to_acc = dict(
        cur.execute("SELECT an, accession FROM leaf WHERE family = ?", (FAMILY_ID,)).fetchall()
    )
    nodes_by_an = {
        an: (ptn, subfam)
        for ptn, _, an, subfam in cur.execute(
            "SELECT ptn, family, an, subfamily FROM node WHERE family = ?", (FAMILY_ID,)
        ).fetchall()
    }
    con.close()

    msa_map = parse_fasta(msa_txt)
    seq_raw = parse_fasta(seq_txt)

    seq_by_acc: dict[str, str] = {}
    org_by_acc: dict[str, str] = {}
    gene_db_by_acc: dict[str, str] = {}
    for hdr, seq in seq_raw.items():
        parts = hdr.split("|")
        org = parts[0]
        gene_db = parts[1] if len(parts) > 1 else ""
        acc = ""
        for p in parts:
            if p.startswith("UniProtKB="):
                acc = p.split("=", 1)[1]
        seq_by_acc[acc] = seq
        org_by_acc[acc] = org
        gene_db_by_acc[acc] = gene_db

    # Verify anchor sequence P01178 maps 1:1 to MSA match columns 1..125
    anchor_an = next(an for an, acc in leaves_an_to_acc.items() if acc == ANCHOR_ACC)
    anchor_msa = msa_map[anchor_an]
    assert anchor_msa == seq_by_acc[ANCHOR_ACC], "Expected P01178 to match 125 PANTHER MSA columns 1:1"

    clade_leaves, nhx_meta = parse_newick_clades(tree_txt)

    # Check subfamily monophyly in the PANTHER tree
    sf_to_leaves: dict[str, set[str]] = defaultdict(set)
    for an in leaves_an_to_acc:
        _, sf = nodes_by_an[an]
        sf_to_leaves[sf].add(an)

    sf_monophyly: dict[str, str] = {}
    for sf, sf_set in sorted(sf_to_leaves.items()):
        matching_nodes = [
            f"{nodes_by_an[nid][0]}({nid})"
            for nid, desc in clade_leaves.items()
            if desc == sf_set and nid in nodes_by_an
        ]
        sf_monophyly[sf] = matching_nodes[0] if matching_nodes else "PARAPHYLETIC"

    survey_rows: list[dict[str, object]] = []
    for an in sorted(leaves_an_to_acc, key=lambda x: int(x[2:])):
        acc = leaves_an_to_acc[an]
        ptn, sf = nodes_by_an[an]
        msa_row = msa_map[an]
        full_seq = seq_by_acc[acc]
        col_to_seq, first_pos, last_pos = map_msa_to_full_coords(msa_row, full_seq)

        nonapep_aln = "".join(msa_row[c - 1] for c in NONAPEPTIDE_COLS)
        gkr_aln = "".join(msa_row[c - 1] for c in GKR_COLS)
        cys1_aa = msa_row[CYS1_COL - 1]
        asn5_aa = msa_row[ASN5_COL - 1]
        cys6_aa = msa_row[CYS6_COL - 1]
        pro7_aa = msa_row[PRO7_COL - 1]
        pos8_aa = msa_row[POS8_COL - 1]
        gly9_aa = msa_row[GLY9_COL - 1]

        has_nonapep_ring = cys1_aa == "C" and cys6_aa == "C"
        pos8_class = classify_pos8(pos8_aa, has_nonapep_ring)

        # Full-sequence nonapeptide coordinates if both C20 and G28 are aligned
        if CYS1_COL in col_to_seq and GLY9_COL in col_to_seq:
            pep_start = col_to_seq[CYS1_COL]
            pep_end = col_to_seq[GLY9_COL]
            nonapep_coords = f"{pep_start}-{pep_end}"
        else:
            nonapep_coords = "NONE"

        # Check for alternative tandem amidated peptide motifs in N-terminal region before Neurophysin
        np_first_col = NP_CYS_COLS[0]
        np_start_seq = col_to_seq.get(np_first_col, first_pos)
        nterm_pre_np = full_seq[: max(0, np_start_seq - 1)]
        tandem_ngfff = len(re.findall(r"NGFFFGKR", nterm_pre_np))

        # 14 Neurophysin cysteines
        np_cys_present = sum(1 for c in NP_CYS_COLS if msa_row[c - 1] == "C")
        missing_np_cys = [
            f"C{c}->{msa_row[c - 1]}" for c in NP_CYS_COLS if msa_row[c - 1] != "C"
        ]

        # Salt-bridge Glu78 (= mature NP Glu47) and pocket Tyr80 (= mature NP Tyr49)
        e78_aa = msa_row[SALT_BRIDGE_COL - 1]
        e78_pos = col_to_seq.get(SALT_BRIDGE_COL, 0)
        y80_aa = msa_row[TYR_POCKET_COL - 1]
        y80_pos = col_to_seq.get(TYR_POCKET_COL, 0)

        # C-terminal extension after last aligned Neurophysin/OXT match column
        # Use col 120 (end of conserved Neurophysin core, P01178 Ala120 / P01185 Phe120) as boundary
        np_core_end_cols = [c for c in range(125, 109, -1) if c in col_to_seq]
        ctail_start = (col_to_seq[np_core_end_cols[0]] + 1) if np_core_end_cols else (last_pos + 1)
        ctail_seq = full_seq[ctail_start - 1 :]
        ctail_len = len(ctail_seq)
        has_copeptin_tail = ctail_len >= 18
        leu_core_match = re.search(r"[LVIM]L.[LVIM][LVIM].[LVIM]", ctail_seq)
        sequon_match = re.search(r"N[^P][ST]", ctail_seq)
        sequon_str = (
            f"{sequon_match.group(0)}@{ctail_start + sequon_match.start()}"
            if sequon_match
            else "NONE"
        )

        starts_with_met = full_seq.startswith("M")
        has_signal_region = starts_with_met and (
            (CYS1_COL in col_to_seq and col_to_seq[CYS1_COL] >= 16) or tandem_ngfff > 0
        )

        if tandem_ngfff > 0:
            arch = "TANDEM_NGFFFAMIDE_NP"
        elif not has_nonapep_ring:
            arch = "TRUNCATED_OR_MISPREDICTED_NO_PEPTIDE"
        elif np_cys_present < 14:
            arch = "DIVERGENT_OR_GAPPED_NP_CYS"
        elif not has_signal_region:
            arch = "MATURE_FRAGMENT_NO_SIGNAL"
        elif has_copeptin_tail and sequon_match:
            arch = "PREPRO_NONAPEPTIDE_NP_GLYCOCOPEPTIN"
        elif has_copeptin_tail:
            arch = "PREPRO_NONAPEPTIDE_NP_CTAIL_UNGLYCO"
        else:
            arch = "PREPRO_NONAPEPTIDE_NP_SHORT"

        survey_rows.append(
            {
                "an": an,
                "ptn": ptn,
                "accession": acc,
                "organism": org_by_acc[acc],
                "gene_id": gene_db_by_acc[acc],
                "subfamily": sf,
                "seq_len": len(full_seq),
                "starts_with_met": starts_with_met,
                "has_signal_region": has_signal_region,
                "has_nonapeptide_ring": has_nonapep_ring,
                "nonapeptide_aln": nonapep_aln,
                "nonapeptide_coords": nonapep_coords,
                "cys1_cys6_asn5_pro7_gly9": f"{cys1_aa}{cys6_aa}{asn5_aa}{pro7_aa}{gly9_aa}",
                "pos8_aa": pos8_aa,
                "pos8_class": pos8_class,
                "cleavage_amidation_motif": gkr_aln,
                "tandem_ngfff_repeats": tandem_ngfff,
                "np_cys_count": np_cys_present,
                "missing_np_cys": ",".join(missing_np_cys) if missing_np_cys else "NONE",
                "salt_bridge_e78": f"{e78_aa}{e78_pos}" if e78_pos else e78_aa,
                "e78_conserved": e78_aa == "E",
                "pocket_y80": f"{y80_aa}{y80_pos}" if y80_pos else y80_aa,
                "ctail_len": ctail_len,
                "has_copeptin_tail": has_copeptin_tail,
                "has_leu_core": bool(leu_core_match),
                "nxst_sequon": sequon_str,
                "architecture_class": arch,
            }
        )

    tsv_path = out_dir / "survey.tsv"
    fieldnames = list(survey_rows[0].keys())
    with tsv_path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(survey_rows)

    print(f"Wrote {len(survey_rows)} rows to {tsv_path}")
    print("\n=== Subfamily Monophyly in PANTHER 19.0 Tree ===")
    for sf, status in sorted(sf_monophyly.items()):
        print(f"  {sf}: n={len(sf_to_leaves[sf]):2d}  monophyly={status}")

    print("\n=== Architecture Breakdown ===")
    for arch, cnt in Counter(str(r["architecture_class"]) for r in survey_rows).most_common():
        print(f"  {arch}: {cnt}")

    print("\n=== Position-8 Residue Breakdown by Subfamily ===")
    for sf in sorted(sf_to_leaves):
        sub = [r for r in survey_rows if r["subfamily"] == sf]
        p8_counts = Counter(f"{r['pos8_aa']}({r['pos8_class']})" for r in sub)
        glyco_cnt = sum(1 for r in sub if r["nxst_sequon"] != "NONE")
        copeptin_cnt = sum(1 for r in sub if r["has_copeptin_tail"])
        e78_cnt = sum(1 for r in sub if r["e78_conserved"])
        cys14_cnt = sum(1 for r in sub if r["np_cys_count"] == 14)
        print(
            f"  {sf} (n={len(sub)}): pos8={dict(p8_counts)} | "
            f"E78={e78_cnt}/{len(sub)} | 14Cys={cys14_cnt}/{len(sub)} | "
            f"C-tail>=18aa={copeptin_cnt}/{len(sub)} | N-glyco={glyco_cnt}/{len(sub)}"
        )

    print("\n=== Non-canonical / Truncated / Divergent Leaves ===")
    for r in survey_rows:
        if r["architecture_class"] not in {
            "PREPRO_NONAPEPTIDE_NP_SHORT",
            "PREPRO_NONAPEPTIDE_NP_GLYCOCOPEPTIN",
            "PREPRO_NONAPEPTIDE_NP_CTAIL_UNGLYCO",
        }:
            print(
                f"  {r['an']} {r['accession']} ({r['organism']}, {r['subfamily']}, len={r['seq_len']}): "
                f"arch={r['architecture_class']} pep={r['nonapeptide_aln']} gkr={r['cleavage_amidation_motif']} "
                f"NP_Cys={r['np_cys_count']}/14 ({r['missing_np_cys']}) E78={r['salt_bridge_e78']}"
            )


if __name__ == "__main__":
    main()
