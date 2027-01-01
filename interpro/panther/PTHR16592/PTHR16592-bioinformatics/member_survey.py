#!/usr/bin/env python3
"""Reproducible non-circular sequence, transmembrane topology, endoproteolytic cleavage,
MACPF/EGF/FnIII/annexin-like ectodomain, and inositol-polyphosphate pocket survey of PANTHER PTHR16592.

Design invariants:
1. Dynamic member discovery (zero hardcoded accession dictionaries) from:
   - `.cache/panther_release/PANTHER19.0.sqlite` (or PANTHER 19.0 `treeinfo` API fallback),
   - `.cache/panther/panther-members-19.0.tsv` (when present),
   - `interpro/panther/PTHR16592/PTHR16592-entries.csv`, and
   - UniProtKB reference-proteome query for unplaced Danio rerio `astn2` orthologs.
2. Strictly non-circular alignments: human ASTN2 (`UniProtKB:O75129`, SV=2, 1339 aa) and
   human ASTN1 (`UniProtKB:O14525`, SV=3, 1302 aa), plus each O75129 structural module,
   are aligned unconditionally against the full length (`1..len(seq)`) of every member
   regardless of InterPro domain flags, recording raw BLOSUM62 alignment scores alongside
   1-based target coordinates in `member_architectures.tsv`.
3. Full-sequence (`1..len(seq)`) feature and hydrophobicity scanning with zero N- or
   C-terminal coordinate truncation.
"""

from __future__ import annotations

import csv
import json
import re
import sqlite3
import urllib.error
import urllib.request
import zlib
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
FAMILY_DIR = HERE.parent
ROOT = HERE.parents[3]
FAMILY_ID = "PTHR16592"
TREEINFO_URL = f"https://pantherdb.org/services/oai/pantherdb/treeinfo?family={FAMILY_ID}"
DANRE_ASTN2_QUERY_URL = (
    "https://rest.uniprot.org/uniprotkb/search"
    "?query=%28organism_id%3A7955%29+AND+%28gene_exact%3Aastn2%29"
    "&fields=accession,id,gene_names,length&format=json"
)

# Canonical 1-based reference positions on human ASTN2 (UniProtKB:O75129, SV=2, 1339 aa;
# note PDB:5J67 / PMID:27249642 numbered human ASTN2 isoform 2 O75129-2 lacking 339..389,
# shifting all positions >389 by +51 in canonical O75129-1):
O75129_DOMAINS: dict[str, tuple[int, int]] = {
    "n_lumenal": (50, 206),
    "tm1_loop_tm2": (207, 456),
    "egf1_3": (510, 751),
    "macpf": (768, 1035),
    "egf4_fniii": (1036, 1188),
    "annexin_like": (1190, 1277),
    "c_beta_hairpin": (1283, 1337),
}

O75129_ECTO_DISULFIDE_PAIRS: tuple[tuple[int, int], ...] = (
    (825, 987),    # MACPF bridge 1 (PDB:5J67)
    (916, 977),    # MACPF bridge 2 (PDB:5J67)
    (983, 990),    # MACPF bridge 3 (PDB:5J67)
    (1036, 1047),  # EGF-4 bridge 1 (PDB:5J67)
    (1049, 1062),  # EGF-4 bridge 2 (PDB:5J67)
    (1136, 1158),  # FnIII beta16-beta19 bridge (PDB:5J67)
    (1190, 1277),  # Annexin-like capping bridge (PDB:5J67)
    (1298, 1321),  # C-terminal beta20-beta21 hairpin bridge (PDB:5J67)
)

