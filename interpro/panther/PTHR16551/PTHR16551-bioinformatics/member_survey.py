#!/usr/bin/env python3
"""Reproducible sequence, Inhibitor Cystine Knot (ICK), pharmacophore, and N-terminal divergence survey of PANTHER PTHR16551.

Dynamically discovers all PTHR16551 members from:
1. `interpro/panther/PTHR16551/PTHR16551-entries.csv` (InterPro/Swiss-Prot index),
2. `.cache/panther/panther-members-19.0.tsv` (when present), and
3. `.cache/panther_trees/19.0/PTHR16551.json.gz` or live PANTHER 19.0 `treeinfo` API fallback,
with zero hardcoded accession tables. Parses local `genes/*/*/*-uniprot.txt` records first,
caches remaining UniProtKB `.txt` entries under `.cache/uniprot_txt/` (and `.seq`/`.sv` under
`.cache/uniprot_seq/`), and writes `member_architectures.tsv`.
"""

from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import csv
import gzip
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]
FAMILY_ID = "PTHR16551"
TREEINFO_URL = f"https://pantherdb.org/services/oai/pantherdb/treeinfo?family={FAMILY_ID}"

# Canonical C-terminal ICK positions on human AGRP (O00253, 132 aa, SV 1):
# 10 cysteines forming 5 disulfide bridges (87-102, 94-108, 101-119, 105-129, 110-117)
# and the active-loop melanocortin-receptor-binding tripeptide R111-F112-F113.
O00253_ICK_CYSTEINES = (87, 94, 101, 102, 105, 108, 110, 117, 119, 129)
O00253_PHARMACOPHORE = (111, 112, 113)
O00253_PCSK1_MOTIF = (79, 80, 81, 82)

# Exact 10-cysteine Agouti/AGRP Inhibitor Cystine Knot (ICK) regular expression
# capturing all 10 conserved cysteines and the variable spacers (notably CysII-CysIII
# 5-6 aa and CysIX-CysX 5-12 aa).
ICK_10CYS_RE = re.compile(
    r"(C)([A-Z]{4,8})(C)([A-Z]{4,8})(C)(C)([A-Z]{2})(C)([A-Z]{2})(C)([A-Z])(C)([A-Z]{6})(C)([A-Z])(C)([A-Z]{5,12})(C)"
)


def _walk_treeinfo_leaves(node: dict) -> dict[str, str]:
    """Extract {uniprot_acc: subfamily_id} from a raw PANTHER treeinfo node tree."""
    out: dict[str, str] = {}
    children = node.get("children", {}).get("annotation_node", [])
    if isinstance(children, dict):
        children = [children]
    if not children:
        acc = ""
        for tok in str(node.get("node_name", "")).split("|"):
            if tok.startswith("UniProtKB="):
                acc = tok.split("=", 1)[1].strip()
        sf = str(node.get("prop_sf_id", "") or node.get("sf_id", "")).strip()
        if acc and sf.startswith(FAMILY_ID):
            out[acc] = sf
        return out
    for child in children:
        out.update(_walk_treeinfo_leaves(child))
    return out


