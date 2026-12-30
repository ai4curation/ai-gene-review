#!/usr/bin/env python3
"""Reproducible sequence, structure, and phylogenetic survey of PANTHER:PTHR13385 (ATG12).

Parses all 46 UniProtKB/Swiss-Prot entries in PTHR13385-entries.csv (from committed
*-uniprot.txt files and local .cache/uniprot_seq/*.txt) together with all 106 leaves,
208 nodes, and the family MSA in PANTHER19.0.sqlite. Computes all 1-based residue
coordinates, start-SEQ-end windows (asserting end - start + 1 == len(SEQ)), isoform
edits, C-terminal glycine states, and functional patch alignments programmatically,
and writes member_architectures.tsv.
"""

from __future__ import annotations

import csv
import re
import sqlite3
import zlib
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
FAM_DIR = REPO_ROOT / "interpro" / "panther" / "PTHR13385"
OUT_DIR = FAM_DIR / "PTHR13385-bioinformatics"
ENTRIES_CSV = FAM_DIR / "PTHR13385-entries.csv"
PANTHER_DB = REPO_ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
UNIPROT_CACHE = REPO_ROOT / ".cache" / "uniprot_seq"

COMMITTED_UNIPROT = {
    "O94817": REPO_ROOT / "genes" / "human" / "ATG12" / "ATG12-uniprot.txt",
    "Q9CQY1": REPO_ROOT / "genes" / "mouse" / "Atg12" / "Atg12-uniprot.txt",
    "Q9VTU1": REPO_ROOT / "genes" / "DROME" / "Atg12" / "Atg12-uniprot.txt",
    "Q10931": REPO_ROOT / "genes" / "worm" / "lgg-3" / "lgg-3-uniprot.txt",
    "P38316": REPO_ROOT / "genes" / "yeast" / "ATG12" / "ATG12-uniprot.txt",
    "Q9LVK3": REPO_ROOT / "genes" / "ARATH" / "ATG12B" / "ATG12B-uniprot.txt",
}

# Human O94817 (SV=1, 140 aa) anchor sites from Otomo et al. 2013 (PMID:23202584)
# and Rubinstein et al. 2011 (PMID:22152474)
ANCHOR_POSITIONS = [54, 62, 63, 72, 73, 103, 105, 108, 113, 122, 138, 139, 140]