O75129_KEY_SITES: tuple[int, ...] = (
    452,   # Gly452: P1 of TM2 ER signal-peptidase cleavage site (Gly465-Asn466 in mouse Q80Z10, PMID:30696770)
    453,   # Ser453: P1' of TM2 ER signal-peptidase cleavage site
    770,   # Asn770 (N719 in O75129-2 / PDB:5J67): MACPF apex N-glycosylation site
    783,   # Asn783 (N732 in O75129-2 / PDB:5J67): essential high-mannose N-glycan stabilizing MACPF/EGF-4/FnIII
    842,   # Asp842 (Asp791 in O75129-2): MACPF loop-1 / FnIII interface
    844,   # Arg844 (Arg793 in O75129-2): MACPF loop-1 / FnIII interface
    1175,  # Arg1175 (Arg1124 in O75129-2 / PDB:5J67): essential FnIII phosphate-coordinating Arg (R1175T abolishes Ins(4,5)P2 binding)
    1177,  # Arg1177 (Arg1126 in O75129-2): flanking FnIII basic residue
    1185,  # Thr1185 (Thr1134 in O75129-2): FnIII face opposite MACPF loop-1
    1310,  # Trp1310 (Trp1259 in O75129-2 / PDB:5J67): C-terminal hairpin Trp pi-stacking with inositol ring
)

KD_SCALE: dict[str, float] = {
    "I": 4.5, "V": 4.2, "L": 3.8, "F": 2.8, "C": 2.5,
    "M": 1.9, "A": 1.8, "G": -0.4, "T": -0.7, "S": -0.8,
    "W": -0.9, "Y": -1.3, "P": -1.6, "H": -3.2, "E": -3.5,
    "Q": -3.5, "D": -3.5, "N": -3.5, "K": -3.9, "R": -4.5,
}


def _walk_treeinfo_leaves(node: dict) -> dict[str, tuple[str, str]]:
    """Extract {uniprot_acc: (subfamily_id, ptn)} from PANTHER treeinfo JSON."""
    out: dict[str, tuple[str, str]] = {}
    children = node.get("children", {}).get("annotation_node", [])
    if isinstance(children, dict):
        children = [children]
    if not children:
        acc = ""
        for tok in str(node.get("node_name", "")).split("|"):
            if tok.startswith("UniProtKB="):
                acc = tok.split("=", 1)[1].strip()
        sf = str(node.get("prop_sf_id", "") or node.get("sf_id", "")).strip()
        ptn = str(node.get("public_id", "")).strip()
        if acc:
            out[acc] = (sf, ptn)
        return out
    for child in children:
        out.update(_walk_treeinfo_leaves(child))
    return out