def discover_members() -> tuple[dict[str, str], set[str]]:
    """Return ({accession: subfamily}, tree_leaf_accessions) dynamically."""
    members: dict[str, str] = {}
    tree_leaves: set[str] = set()

    # 1. PANTHER 19.0 compact tree cache or live treeinfo API
    compact_tree_path = ROOT / ".cache" / "panther_trees" / "19.0" / f"{FAMILY_ID}.json.gz"
    if compact_tree_path.exists():
        tree_data = json.load(gzip.open(compact_tree_path, "rt", encoding="utf-8"))
        for leaf in (tree_data.get("leaves") or {}).values():
            acc = leaf.get("uniprot", "")
            sf = leaf.get("subfamily", "")
            if acc:
                tree_leaves.add(acc)
                if sf:
                    members[acc] = sf
    else:
        req = urllib.request.Request(TREEINFO_URL, headers={"User-Agent": "ai-gene-review/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        root_node = payload["search"]["tree_topology"]["annotation_node"]
        leaf_map = _walk_treeinfo_leaves(root_node)
        tree_leaves.update(leaf_map)
        members.update(leaf_map)

    # 2. Optional repo-wide PANTHER 19.0 member index
    panther_tsv = ROOT / ".cache" / "panther" / "panther-members-19.0.tsv"
    if panther_tsv.exists():
        with open(panther_tsv, encoding="utf-8") as fh:
            for line in fh:
                if FAMILY_ID in line:
                    parts = line.rstrip("\n").split("\t")
                    if len(parts) >= 2 and parts[1].startswith(FAMILY_ID):
                        members[parts[0]] = parts[1]

    # 3. Committed InterPro/Swiss-Prot family entries CSV
    entries_csv = FAMILY_DIR / f"{FAMILY_ID}-entries.csv"
    if entries_csv.exists():
        with open(entries_csv, encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                acc = (row.get("id") or "").strip()
                sf = (row.get("subfamily") or "").strip()
                if acc and sf:
                    members[acc] = sf

    return members, tree_leaves


def index_local_uniprot_files() -> dict[str, Path]:
    """Scan local `genes/*/*/*-uniprot.txt` files dynamically by primary accession."""
    local_map: dict[str, Path] = {}
    for path in sorted((ROOT / "genes").glob("*/*/*-uniprot.txt")):
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("AC   "):
                primary = line[5:].split(";")[0].strip()
                if primary:
                    local_map[primary] = path
                break
    return local_map


def fetch_uniprot_txt(acc: str, local_map: dict[str, Path]) -> str:
    """Read UniProt flatfile from `genes/`, `.cache/uniprot_txt/`, or UniProt REST."""
    if acc in local_map:
        txt = local_map[acc].read_text(encoding="utf-8")
    else:
        txt_cache = ROOT / ".cache" / "uniprot_txt"
        txt_cache.mkdir(parents=True, exist_ok=True)
        cached_file = txt_cache / f"{acc}.txt"
        if cached_file.exists():
            txt = cached_file.read_text(encoding="utf-8")
        else:
            url = f"https://rest.uniprot.org/uniprotkb/{acc}.txt"
            req = urllib.request.Request(url, headers={"User-Agent": "ai-gene-review/1.0"})
            try:
                with urllib.request.urlopen(req, timeout=25) as resp:
                    txt = resp.read().decode("utf-8")
            except urllib.error.HTTPError as exc:
                if exc.code in (400, 404, 410):
                    txt = ""
                else:
                    raise
            cached_file.write_text(txt, encoding="utf-8")

    # Populate `.cache/uniprot_seq/` for offline `family_residue_validator` runs
    if txt and "SQ   " in txt:
        parsed = parse_entry(acc, txt)
        seq = str(parsed["seq"])
        sv = int(parsed["sv"])
        if seq:
            seq_cache = ROOT / ".cache" / "uniprot_seq"
            seq_cache.mkdir(parents=True, exist_ok=True)
            (seq_cache / f"{acc}.seq").write_text(seq, encoding="utf-8")
            (seq_cache / f"{acc}.sv").write_text(str(sv), encoding="utf-8")
    return txt


def parse_entry(expected_acc: str, txt: str) -> dict[str, object]:
    """Parse a UniProtKB `.txt` entry into structured sequence and feature metadata."""
    if not txt or "SQ   " not in txt:
        return {
            "accession": expected_acc,
            "status": "inactive",
            "sv": 0,
            "length": 0,
            "gene": "-",
            "organism": "-",
            "ft_signal": "none",
            "secreted_length": 0,
            "ft_processing": "none",
            "interpro_domains": "none",
            "seq": "",
        }

    lines = txt.splitlines()
    reviewed = False
    sv = 1
    gene = ""
    organism = ""
    interpro: list[str] = []
    signals: list[str] = []
    processing: list[str] = []
    seq_parts: list[str] = []
    in_seq = False

    for line in lines:
        if line.startswith("ID   "):
            reviewed = "Reviewed;" in line
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version\s+(\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   ") and not gene:
            for key in ("Name=", "ORFNames=", "OrderedLocusNames="):
                if key in line:
                    gene = line.split(key, 1)[1].split(";")[0].split("{")[0].strip()
                    break
        elif line.startswith("OS   ") and not organism:
            organism = line[5:].rstrip(".").split(" (")[0].strip()
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip().rstrip(".") for p in line[5:].split(";")]
            if len(parts) >= 2:
                interpro.append(parts[1])
        elif line.startswith("FT   SIGNAL"):
            signals.append(line.split()[2])
        elif line.startswith("FT   PROPEP"):
            processing.append(f"PROPEP:{line.split()[2]}")
        elif line.startswith("FT   CHAIN"):
            processing.append(f"CHAIN:{line.split()[2]}")
        elif line.startswith("SQ   "):
            in_seq = True
        elif line.startswith("//"):
            in_seq = False
        elif in_seq:
            seq_parts.append(re.sub(r"\s+", "", line))

    seq = "".join(seq_parts)
    sig_end = 0
    if signals:
        m_sig = re.match(r"\d+\.\.(\d+)", signals[0])
        if m_sig:
            sig_end = int(m_sig.group(1))

    return {
        "accession": expected_acc,
        "status": "reviewed" if reviewed else "unreviewed",
        "sv": sv,
        "length": len(seq),
        "gene": gene or "-",
        "organism": organism or "-",
        "ft_signal": ";".join(signals) if signals else "none",
        "secreted_length": (len(seq) - sig_end) if sig_end else len(seq),
        "ft_processing": ";".join(processing) if processing else "none",
        "interpro_domains": ";".join(interpro) if interpro else "none",
        "seq": seq,
    }


def analyze_ick_and_nterm(seq: str, ft_signal: str, ref_seq: str) -> dict[str, object]:
    """Identify the 10-Cys ICK fold, active-loop pharmacophore, PCSK1 cleavage site, and N-term features."""
    if not seq:
        return {
            "ick_cys_count": 0,
            "ick_span": "none",
            "cys2_cys3_spacer": 0,
            "cys9_cys10_spacer": 0,
            "pharmacophore_loop": "inactive",
            "pcsk1_site_79_82": "inactive",
            "nterm_kr_frac": "0.00",
            "nterm_pro_count": 0,
        }

    # Global semi-local alignment to human AGRP O00253[75..132] for PCSK1 site & fallback
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5
    aligner.mode = "global"
    aligner.target_left_open_gap_score = 0.0
    aligner.target_left_extend_gap_score = 0.0
    aligner.target_right_open_gap_score = 0.0
    aligner.target_right_extend_gap_score = 0.0
    aligner.query_right_open_gap_score = 0.0
    aligner.query_right_extend_gap_score = 0.0

    ref_cterm = ref_seq[74:132]
    t_start_idx = max(0, len(seq) - 85)
    target_cterm = seq[t_start_idx:]
    aln = aligner.align(target_cterm, ref_cterm)[0]

    q_to_t: dict[int, int] = {}
    t_blocks, q_blocks = aln.aligned
    for (ts, te), (qs, qe) in zip(t_blocks, q_blocks):
        for k in range(qe - qs):
            q_to_t[75 + qs + k] = t_start_idx + ts + k + 1

    # Exact 10-cysteine ICK structural match when intact, else alignment fallback
    m_ick = ICK_10CYS_RE.search(seq)
    if m_ick:
        cys_groups = (1, 3, 5, 6, 8, 10, 12, 14, 16, 18)
        cys_positions = [m_ick.start(g) + 1 for g in cys_groups]
        ick_span = f"{cys_positions[0]}..{cys_positions[-1]}"
        cys2_cys3_spacer = len(m_ick.group(4))
        cys9_cys10_spacer = len(m_ick.group(17))
        # Active loop begins immediately after Cys VII (group 12)
        p_start = m_ick.start(13)  # 0-based index of first active-loop residue
        pharm_tokens = [f"{seq[p_start + i]}{p_start + i + 1}" for i in range(3)]
        pharm_letters = [seq[p_start + i] for i in range(3)]
    else:
        cys_positions = [
            q_to_t[rc] for rc in O00253_ICK_CYSTEINES if rc in q_to_t and seq[q_to_t[rc] - 1] == "C"
        ]
        ick_span = f"{cys_positions[0]}..{cys_positions[-1]}" if cys_positions else "partial"
        cys2_cys3_spacer = -1
        cys9_cys10_spacer = -1
        pharm_tokens = []
        pharm_letters = []
        for rp in O00253_PHARMACOPHORE:
            tp = q_to_t.get(rp)
            if tp is not None:
                pharm_tokens.append(f"{seq[tp - 1]}{tp}")
                pharm_letters.append(seq[tp - 1])
            else:
                pharm_tokens.append("-")
                pharm_letters.append("-")

    pcsk1_letters: list[str] = []
    pcsk1_positions: list[int] = []
    for ref_kpos in O00253_PCSK1_MOTIF:
        tpos = q_to_t.get(ref_kpos)
        if tpos is not None:
            pcsk1_letters.append(seq[tpos - 1])
            pcsk1_positions.append(tpos)
        else:
            pcsk1_letters.append("-")
    pcsk1_str = "".join(pcsk1_letters)
    if pcsk1_positions:
        pcsk1_str = f"{pcsk1_str}:{pcsk1_positions[0]}..{pcsk1_positions[-1]}"

    first_cys = cys_positions[0] if cys_positions else max(1, len(seq) - 45)
    sig_end = 20
    m_sig = re.match(r"\d+\.\.(\d+)", ft_signal)
    if m_sig:
        sig_end = int(m_sig.group(1))
    nterm_seg = seq[sig_end : max(sig_end, first_cys - 1)]
    kr_frac = (
        sum(1 for ch in nterm_seg if ch in ("K", "R")) / len(nterm_seg)
        if nterm_seg
        else 0.0
    )
    pro_count = nterm_seg.count("P")

    return {
        "ick_cys_count": len(cys_positions),
        "ick_span": ick_span,
        "cys2_cys3_spacer": cys2_cys3_spacer,
        "cys9_cys10_spacer": cys9_cys10_spacer,
        "pharmacophore_loop": f"{'/'.join(pharm_tokens)} ({''.join(pharm_letters)})",
        "pcsk1_site_79_82": pcsk1_str,
        "nterm_kr_frac": f"{kr_frac:.2f}",
        "nterm_pro_count": pro_count,
    }


def main() -> None:
    members, tree_leaves = discover_members()
    local_map = index_local_uniprot_files()
    sorted_accs = sorted(members)

    with ThreadPoolExecutor(max_workers=8) as pool:
        txts = dict(zip(sorted_accs, pool.map(lambda a: fetch_uniprot_txt(a, local_map), sorted_accs)))

    ref_entry = parse_entry("O00253", txts["O00253"])
    ref_seq = str(ref_entry["seq"])

    fieldnames = [
        "accession",
        "status",
        "sv",
        "length",
        "in_tree",
        "subfamily",
        "gene",
        "organism",
        "ft_signal",
        "secreted_length",
        "ft_processing",
        "interpro_domains",
        "ick_cys_count",
        "ick_span",
        "cys2_cys3_spacer",
        "cys9_cys10_spacer",
        "pharmacophore_loop",
        "pcsk1_site_79_82",
        "nterm_kr_frac",
        "nterm_pro_count",
    ]

    rows: list[dict[str, object]] = []
    for acc in sorted_accs:
        rec = parse_entry(acc, txts[acc])
        feats = analyze_ick_and_nterm(str(rec["seq"]), str(rec["ft_signal"]), ref_seq)
        rows.append(
            {
                "accession": acc,
                "status": rec["status"],
                "sv": rec["sv"],
                "length": rec["length"],
                "in_tree": acc in tree_leaves,
                "subfamily": members[acc],
                "gene": rec["gene"],
                "organism": rec["organism"],
                "ft_signal": rec["ft_signal"],
                "secreted_length": rec["secreted_length"],
                "ft_processing": rec["ft_processing"],
                "interpro_domains": rec["interpro_domains"],
                "ick_cys_count": feats["ick_cys_count"],
                "ick_span": feats["ick_span"],
                "cys2_cys3_spacer": feats["cys2_cys3_spacer"],
                "cys9_cys10_spacer": feats["cys9_cys10_spacer"],
                "pharmacophore_loop": feats["pharmacophore_loop"],
                "pcsk1_site_79_82": feats["pcsk1_site_79_82"],
                "nterm_kr_frac": feats["nterm_kr_frac"],
                "nterm_pro_count": feats["nterm_pro_count"],
            }
        )

    out_tsv = HERE / "member_architectures.tsv"
    with open(out_tsv, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"Wrote {len(rows)} rows to {out_tsv.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
