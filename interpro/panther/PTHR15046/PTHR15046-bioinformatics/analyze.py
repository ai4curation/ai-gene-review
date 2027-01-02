"""Non-circular sequence, motif, and structural-loop survey of PANTHER family PTHR15046.

Examines all 66 PANTHER 19.0 leaves of PTHR15046 (SF1 B4GALNT1, SF2 B4GALNT2,
SF3 Branchiostoma B4GALNT2-like) and the 6 cached UniProt reference records
reviewed in Batch 95:
  - human B4GALNT1 (UniProtKB:Q00973, seq v2, 533 aa; PDB 9H6J/9H6K/9H6L, PMID:40593514)
  - human B4GALNT2 (UniProtKB:Q8NHY0, seq v2, 566 aa)
  - mouse B4galnt1 (UniProtKB:Q09200, seq v1, 533 aa)
  - mouse B4galnt2 (UniProtKB:Q09199, seq v1, 510 aa)
  - rat   B4galnt1 (UniProtKB:Q10468, seq v1, 533 aa)
  - DANRE b4galnt1a (UniProtKB:A1L229, seq v1, 532 aa)
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
import re

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    column_of_position,
    embed_row,
    parse_long_id,
)

REPO_ROOT = Path(__file__).resolve().parents[4]

REVIEWED_PROTEINS = [
    ("human", "B4GALNT1", "Q00973"),
    ("mouse", "B4galnt1", "Q09200"),
    ("rat", "B4galnt1", "Q10468"),
    ("DANRE", "b4galnt1a", "A1L229"),
    ("human", "B4GALNT2", "Q8NHY0"),
    ("mouse", "B4galnt2", "Q09199"),
]

# Anchor positions in human B4GALNT1 (UniProtKB:Q00973, sequence version 2; PMID:40593514):
ANCHOR_SITES = [
    (93, "F", "Loop 83-98 hydrophobic membrane-insertion Phe (F93R <25% lipid activity)"),
    (284, "K", "UDP-GalNAc binding pocket Lys"),
    (288, "R", "UDP-GalNAc diphosphate-coordinating Arg (R288H <2% activity)"),
    (300, "R", "SPG26 variant site Arg300 (p.Arg300Cys misfolding)"),
    (356, "D", "GT-A DxD metal-binding motif first Asp (DDD 356-358)"),
    (357, "D", "GT-A DxD motif central Asp (DDD 356-358)"),
    (358, "D", "GT-A DxD Mn2+/UDP-coordinating Asp (D358A <2% activity)"),
    (433, "D", "SPG26 variant site Asp433 (p.Asp433Ala dimer interface)"),
    (437, "N", "UDP-GalNAc pocket Asn"),
    (457, "R", "UDP-GalNAc pocket Arg"),
    (483, "H", "Active-site pocket His"),
    (491, "W", "Loop 486-494 membrane-insertion Trp (W491N <25% lipid activity)"),
    (501, "Y", "Active-site pocket Tyr"),
    (505, "R", "Active-site catalytic pocket Arg (R505H <2% activity)"),
    (80, "C", "Lumenal disulfide Cys80-Cys412"),
    (82, "C", "Lumenal disulfide Cys82-Cys529"),
    (412, "C", "Lumenal disulfide partner Cys412"),
    (429, "C", "Catalytic-domain disulfide Cys429-Cys476"),
    (476, "C", "Catalytic-domain disulfide partner Cys476"),
    (529, "C", "C-terminal disulfide partner Cys529"),
]


def parse_uniprot_txt(path: Path) -> dict[str, object]:
    """Extract sequence, sequence version, length, and topology features from UniProt flatfile."""
    text = path.read_text()
    sv_match = re.search(r"DT\s+\S+,\s+sequence version (\d+)\.", text)
    seq_ver = int(sv_match.group(1)) if sv_match else None
    in_sq = False
    seq_parts: list[str] = []
    topo: list[str] = []
    lines = text.splitlines()
    for idx, line in enumerate(lines):
        if line.startswith("FT   TOPO_DOM") or line.startswith("FT   TRANSMEM"):
            feat = line[5:20].strip()
            coords = line[21:].strip()
            note = ""
            if idx + 1 < len(lines) and "/note=" in lines[idx + 1]:
                note = lines[idx + 1].split("/note=", 1)[1].strip('"')
            topo.append(f"{feat}:{coords}({note})")
        if line.startswith("SQ   SEQUENCE"):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            seq_parts.append(re.sub(r"[^A-Z]", "", line))
    seq = "".join(seq_parts)
    return {"sequence": seq, "sequence_version": seq_ver, "length": len(seq), "topology": topo}


def leaf_subfamily(tree: object, an_id: str) -> str:
    """Resolve inherited PANTHER subfamily label for a leaf node."""
    nodes = tree.nodes  # type: ignore[attr-defined]
    sf_map = tree.subfamily_of  # type: ignore[attr-defined]
    cur: str | None = an_id
    while cur is not None:
        if cur in sf_map and sf_map[cur]:
            return sf_map[cur]
        cur = nodes[cur].parent
    return "UNASSIGNED"


def main() -> None:
    rel = PantherRelease()
    tree = rel.tree("PTHR15046")
    assert tree is not None
    msa = rel.alignment("PTHR15046")
    pthr_seqs = rel.sequences("PTHR15046")

    uniprot_records: dict[str, dict[str, object]] = {}
    for sp, sym, acc in REVIEWED_PROTEINS:
        up_path = REPO_ROOT / "genes" / sp / sym / f"{sym}-uniprot.txt"
        uniprot_records[acc] = parse_uniprot_txt(up_path)
        uniprot_records[acc]["species"] = sp
        uniprot_records[acc]["symbol"] = sym

    leaves = [an for an, nd in tree.nodes.items() if not nd.children]
    an_by_acc: dict[str, str] = {}
    sf_leaves: dict[str, list[str]] = {
        "PTHR15046:SF1": [],
        "PTHR15046:SF2": [],
        "PTHR15046:SF3": [],
    }
    full_seq_by_an: dict[str, str] = {}
    for an in sorted(leaves):
        nd = tree.nodes[an]
        long_id = nd.long_id or ""
        parsed = parse_long_id(long_id)
        if parsed.accession:
            an_by_acc[parsed.accession] = an
        sf = leaf_subfamily(tree, an)
        sf_leaves.setdefault(sf, []).append(an)
        if parsed.accession in uniprot_records:
            full_seq_by_an[an] = str(uniprot_records[parsed.accession]["sequence"])
        elif long_id in pthr_seqs:
            full_seq_by_an[an] = pthr_seqs[long_id]
        else:
            full_seq_by_an[an] = re.sub(r"[^A-Za-z]", "", msa[an]).upper()

    print("=== 1. PTHR15046 Subfamily Leaf & Length Distribution (PANTHER 19.0) ===")
    for sf_id, an_list in sorted(sf_leaves.items()):
        lengths = [len(full_seq_by_an[an]) for an in an_list]
        orgs = Counter((tree.nodes[an].long_id or "").split("|")[0] for an in an_list)
        print(
            f"{sf_id}: n={len(an_list)}, len_min={min(lengths)}, "
            f"len_median={sorted(lengths)[len(lengths) // 2]}, len_max={max(lengths)}, "
            f"top_orgs={dict(orgs.most_common(5))}"
        )

    print("\n=== 2. Reviewed UniProt Records & Topology ===")
    for sp, sym, acc in REVIEWED_PROTEINS:
        rec = uniprot_records[acc]
        an = an_by_acc[acc]
        ptn = tree.ptn_of[an]
        sf = leaf_subfamily(tree, an)
        pthr_full = pthr_seqs.get(tree.nodes[an].long_id or "", "")
        same_as_pthr = pthr_full == rec["sequence"] if pthr_full else None
        topo_str = "; ".join(rec["topology"])  # type: ignore[arg-type]
        print(
            f"{sp}/{sym} (UniProtKB:{acc}, sv={rec['sequence_version']}, len={rec['length']}, "
            f"leaf={ptn}/{an}, sf={sf}, pthr_seq_match={same_as_pthr}): {topo_str}"
        )

    # Embed all leaves onto their full sequences across all MSA columns (match + insert states)
    leaf_embeddings = {}
    for an in leaves:
        all_col_row = msa[an].replace(".", "-").upper()
        emb = embed_row(all_col_row, full_seq_by_an[an])
        assert emb is not None, f"Failed to embed {an}"
        leaf_embeddings[an] = emb

    anchor_an = an_by_acc["Q00973"]
    anchor_seq = str(uniprot_records["Q00973"]["sequence"])
    anchor_emb = leaf_embeddings[anchor_an]

    print("\n=== 3. Exact 1-Based Residue Correspondence Across 6 Reviewed Proteins ===")
    header = (
        ["Q00973_site", "Col"]
        + [f"{sym}({acc})" for _, sym, acc in REVIEWED_PROTEINS]
        + ["Role"]
    )
    print("\t".join(header))
    for pos, exp_aa, role in ANCHOR_SITES:
        actual_anchor = anchor_seq[pos - 1]
        assert actual_anchor == exp_aa, f"Mismatch at Q00973 {pos}: {actual_anchor} != {exp_aa}"
        col = column_of_position(anchor_emb, pos)
        row_cells = [f"{exp_aa}{pos}", str(col)]
        for _, _, acc in REVIEWED_PROTEINS:
            an = an_by_acc[acc]
            seq = str(uniprot_records[acc]["sequence"])
            if col is None:
                row_cells.append("INSERT")
            else:
                tpos, _ = leaf_embeddings[an][col]
                row_cells.append(f"{seq[tpos - 1]}{tpos}" if tpos > 0 else "GAP")
        row_cells.append(role)
        print("\t".join(row_cells))

    print("\n=== 4. Subfamily-Wide Conservation Across All 66 PANTHER 19.0 Leaves ===")
    for pos, exp_aa, role in ANCHOR_SITES:
        col = column_of_position(anchor_emb, pos)
        if col is None:
            print(f"{exp_aa}{pos}: insert state outside core HMM columns [{role}]")
            continue
        summaries = []
        for sf_id in ("PTHR15046:SF1", "PTHR15046:SF2", "PTHR15046:SF3"):
            counts: Counter[str] = Counter()
            for an in sf_leaves[sf_id]:
                tpos, _ = leaf_embeddings[an][col]
                aa = full_seq_by_an[an][tpos - 1] if tpos > 0 else "-"
                counts[aa] += 1
            n_tot = len(sf_leaves[sf_id])
            n_match = counts[exp_aa]
            dist = ",".join(f"{k}:{v}" for k, v in counts.most_common())
            summaries.append(f"{sf_id.split(':')[1]}={n_match}/{n_tot}({dist})")
        print(f"{exp_aa}{pos} (col {col}): " + " | ".join(summaries) + f"  [{role}]")

    print("\n=== 5. Truncated or Pocket-Substituted Leaves in PTHR15046 ===")
    core_cols = [
        (f"{aa}{p}", column_of_position(anchor_emb, p), aa)
        for p, aa, _ in ANCHOR_SITES
        if p in (284, 288, 356, 357, 358, 437, 457, 483, 501, 505)
        and column_of_position(anchor_emb, p) is not None
    ]
    for an in sorted(leaves, key=lambda x: (leaf_subfamily(tree, x), tree.ptn_of[x])):
        seq = full_seq_by_an[an]
        emb = leaf_embeddings[an]
        deviations = []
        for label, col, exp in core_cols:
            assert col is not None
            tpos, _ = emb[col]
            obs = seq[tpos - 1] if tpos > 0 else "-"
            if obs != exp:
                deviations.append(f"{label}->{obs}{tpos if tpos > 0 else ''}")
        if deviations:
            sf = leaf_subfamily(tree, an)
            ptn = tree.ptn_of[an]
            long_id = tree.nodes[an].long_id
            print(f"  {sf} | {ptn} | {long_id} | len={len(seq)} | {', '.join(deviations)}")


if __name__ == "__main__":
    main()