def discover_members() -> tuple[dict[str, str], dict[str, str], dict[str, str], set[str]]:
    """Return ({acc: subfamily}, {acc: leaf_ptn}, {acc: panther_fallback_seq}, unplaced_orthologs)."""
    members: dict[str, str] = {}
    tree_leaves: dict[str, str] = {}
    panther_seqs: dict[str, str] = {}
    unplaced_orthologs: set[str] = set()

    sqlite_db = ROOT / ".cache" / "panther_release" / "PANTHER19.0.sqlite"
    if sqlite_db.exists():
        con = sqlite3.connect(sqlite_db)
        node_sf = {
            an: (ptn, sf)
            for ptn, an, sf in con.execute(
                "SELECT ptn, an, subfamily FROM node WHERE family = ?", (FAMILY_ID,)
            ).fetchall()
        }
        for acc, an in con.execute(
            "SELECT accession, an FROM leaf WHERE family = ? ORDER BY accession", (FAMILY_ID,)
        ).fetchall():
            ptn, sf = node_sf.get(an, ("-", f"{FAMILY_ID}:SF9"))
            tree_leaves[acc] = ptn
            members[acc] = sf

        row = con.execute(
            "SELECT sequences FROM family WHERE family = ?", (FAMILY_ID,)
        ).fetchone()
        if row and row[0]:
            seq_txt = zlib.decompress(row[0]).decode("utf-8")
            cur_acc = None
            chunks: list[str] = []
            for line in seq_txt.splitlines():
                if line.startswith(">"):
                    if cur_acc:
                        panther_seqs[cur_acc] = "".join(chunks)
                    m = re.search(r"UniProtKB=([A-Z0-9]+)", line)
                    cur_acc = m.group(1) if m else None
                    chunks = []
                else:
                    chunks.append(line.strip())
            if cur_acc:
                panther_seqs[cur_acc] = "".join(chunks)
        con.close()
    else:
        req = urllib.request.Request(TREEINFO_URL, headers={"User-Agent": "ai-gene-review/1.0"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        root_node = payload["search"]["tree_topology"]["annotation_node"]
        for acc, (sf, ptn) in _walk_treeinfo_leaves(root_node).items():
            tree_leaves[acc] = ptn
            if sf:
                members[acc] = sf

    panther_tsv = ROOT / ".cache" / "panther" / "panther-members-19.0.tsv"
    if panther_tsv.exists():
        with open(panther_tsv, encoding="utf-8") as fh:
            for line in fh:
                if FAMILY_ID in line:
                    parts = line.rstrip("\n").split("\t")
                    if len(parts) >= 2 and parts[1].startswith(FAMILY_ID):
                        members.setdefault(parts[0], parts[1])

    entries_csv = FAMILY_DIR / f"{FAMILY_ID}-entries.csv"
    if entries_csv.exists():
        with open(entries_csv, encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                acc = (row.get("id") or "").strip()
                sf = (row.get("subfamily") or "").strip()
                if acc and sf:
                    members[acc] = sf

    # Check Danio rerio proteome for unplaced astn2 orthologs absent from PANTHER 19.0 tree
    zf_cache = ROOT / ".cache" / "uniprot_seq" / "danre_astn2_query.json"
    zf_cache.parent.mkdir(parents=True, exist_ok=True)
    if zf_cache.exists():
        zf_payload = json.loads(zf_cache.read_text(encoding="utf-8"))
    else:
        try:
            req = urllib.request.Request(DANRE_ASTN2_QUERY_URL, headers={"User-Agent": "ai-gene-review/1.0"})
            with urllib.request.urlopen(req, timeout=20) as resp:
                zf_payload = json.loads(resp.read().decode("utf-8"))
            zf_cache.write_text(json.dumps(zf_payload, indent=2), encoding="utf-8")
        except Exception:
            zf_payload = {"results": []}

    for item in zf_payload.get("results", []):
        acc = (item.get("primaryAccession") or "").strip()
        if acc and acc not in members:
            members[acc] = "UNPLACED_DANRE_ASTN2"
            unplaced_orthologs.add(acc)

    return members, tree_leaves, panther_seqs, unplaced_orthologs


def index_family_gene_uniprot_files(target_accs: set[str]) -> dict[str, Path]:
    """Scan local `genes/*/*/*-uniprot.txt` files dynamically by primary/secondary AC."""
    local_map: dict[str, Path] = {}
    for path in sorted((ROOT / "genes").glob("*/*/*-uniprot.txt")):
        with open(path, encoding="utf-8", errors="replace") as fh:
            ac_tokens: list[str] = []
            for _ in range(12):
                line = fh.readline()
                if not line:
                    break
                if line.startswith("AC   "):
                    ac_tokens.extend(t.strip() for t in line[5:].split(";") if t.strip())
                elif ac_tokens and not line.startswith("AC   "):
                    break
        if any(t in target_accs for t in ac_tokens):
            for t in ac_tokens:
                if t in target_accs:
                    local_map[t] = path
    return local_map


def fetch_uniprot_txt(acc: str, local_map: dict[str, Path]) -> str:
    """Read UniProt flatfile from `genes/`, `.cache/uniprot_seq/`, or UniProt REST."""
    seq_cache = ROOT / ".cache" / "uniprot_seq"
    seq_cache.mkdir(parents=True, exist_ok=True)
    cached_txt = seq_cache / f"{acc}.txt"

    if acc in local_map:
        txt = local_map[acc].read_text(encoding="utf-8")
        if not cached_txt.exists():
            cached_txt.write_text(txt, encoding="utf-8")
    elif cached_txt.exists():
        txt = cached_txt.read_text(encoding="utf-8")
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
        cached_txt.write_text(txt, encoding="utf-8")

    if txt and "SQ   " in txt:
        parsed = parse_uniprot_txt(acc, txt)
        seq = str(parsed["seq"])
        sv = int(parsed["sv"])
        if seq:
            (seq_cache / f"{acc}.seq").write_text(seq, encoding="utf-8")
            if sv > 0:
                (seq_cache / f"{acc}.sv").write_text(str(sv), encoding="utf-8")
    return txt


def parse_uniprot_txt(acc: str, txt: str) -> dict[str, object]:
    """Parse full UniProt flatfile without coordinate cutoffs."""
    if not txt or "SQ   " not in txt:
        return {
            "accession": acc,
            "primary_accession": acc,
            "entry_status": "inactive",
            "sv": 0,
            "gene": "-",
            "organism": "-",
            "ft_signal": "none",
            "ft_transmem": "none",
            "interpro_ids": "none",
            "seq": "",
        }

    lines = txt.splitlines()
    entry_status = "Swiss-Prot" if (lines and "Reviewed;" in lines[0]) else "TrEMBL"
    primary_acc = acc
    sv = 0
    gene = "-"
    organism = "-"
    ft_signals: list[str] = []
    ft_transmems: list[str] = []
    interpro_ids: list[str] = []
    in_sq = False
    seq_chunks: list[str] = []

    for line in lines:
        if line.startswith("AC   ") and primary_acc == acc:
            first_ac = line[5:].split(";")[0].strip()
            if first_ac:
                primary_acc = first_ac
        elif line.startswith("DT   ") and "sequence version" in line:
            m = re.search(r"sequence version (\d+)", line)
            if m:
                sv = int(m.group(1))
        elif line.startswith("GN   Name=") and gene == "-":
            gene = line.split("Name=", 1)[1].split(";")[0].split("{")[0].strip()
        elif line.startswith("OS   ") and organism == "-":
            organism = line[5:].rstrip(".")
        elif line.startswith("DR   InterPro;"):
            parts = [p.strip() for p in line.split(";")]
            if len(parts) >= 2:
                interpro_ids.append(parts[1])
        elif line.startswith("FT   SIGNAL"):
            ft_signals.append(line.split()[-1])
        elif line.startswith("FT   TRANSMEM"):
            ft_transmems.append(line.split()[-1])
        elif line.startswith("SQ   "):
            in_sq = True
        elif in_sq:
            if line.startswith("//"):
                break
            seq_chunks.append(line.strip().replace(" ", ""))

    return {
        "accession": acc,
        "primary_accession": primary_acc,
        "entry_status": entry_status,
        "sv": sv,
        "gene": gene,
        "organism": organism,
        "ft_signal": ",".join(ft_signals) if ft_signals else "none",
        "ft_transmem": ",".join(ft_transmems) if ft_transmems else "none",
        "interpro_ids": ",".join(sorted(set(interpro_ids))) if interpro_ids else "none",
        "seq": "".join(seq_chunks),
    }


def scan_full_sequence_hydrophobic_segments(seq: str, window: int = 19, threshold: float = 1.6) -> list[str]:
    """Scan 1..len(seq) across the entire protein for non-overlapping hydrophobic segments."""
    if len(seq) < window:
        return []
    win_scores: list[tuple[float, int]] = []
    for start0 in range(0, len(seq) - window + 1):
        sub = seq[start0 : start0 + window]
        mean_kd = sum(KD_SCALE.get(aa, 0.0) for aa in sub) / window
        if mean_kd >= threshold:
            win_scores.append((mean_kd, start0))
    win_scores.sort(key=lambda kv: kv[0], reverse=True)
    chosen: list[tuple[int, int, float]] = []
    for score, s0 in win_scores:
        e0 = s0 + window - 1
        if all(e0 < cs0 or s0 > ce0 for cs0, ce0, _ in chosen):
            chosen.append((s0, e0, score))
    chosen.sort(key=lambda t: t[0])
    return [f"{s0 + 1}..{e0 + 1}({sc:.2f})" for s0, e0, sc in chosen]


def build_aligner() -> Align.PairwiseAligner:
    aligner = Align.PairwiseAligner()
    aligner.mode = "local"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -10.0
    aligner.extend_gap_score = -0.5
    return aligner


def unconditional_align_and_map(
    aligner: Align.PairwiseAligner, ref_seq: str, target_seq: str
) -> tuple[float, dict[int, int]]:
    """Align full-length ref_seq vs full-length target_seq unconditionally."""
    if not ref_seq or not target_seq:
        return 0.0, {}
    aln = aligner.align(ref_seq, target_seq)[0]
    score = float(aln.score)
    ref_to_target: dict[int, int] = {}
    for (r0, r1), (t0, t1) in zip(aln.aligned[0], aln.aligned[1]):
        for offset in range(r1 - r0):
            ref_to_target[r0 + offset + 1] = t0 + offset + 1
    return score, ref_to_target


def domain_align_score(aligner: Align.PairwiseAligner, domain_seq: str, target_seq: str) -> float:
    """Align a reference domain unconditionally against full-length 1..len(target_seq)."""
    if not domain_seq or not target_seq:
        return 0.0
    return float(aligner.align(domain_seq, target_seq)[0].score)


def format_mapped_site(target_seq: str, target_pos: int | None) -> str:
    if target_pos is None or not (1 <= target_pos <= len(target_seq)):
        return "-"
    return f"{target_seq[target_pos - 1]}{target_pos}"


def has_nxst_sequon(target_seq: str, target_pos: int | None) -> bool:
    """Check N-x-[ST] (x != P) sequon at 1-based target_pos across full target_seq."""
    if target_pos is None or target_pos < 1 or target_pos + 2 > len(target_seq):
        return False
    tri = target_seq[target_pos - 1 : target_pos + 2]
    return tri[0] == "N" and tri[1] != "P" and tri[2] in ("S", "T")


def main() -> None:
    members, tree_leaves, panther_seqs, unplaced_orthologs = discover_members()
    local_map = index_family_gene_uniprot_files(set(members))

    entries: dict[str, dict[str, object]] = {}
    for acc in sorted(members):
        txt = fetch_uniprot_txt(acc, local_map)
        parsed = parse_uniprot_txt(acc, txt)
        if not parsed["seq"] and acc in panther_seqs:
            parsed["seq"] = panther_seqs[acc]
            parsed["entry_status"] = "inactive_panther_seq"
        # Skip secondary accession aliases whose primary accession is already in members
        prim = str(parsed["primary_accession"])
        if prim != acc and prim in members:
            continue
        entries[acc] = parsed

    o75129_seq = str(entries["O75129"]["seq"])
    o14525_seq = str(entries["O14525"]["seq"])
    o75129_domain_seqs = {
        name: o75129_seq[start - 1 : end]
        for name, (start, end) in O75129_DOMAINS.items()
    }

    aligner = build_aligner()
    out_tsv = HERE / "member_architectures.tsv"
    fieldnames = [
        "accession",
        "subfamily",
        "in_panther_tree",
        "leaf_ptn",
        "entry_status",
        "sequence_version",
        "gene_symbol",
        "organism",
        "length",
        "ft_signal",
        "ft_transmem",
        "kd_hydrophobic_segments_full_seq",
        "interpro_ids",
        "align_score_o75129_full",
        "align_score_o14525_full",
        "n_lumenal_align_score",
        "tm1_loop_tm2_align_score",
        "egf1_3_align_score",
        "macpf_align_score",
        "egf4_fniii_align_score",
        "annexin_like_align_score",
        "c_beta_hairpin_align_score",
        "tm2_sp_cleavage_p1_p1prime",
        "macpf_nglycan_n770_site",
        "macpf_nglycan_n770_sequon",
        "macpf_nglycan_n783_site",
        "macpf_nglycan_n783_sequon",
        "macpf_fniii_interface_842_844_1185",
        "fniii_ip_pocket_1175",
        "fniii_ip_flank_1177",
        "hairpin_ip_stack_1310",
        "ectodomain_disulfide_pairs_intact",
        "ectodomain_disulfide_pairs_detail",
    ]

    rows_out: list[dict[str, object]] = []
    for acc in sorted(entries, key=lambda a: (members[a], a)):
        info = entries[acc]
        seq = str(info["seq"])
        score_a2, map_a2 = unconditional_align_and_map(aligner, o75129_seq, seq)
        score_a1, _ = unconditional_align_and_map(aligner, o14525_seq, seq)
        dom_scores = {
            name: domain_align_score(aligner, dseq, seq)
            for name, dseq in o75129_domain_seqs.items()
        }

        disulf_intact = 0
        disulf_details: list[str] = []
        for c1, c2 in O75129_ECTO_DISULFIDE_PAIRS:
            p1, p2 = map_a2.get(c1), map_a2.get(c2)
            r1 = format_mapped_site(seq, p1)
            r2 = format_mapped_site(seq, p2)
            is_intact = (
                p1 is not None
                and p2 is not None
                and seq[p1 - 1] == "C"
                and seq[p2 - 1] == "C"
            )
            if is_intact:
                disulf_intact += 1
            disulf_details.append(f"{c1}-{c2}:{'Y' if is_intact else 'N'}({r1}/{r2})")

        p452, p453 = map_a2.get(452), map_a2.get(453)
        cleavage_str = f"{format_mapped_site(seq, p452)}/{format_mapped_site(seq, p453)}"
        p770, p783 = map_a2.get(770), map_a2.get(783)
        iface_str = "/".join(
            format_mapped_site(seq, map_a2.get(pos)) for pos in (842, 844, 1185)
        )

        rows_out.append(
            {
                "accession": acc,
                "subfamily": members[acc],
                "in_panther_tree": acc in tree_leaves,
                "leaf_ptn": tree_leaves.get(acc, "UNPLACED" if acc in unplaced_orthologs else "-"),
                "entry_status": info["entry_status"],
                "sequence_version": info["sv"],
                "gene_symbol": info["gene"],
                "organism": info["organism"],
                "length": len(seq),
                "ft_signal": info["ft_signal"],
                "ft_transmem": info["ft_transmem"],
                "kd_hydrophobic_segments_full_seq": ";".join(
                    scan_full_sequence_hydrophobic_segments(seq)
                )
                or "none",
                "interpro_ids": info["interpro_ids"],
                "align_score_o75129_full": f"{score_a2:.1f}",
                "align_score_o14525_full": f"{score_a1:.1f}",
                "n_lumenal_align_score": f"{dom_scores['n_lumenal']:.1f}",
                "tm1_loop_tm2_align_score": f"{dom_scores['tm1_loop_tm2']:.1f}",
                "egf1_3_align_score": f"{dom_scores['egf1_3']:.1f}",
                "macpf_align_score": f"{dom_scores['macpf']:.1f}",
                "egf4_fniii_align_score": f"{dom_scores['egf4_fniii']:.1f}",
                "annexin_like_align_score": f"{dom_scores['annexin_like']:.1f}",
                "c_beta_hairpin_align_score": f"{dom_scores['c_beta_hairpin']:.1f}",
                "tm2_sp_cleavage_p1_p1prime": cleavage_str,
                "macpf_nglycan_n770_site": format_mapped_site(seq, p770),
                "macpf_nglycan_n770_sequon": has_nxst_sequon(seq, p770),
                "macpf_nglycan_n783_site": format_mapped_site(seq, p783),
                "macpf_nglycan_n783_sequon": has_nxst_sequon(seq, p783),
                "macpf_fniii_interface_842_844_1185": iface_str,
                "fniii_ip_pocket_1175": format_mapped_site(seq, map_a2.get(1175)),
                "fniii_ip_flank_1177": format_mapped_site(seq, map_a2.get(1177)),
                "hairpin_ip_stack_1310": format_mapped_site(seq, map_a2.get(1310)),
                "ectodomain_disulfide_pairs_intact": f"{disulf_intact}/8",
                "ectodomain_disulfide_pairs_detail": ";".join(disulf_details),
            }
        )

    with open(out_tsv, "w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(rows_out)

    print(f"Wrote {len(rows_out)} rows to {out_tsv}")


if __name__ == "__main__":
    main()