def parse_uniprot_txt(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    sv = 1
    m_sv = re.search(r"^DT\s+.*sequence version (\d+)\.", text, re.M)
    if m_sv:
        sv = int(m_sv.group(1))
    seq_lines = []
    in_sq = False
    for line in text.splitlines():
        if line.startswith("SQ   "):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            seq_lines.append(re.sub(r"[\s0-9]+", "", line))
    seq = "".join(seq_lines)

    panther_sfs = re.findall(r"^DR\s+PANTHER;\s+(PTHR13385:SF\d+);", text, re.M)
    pdbs = re.findall(r"^DR\s+PDB;\s+([0-9A-Za-z]{4});\s+([^;]+);\s+([^;]+);\s+([^\n.]+)", text, re.M)
    crosslinks = re.findall(
        r"^FT\s+CROSSLNK\s+(\d+)\n((?:FT\s{19}.*\n)*)", text, re.M
    )
    vsps = re.findall(
        r"^FT\s+VAR_SEQ\s+(\S+)\n((?:FT\s{19}.*\n)*)", text, re.M
    )
    mutagens = re.findall(
        r"^FT\s+MUTAGEN\s+(\S+)\n((?:FT\s{19}.*\n)*)", text, re.M
    )
    return {
        "sv": sv,
        "seq": seq,
        "length": len(seq),
        "panther_sf_uniprot": ",".join(panther_sfs) if panther_sfs else "-",
        "pdbs": pdbs,
        "crosslinks": crosslinks,
        "vsps": vsps,
        "mutagens": mutagens,
        "raw": text,
    }


def load_uniprot_record(acc: str) -> dict:
    if acc in COMMITTED_UNIPROT and COMMITTED_UNIPROT[acc].exists():
        return parse_uniprot_txt(COMMITTED_UNIPROT[acc])
    txt_path = UNIPROT_CACHE / f"{acc}.txt"
    if txt_path.exists():
        return parse_uniprot_txt(txt_path)
    seq_path = UNIPROT_CACHE / f"{acc}.seq"
    sv_path = UNIPROT_CACHE / f"{acc}.sv"
    if seq_path.exists():
        seq = seq_path.read_text().strip()
        sv = int(sv_path.read_text().strip()) if sv_path.exists() else 1
        return {
            "sv": sv,
            "seq": seq,
            "length": len(seq),
            "panther_sf_uniprot": "-",
            "pdbs": [],
            "crosslinks": [],
            "vsps": [],
            "mutagens": [],
            "raw": "",
        }
    raise FileNotFoundError(f"Missing UniProt record for {acc}")


def parse_fasta(text: str) -> dict[str, str]:
    out: dict[str, list[str]] = {}
    cur = None
    for line in text.splitlines():
        if line.startswith(">"):
            cur = line[1:].strip()
            out[cur] = []
        elif cur is not None:
            out[cur].append(line.strip())
    return {k: "".join(v) for k, v in out.items()}


def format_window(seq: str, center_1based: int, half: int = 3) -> str:
    start = max(1, center_1based - half)
    end = min(len(seq), center_1based + half)
    sub = seq[start - 1 : end]
    assert end - start + 1 == len(sub), f"Window mismatch: {start}..{end} vs {len(sub)}"
    assert seq[center_1based - 1] == sub[center_1based - start]
    return f"{start}-{sub}-{end}"


def format_span(seq: str, start: int, end: int) -> str:
    sub = seq[start - 1 : end]
    assert end - start + 1 == len(sub), f"Span mismatch: {start}..{end} vs {len(sub)}"
    return f"{start}-{sub}-{end}"


def parse_nhx_tree(nhx: str):
    """Minimal NHX parser returning parent->children, node metadata, and descendant leaves."""
    pos = 0
    n = len(nhx)

    def parse_node():
        nonlocal pos
        children = []
        if pos < n and nhx[pos] == "(":
            pos += 1
            while True:
                children.append(parse_node())
                if pos < n and nhx[pos] == ",":
                    pos += 1
                elif pos < n and nhx[pos] == ")":
                    pos += 1
                    break
        label_chars = []
        while pos < n and nhx[pos] not in ":,)[;":
            label_chars.append(nhx[pos])
            pos += 1
        label = "".join(label_chars)
        if pos < n and nhx[pos] == ":":
            pos += 1
            while pos < n and nhx[pos] not in ",)[;":
                pos += 1
        nhx_meta = {}
        if pos < n and nhx[pos : pos + 5] == "[&&NH":
            end_br = nhx.index("]", pos)
            inner = nhx[pos + 6 : end_br]  # skip [&&NHX:
            if inner.startswith(":"):
                inner = inner[1:]
            for part in inner.split(":"):
                if "=" in part:
                    k, v = part.split("=", 1)
                    nhx_meta[k] = v
            pos = end_br + 1
        return {"label": label, "children": children, "meta": nhx_meta}

    root = parse_node()
    return root


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Load PANTHER19.0 SQLite tree, MSA, and leaf sequences
    conn = sqlite3.connect(PANTHER_DB)
    _, tree_z, msa_z, seq_z = conn.execute(
        "SELECT * FROM family WHERE family = 'PTHR13385'"
    ).fetchone()
    tree_str = zlib.decompress(tree_z).decode("utf-8")
    msa_raw = parse_fasta(zlib.decompress(msa_z).decode("utf-8"))
    seq_raw = parse_fasta(zlib.decompress(seq_z).decode("utf-8"))

    an_to_ptn = {}
    an_to_sf = {}
    for ptn, an, sf in conn.execute(
        "SELECT ptn, an, subfamily FROM node WHERE family = 'PTHR13385'"
    ):
        an_to_ptn[an] = ptn
        an_to_sf[an] = sf

    acc_to_an = {}
    an_to_acc = {}
    for acc, an in conn.execute(
        "SELECT accession, an FROM leaf WHERE family = 'PTHR13385'"
    ):
        acc_to_an[acc] = an
        an_to_acc[an] = acc

    # Parse full sequences from PANTHER19.0 seq_z keyed by UniProtKB accession
    panther_leaf_seqs: dict[str, tuple[str, str]] = {}
    for hdr, s in seq_raw.items():
        m = re.search(r"UniProtKB=([A-Za-z0-9_]+)", hdr)
        org = hdr.split("|")[0]
        if m:
            panther_leaf_seqs[m.group(1)] = (org, s)

    # Map MSA columns using full leaf sequence: PANTHER MSA omits unaligned N/C/loop insertions
    # Wait: in PANTHER .msa format, uppercase letters match exact residues of the leaf sequence
    # in order, while lowercase or omitted segments? Let's align uppercase MSA letters to full seq!
    def map_msa_to_seq(an: str, full_seq: str) -> dict[int, int]:
        """Map 0-based MSA column index -> 1-based residue index in full_seq."""
        aln = msa_raw[an]
        # Find each uppercase residue in full_seq in order; verify exact subsequence!
        # Note: PANTHER HMM-aligned MSA contains only match-state columns (all uppercase A-Z or '-').
        # Because unaligned insertions between HMM match states are omitted from PANTHER's .msa string,
        # we align the match-state string to full_seq by dynamic programming (exact character match,
        # zero mismatches allowed, gaps allowed only as insertions in full_seq!).
        msa_letters = [(col_idx, ch) for col_idx, ch in enumerate(aln) if ch != "-"]
        # Verify whether msa_letters is a subsequence of full_seq; use DP to maximize contiguous runs!
        m_len = len(msa_letters)
        s_len = len(full_seq)
        # DP for longest/contiguous alignment of msa_letters into full_seq
        INF = -10**9
        dp = [[INF] * (s_len + 1) for _ in range(m_len + 1)]
        bt = [[0] * (s_len + 1) for _ in range(m_len + 1)]
        for j in range(s_len + 1):
            dp[0][j] = 0
        for i in range(1, m_len + 1):
            _, ch = msa_letters[i - 1]
            best_prev = dp[i - 1][0] - 2  # gap start penalty if j jumps
            best_j = 0
            for j in range(1, s_len + 1):
                if full_seq[j - 1] == ch:
                    # Either contiguous from (i-1, j-1) (bonus +5) or after insertion jump from best_prev
                    cand_contig = dp[i - 1][j - 1] + 5 if dp[i - 1][j - 1] > INF // 2 else INF
                    cand_jump = best_prev + 1
                    if cand_contig >= cand_jump:
                        dp[i][j] = cand_contig
                        bt[i][j] = j - 1
                    else:
                        dp[i][j] = cand_jump
                        bt[i][j] = best_j
                if dp[i - 1][j] - 2 > best_prev:
                    best_prev = dp[i - 1][j] - 2
                    best_j = j
        # Backtrack from best j at row m_len
        end_j = max(range(1, s_len + 1), key=lambda j: dp[m_len][j])
        if dp[m_len][end_j] < 0:
            return {}
        col_to_pos = {}
        cur_j = end_j
        for i in range(m_len, 0, -1):
            col_idx, ch = msa_letters[i - 1]
            assert full_seq[cur_j - 1] == ch, f"Mismatch for {an} at {cur_j}"
            col_to_pos[col_idx] = cur_j
            cur_j = bt[i][cur_j]
        return col_to_pos

    human_an = acc_to_an["O94817"]
    human_rec = load_uniprot_record("O94817")
    human_seq = human_rec["seq"]
    human_col_to_pos = map_msa_to_seq(human_an, human_seq)
    human_pos_to_col = {pos: col for col, pos in human_col_to_pos.items()}

    print("=== HUMAN O94817 ANCHOR VERIFICATION ===")
    print(f"O94817: length={len(human_seq)}, SV={human_rec['sv']}, AN={human_an}, PANTHER19_SF={an_to_sf.get(human_an)}, UniProt_SF={human_rec['panther_sf_uniprot']}")
    for p in ANCHOR_POSITIONS:
        aa = human_seq[p - 1]
        col = human_pos_to_col.get(p)
        win = format_window(human_seq, p, 3)
        print(f"  Pos {p:3d}: {aa} | window={win} | MSA_col={col}")

    # Verify human O94817-4 isoform 2 programmatically from VSP_018104 and VSP_018105 in FT
    print("\n=== HUMAN O94817 SPLICE ISOFORM VERIFICATION ===")
    iso2_edits = []
    for loc, note in human_rec["vsps"]:
        clean_note = " ".join(line.strip().removeprefix("FT").strip() for line in note.strip().splitlines())
        print(f"  VAR_SEQ {loc}: {clean_note}")
        m_range = re.match(r"^(\d+)\.\.(\d+)$", loc)
        assert m_range, f"Unexpected VAR_SEQ range {loc}"
        s_pos, e_pos = int(m_range.group(1)), int(m_range.group(2))
        if "Missing (in isoform 2)" in clean_note:
            iso2_edits.append((s_pos, e_pos, ""))
        else:
            m_sub = re.search(r'note="([A-Z]+)\s*->\s*([A-Z]+)\s*\(in isoform 2\)"', clean_note)
            assert m_sub, f"Could not parse substitution from {clean_note}"
            orig_sub, repl_sub = m_sub.group(1), m_sub.group(2)
            assert human_seq[s_pos - 1 : e_pos] == orig_sub, (
                f"VSP mismatch at {s_pos}..{e_pos}: {human_seq[s_pos-1:e_pos]} != {orig_sub}"
            )
            iso2_edits.append((s_pos, e_pos, repl_sub))
    iso2_chars = list(human_seq)
    for s_pos, e_pos, repl_sub in sorted(iso2_edits, reverse=True):
        iso2_chars[s_pos - 1 : e_pos] = list(repl_sub)
    iso2_seq = "".join(iso2_chars)
    print(f"  Computed O94817-4 (isoform 2) length = {len(iso2_seq)} aa: 1-{iso2_seq}-{len(iso2_seq)}")
    print(f"  Canonical 1-55 retained prefix: {format_span(human_seq, 1, 55)}")
    print(f"  Canonical 56-74 replaced segment: {format_span(human_seq, 56, 74)}")
    print(f"  Canonical 75-140 missing segment: {format_span(human_seq, 75, 85)} ... {format_span(human_seq, 134, 140)}")
    # Check human disordered N-terminal region (REGION 1..50) and UBL core (52..140 in PDB 4GDK/4NAW)
    print(f"  Human N-terminal disordered region 1-50: {format_span(human_seq, 1, 50)}")
    print(f"  Human UBL core 52-140: {format_span(human_seq, 52, 60)} ... {format_span(human_seq, 134, 140)}")

    # 2. Parse NHX tree & summarize clades and C-terminal Gly status across all 106 tree leaves
    root = parse_nhx_tree(tree_str)

    def annotate_tree(node, parent_sf=None):
        nid = node["meta"].get("ID") or node["label"]
        ptn = an_to_ptn.get(nid, "-")
        sf = an_to_sf.get(nid) or parent_sf or "-"
        node["an"] = nid
        node["ptn"] = ptn
        node["sf"] = sf
        if not node["children"]:
            acc = an_to_acc.get(nid, "-")
            org, lseq = panther_leaf_seqs.get(acc, ("?", ""))
            node["leaves"] = [(nid, acc, org, sf, lseq)]
        else:
            leaves = []
            for ch in node["children"]:
                annotate_tree(ch, sf)
                leaves.extend(ch["leaves"])
            node["leaves"] = leaves

    annotate_tree(root)

    print("\n=== PANTHER 19.0 TREE MAJOR CLADES & NON-G-TERMINAL LEAVES ===")
    non_g_leaves = []
    for an_id, acc, org, sf, lseq in root["leaves"]:
        cterm5 = lseq[-5:] if len(lseq) >= 5 else lseq
        col_g140 = human_pos_to_col[140]
        msa_ch = msa_raw[an_id][col_g140]
        if not lseq.endswith("G") or msa_ch != "G":
            non_g_leaves.append((an_id, acc, org, sf, len(lseq), msa_ch, cterm5))
    print(f"Total tree leaves: {len(root['leaves'])}; leaves NOT ending in G or lacking MSA G140: {len(non_g_leaves)}")
    for item in non_g_leaves:
        print("  NON-CANONICAL LEAF:", item)

    # Print internal nodes of interest (depth <= 4, plus ancestors of target genes and non-G clades)
    target_accs = {"O94817", "Q9CQY1", "Q9VTU1", "Q10931", "P38316", "Q9LVK3", "Q8S924", "A0A7J6KF92", "Q54RJ2"}

    def walk_nodes(node, depth=0):
        leaves = node["leaves"]
        accs = {x[1] for x in leaves}
        g_end = sum(1 for x in leaves if x[4].endswith("G"))
        taxon = node["meta"].get("S", "-")
        ev = node["meta"].get("Ev", "-")
        if node["children"] and (
            depth <= 4
            or taxon in (
                "Opisthokonts", "Metazoa", "Bilateria", "Ecdysozoa", "Deuterostomia",
                "Euteleostomi", "Mammalia", "Euarchontoglires", "Fungi", "Ascomycota",
                "Saccharomycetales", "Saccharomycetaceae", "Viridiplantae", "Mesangiospermae",
                "Brassicaceae", "Alveolata", "Apicomplexa", "Coccidia", "Basidiomycota",
            )
            or an_to_sf.get(node["an"]) is not None
        ):
            hits = sorted(accs & target_accs)
            print(
                f"{'  '*min(depth,6)}{node['ptn']} ({node['an']}) depth={depth} ev={ev} taxon={taxon} "
                f"sf_assign={an_to_sf.get(node['an'])} leaves={len(leaves)} endG={g_end}/{len(leaves)} targets={hits}"
            )
        for ch in node["children"]:
            walk_nodes(ch, depth + 1)

    walk_nodes(root)

    # 3. Survey all 46 entries in PTHR13385-entries.csv
    entries = list(csv.DictReader(ENTRIES_CSV.open(encoding="utf-8")))
    print(f"\n=== SURVEY OF ALL {len(entries)} PTHR13385-entries.csv MEMBERS ===")

    tsv_rows = []
    for row in entries:
        acc = row["id"]
        rec = load_uniprot_record(acc)
        seq = rec["seq"]
        an = acc_to_an.get(acc, "-")
        in_tree = an != "-"
        p19_sf = "-"
        if in_tree:
            # Find leaf's inherited sf in tree
            for lan, lacc, _, lsf, _ in root["leaves"]:
                if lacc == acc:
                    p19_sf = lsf
                    break
            col_map = map_msa_to_seq(an, seq)
        else:
            col_map = {}

        def mapped_site(anchor_pos: int) -> str:
            col = human_pos_to_col.get(anchor_pos)
            if col is None or not in_tree:
                return "-"
            ch = msa_raw[an][col]
            if ch == "-":
                return "gap"
            pos = col_map.get(col)
            return f"{ch}{pos}" if pos else f"{ch}?"

        cterm6 = f"{len(seq)-5}-{seq[-6:]}-{len(seq)}" if len(seq) >= 6 else seq
        ends_in_g = seq.endswith("G")
        tsv_rows.append({
            "accession": acc,
            "gene_symbol": row["gene"],
            "name": row["name"],
            "taxid": row["source_tax_id"],
            "organism": row["source_tax_name"],
            "entries_subfamily": row["subfamily"],
            "uniprot_dr_subfamily": rec["panther_sf_uniprot"],
            "panther19_tree_subfamily": p19_sf,
            "in_panther19_tree": str(in_tree),
            "panther19_leaf_an": an,
            "length": rec["length"],
            "sequence_version": rec["sv"],
            "ends_in_gly": str(ends_in_g),
            "cterm_hexapeptide": cterm6,
            "eq_K54": mapped_site(54),
            "eq_V62": mapped_site(62),
            "eq_G63": mapped_site(63),
            "eq_K72": mapped_site(72),
            "eq_W73": mapped_site(73),
            "eq_F108": mapped_site(108),
            "eq_D113": mapped_site(113),
            "eq_C122": mapped_site(122),
            "eq_A138": mapped_site(138),
            "eq_W139": mapped_site(139),
            "eq_G140": mapped_site(140),
            "pdb_ids": ";".join(p[0] for p in rec["pdbs"]) if rec["pdbs"] else "-",
        })

    out_tsv = OUT_DIR / "member_architectures.tsv"
    with out_tsv.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(tsv_rows[0].keys()), delimiter="\t")
        writer.writeheader()
        writer.writerows(tsv_rows)
    print(f"Wrote {len(tsv_rows)} rows to {out_tsv.relative_to(REPO_ROOT)}")

    print("\n=== DETAILED TARGET & KEY MEMBER TABLE ===")
    focus_accs = [
        "O94817", "Q9CQY1", "Q9VTU1", "Q10931", "P38316", "Q9LVK3",
        "Q8S924", "A2YAG8", "Q69NP0", "Q54RJ2", "O42651", "P0CM28", "P0CM29", "A0A7J6KF92",
    ]
    by_acc = {r["accession"]: r for r in tsv_rows}
    for acc in focus_accs:
        if acc not in by_acc:
            continue
        r = by_acc[acc]
        rec = load_uniprot_record(acc)
        seq = rec["seq"]
        print(
            f"{acc} ({r['gene_symbol']}, {r['organism']}): len={r['length']} SV={r['sequence_version']} "
            f"entries_SF={r['entries_subfamily']} up_SF={r['uniprot_dr_subfamily']} tree_SF={r['panther19_tree_subfamily']} "
            f"in_tree={r['in_panther19_tree']} cterm={r['cterm_hexapeptide']} | "
            f"K54={r['eq_K54']} V62={r['eq_V62']} G63={r['eq_G63']} K72={r['eq_K72']} W73={r['eq_W73']} "
            f"F108={r['eq_F108']} D113={r['eq_D113']} C122={r['eq_C122']} A138={r['eq_A138']} W139={r['eq_W139']} G140={r['eq_G140']} "
            f"PDB={r['pdb_ids']}"
        )
        # Also print verified 7-mer windows for each mapped site on the 6 target genes!
        if acc in COMMITTED_UNIPROT:
            wins = []
            for k in ["eq_K54", "eq_G63", "eq_K72", "eq_W73", "eq_F108", "eq_D113", "eq_C122", "eq_W139", "eq_G140"]:
                val = r[k]
                if val not in ("-", "gap") and not val.endswith("?"):
                    pos = int(val[1:])
                    wins.append(f"{k}={val}({format_window(seq, pos, 3)})")
            print("    windows:", ", ".join(wins))

    print("\n=== ALL NON-GLY-ENDING MEMBERS IN PTHR13385-entries.csv ===")
    for r in tsv_rows:
        if r["ends_in_gly"] != "True":
            rec = load_uniprot_record(r["accession"])
            seq = rec["seq"]
            print(f"  {r['accession']} ({r['gene_symbol']}, {r['organism']}): len={r['length']} cterm={r['cterm_hexapeptide']} eq_G140={r['eq_G140']} seq_tail={len(seq)-19}-{seq[-20:]}-{len(seq)}")

    print("\n=== AGGREGATE SUMMARY STATISTICS (46 SWISS-PROT ENTRIES & 106 TREE LEAVES) ===")
    from collections import Counter
    sf_counts = Counter(r["entries_subfamily"] for r in tsv_rows)
    lengths = sorted(int(r["length"]) for r in tsv_rows)
    in_tree_rows = [r for r in tsv_rows if r["in_panther19_tree"] == "True"]
    out_tree_rows = [r for r in tsv_rows if r["in_panther19_tree"] != "True"]
    print(f"  Swiss-Prot entries total: {len(tsv_rows)} | ends_in_gly: {sum(r['ends_in_gly']=='True' for r in tsv_rows)}/{len(tsv_rows)}")
    print(f"  Subfamily counts in entries.csv: {dict(sorted(sf_counts.items()))}")
    print(f"  Lengths: min={lengths[0]} aa, median_low={lengths[len(lengths)//2 - 1]} aa, median_high={lengths[len(lengths)//2]} aa, max={lengths[-1]} aa")
    print(f"  In PANTHER19.0 tree: {len(in_tree_rows)}/{len(tsv_rows)}; Out-of-tree Swiss-Prot entries ({len(out_tree_rows)}): {[r['accession'] for r in out_tree_rows]}")
    for site_col in ["eq_K54", "eq_G63", "eq_K72", "eq_W73", "eq_F108", "eq_D113", "eq_C122", "eq_A138", "eq_W139", "eq_G140"]:
        aa_counts = Counter(r[site_col][0] if r[site_col] not in ("-", "gap") else r[site_col] for r in in_tree_rows)
        print(f"  In-tree Swiss-Prot ({len(in_tree_rows)}) {site_col}: {dict(sorted(aa_counts.items()))}")
    for pos in [54, 63, 72, 73, 108, 113, 122, 138, 139, 140]:
        col = human_pos_to_col[pos]
        tree_aas = Counter(msa_raw[an_id][col] for an_id, _, _, _, _ in root["leaves"])
        print(f"  All 106 tree leaves MSA_col={col} (O94817 pos {pos}): {dict(sorted(tree_aas.items()))}")
    # Also check all 5 PANTHER19.0 tree subfamilies and their leaf accessions
    tree_sf_leaves: dict[str, list[str]] = {}
    for an_id, acc, org, sf, lseq in root["leaves"]:
        tree_sf_leaves.setdefault(sf, []).append(f"{acc}({org},{len(lseq)}aa,end={lseq[-1]})")
    for sf, lst in sorted(tree_sf_leaves.items()):
        print(f"  Tree {sf}: {len(lst)} leaves -> {lst if len(lst) <= 6 else lst[:6] + ['...']}")


if __name__ == "__main__":
    main()
