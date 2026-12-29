#!/usr/bin/env python3
"""Non-circular sequence, domain-architecture, and phylogenetic survey of PANTHER:PTHR13859.

Inputs (strictly sequence, domain-signature, and tree/MSA sources; zero GOA files read):
1. PANTHER 19.0 PTHR13859 phylogenetic tree, 995-column MSA, and embedded full-length leaf
   sequences (188 leaves across 70 species and 12 subfamilies) via PantherRelease.
2. All 32 PANTHER 19.0 indexed UniProtKB accessions for PTHR13859 from
   .cache/panther/panther-members-19.0.tsv (plus placozoan outgroup B3S020), resolved against
   live UniProtKB JSON/flatfile records cached in .cache/uniprot_seq with exact sequence
   version (SV) numbers.

Outputs:
- interpro/panther/PTHR13859/PTHR13859-bioinformatics/member_architectures.tsv
- interpro/panther/PTHR13859/PTHR13859-bioinformatics/RESULTS.md
"""

from __future__ import annotations

import csv
import json
import re
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path

from ai_gene_review.etl.panther_release import (
    PantherRelease,
    embed_row,
)
from ai_gene_review.validation.family_residue_validator import (
    InactiveEntryError,
    SequenceCache,
)

REPO_ROOT = Path(__file__).resolve().parents[4]
OUT_DIR = Path(__file__).resolve().parent
SEQ_CACHE_DIR = REPO_ROOT / ".cache" / "uniprot_seq"
META_CACHE_DIR = SEQ_CACHE_DIR / "meta"

# 0-based MSA match columns in PANTHER 19.0 PTHR13859 (995 match columns total),
# anchored on human RERE (UniProtKB:Q9P2R6, 1566 aa, SV 2):
COL_ELM2_TRP = 77       # Q9P2R6 W318 (conserved ELM2 aromatic core)
COL_SANT_TRP1 = 163     # Q9P2R6 W396 (SANT helix-1 hydrophobic-triad Trp; PDB:2YQK)
COL_SANT_TRP3 = 205     # Q9P2R6 W438 (SANT helix-3 hydrophobic-triad Trp; PDB:2YQK)
COL_GATA_CYS4 = 291     # Q9P2R6 C532 (4th Zn-coordinating Cys of 507-CRHC..CTDC-532)
COL_ATRO_ALA = 850      # Q9P2R6 A1252 (Atro-box ALXXLXXY position 1; PDB:4XAI/4XAJ)
COL_ATRO_LEU1 = 851     # Q9P2R6 L1253 (Atro-box ALXXLXXY position 2)
COL_ATRO_LEU2 = 854     # Q9P2R6 L1256 (Atro-box ALXXLXXY position 5)
COL_ATRO_TYR = 857      # Q9P2R6 Y1259 (Atro-box ALXXLXXY position 8)
COL_HX_START = 889      # Q9P2R6 H1425 / P54259 H1027-H1058 region
COL_HX_MID = 895        # Q9P2R6 H1433 / P54259 H1058 (CHEDDA HX repeat core)

GATA_RE = re.compile(r"C..C.{16,20}C..C")
ATRO_RE = re.compile(r"AL..L..Y")
HX_RE = re.compile(r"H.H.H.H.H")
POLYQ_RE = re.compile(r"Q{8,}")
RE_REPEAT_RE = re.compile(r"(?:RE|ER|RD|DR){5,}")


def fetch_uniprot_meta(acc: str) -> dict:
    """Fetch and cache non-GOA UniProt JSON metadata (organism, gene, features, InterPro/Pfam)."""
    META_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    p = META_CACHE_DIR / f"{acc}.json"
    if p.exists():
        return json.loads(p.read_text())
    req = urllib.request.Request(
        f"https://rest.uniprot.org/uniprotkb/{acc}.json",
        headers={"User-Agent": "ai-gene-review"},
    )
    with urllib.request.urlopen(req, timeout=60) as fh:
        raw = json.load(fh)
    # Strip any GO cross-references before caching to guarantee strict non-circularity
    xrefs = [
        x
        for x in raw.get("uniProtKBCrossReferences", [])
        if x.get("database") in ("InterPro", "Pfam", "PROSITE", "SMART", "PDB", "PANTHER")
    ]
    slim = {
        "primaryAccession": raw.get("primaryAccession", acc),
        "secondaryAccessions": raw.get("secondaryAccessions", []),
        "entryType": raw.get("entryType", ""),
        "inactiveReason": raw.get("inactiveReason"),
        "sequenceVersion": (raw.get("entryAudit") or {}).get("sequenceVersion"),
        "organism": (raw.get("organism") or {}).get("scientificName", ""),
        "taxonId": (raw.get("organism") or {}).get("taxonId"),
        "genes": raw.get("genes", []),
        "features": [
            {
                "type": f.get("type"),
                "start": ((f.get("location") or {}).get("start") or {}).get("value"),
                "end": ((f.get("location") or {}).get("end") or {}).get("value"),
                "description": f.get("description", ""),
            }
            for f in raw.get("features", [])
            if f.get("type") in ("Domain", "Zinc finger", "Region", "Motif")
        ],
        "xrefs": xrefs,
    }
    p.write_text(json.dumps(slim, indent=2))
    return slim


def gene_label_from_meta(meta: dict) -> str:
    genes = meta.get("genes") or []
    if not genes:
        return "-"
    g0 = genes[0]
    if g0.get("geneName", {}).get("value"):
        return g0["geneName"]["value"]
    if g0.get("orderedLocusNames"):
        return g0["orderedLocusNames"][0].get("value", "-")
    if g0.get("orfNames"):
        return g0["orfNames"][0].get("value", "-")
    return "-"


def domain_summary_from_meta(meta: dict) -> tuple[list[str], str]:
    xref_ids = {x["id"] for x in meta.get("xrefs", [])}
    mods = []
    if "IPR001025" in xref_ids or "PF01426" in xref_ids or "PS51038" in xref_ids:
        mods.append("BAH")
    if "IPR000949" in xref_ids or "PF01448" in xref_ids or "PS51156" in xref_ids:
        mods.append("ELM2")
    if "IPR017884" in xref_ids or "IPR001005" in xref_ids or "PS51293" in xref_ids:
        mods.append("SANT")
    if "IPR000679" in xref_ids or "PF00320" in xref_ids or "PS50114" in xref_ids:
        mods.append("GATA")
    if "PF03154" in xref_ids or "IPR002951" in xref_ids or "IPR017993" in xref_ids:
        mods.append("Atrophin-1(PF03154)")
    if "IPR057712" in xref_ids or "PF25826" in xref_ids:
        mods.append("DUF7952")
    if "IPR056067" in xref_ids or "PF24662" in xref_ids:
        mods.append("DUF7650")

    feat_strs = []
    for f in meta.get("features", []):
        desc = f.get("description", "")
        if "Disordered" in desc:
            continue
        feat_strs.append(f"{f['type']}:{desc}({f['start']}-{f['end']})")
    return mods, "; ".join(feat_strs) if feat_strs else "-"


def window_at(seq: str, pos1: int, flank: int = 3) -> str:
    if pos1 <= 0 or pos1 > len(seq):
        return "-"
    s = max(1, pos1 - flank)
    e = min(len(seq), pos1 + flank)
    return f"{s}-{seq[s - 1 : e]}-{e}"


def main() -> None:
    sc = SequenceCache(SEQ_CACHE_DIR)
    pr = PantherRelease()
    tree = pr.tree("PTHR13859")
    aln = pr.alignment("PTHR13859")
    panther_seqs = pr.sequences("PTHR13859")

    # Map UniProt accession -> leaf AN in PTHR13859 tree
    acc_to_an: dict[str, str] = {}
    for an in tree.leaves_below(tree.root):
        lid = tree.nodes[an].long_id
        m = re.search(r"UniProtKB=([A-Z0-9]+)", lid)
        if m:
            acc_to_an[m.group(1)] = an

    # Load all 32 PANTHER 19.0 indexed members
    members_tsv = REPO_ROOT / ".cache" / "panther" / "panther-members-19.0.tsv"
    indexed_members: list[tuple[str, str]] = []
    with members_tsv.open() as fh:
        for line in fh:
            parts = line.rstrip("\n").split("\t")
            if len(parts) >= 2 and parts[1].startswith("PTHR13859"):
                indexed_members.append((parts[0], parts[1]))
    indexed_members.sort(key=lambda x: (x[1], x[0]))

    # Clade leaf sets in PANTHER 19.0 tree
    bilat_leaves = set(tree.leaves_below(tree.an_of["PTN000355329"]))
    eumet_leaves = set(tree.leaves_below(tree.an_of["PTN002302860"]))
    virid_leaves = set(tree.leaves_below(tree.an_of["PTN004444294"]))
    sf9_leaves = set(tree.leaves_below(tree.an_of["PTN007627053"]))
    sf12_leaves = set(tree.leaves_below(tree.an_of["PTN002676590"]))

    # Survey all 188 tree leaves for clade-level motif conservation
    clade_stats: dict[str, Counter] = defaultdict(Counter)
    sf_clade_table: dict[str, Counter] = defaultdict(Counter)

    for an in tree.leaves_below(tree.root):
        lid = tree.nodes[an].long_id
        sf = tree.subfamily_of.get(an, "UNASSIGNED")
        s = panther_seqs[lid]
        row = aln[an]

        if an in sf9_leaves:
            clade = "Vertebrate_SF9_ATN1"
        elif an in sf12_leaves:
            clade = "Vertebrate_SF12_RERE"
        elif an in bilat_leaves:
            clade = "Invertebrate_Bilateria_SF11"
        elif an in eumet_leaves:
            clade = "Basal_Eumetazoa_SF11"
        elif an in virid_leaves:
            clade = "Viridiplantae_all"
        else:
            clade = "Other"

        sf_clade_table[sf]["total"] += 1
        if an in bilat_leaves:
            sf_clade_table[sf]["Bilateria"] += 1
        elif an in eumet_leaves:
            sf_clade_table[sf]["non_Bilateria_Eumetazoa"] += 1
        elif an in virid_leaves:
            sf_clade_table[sf]["Viridiplantae"] += 1

        for key in (clade, f"SF:{sf}"):
            clade_stats[key]["n"] += 1
            if row[COL_ELM2_TRP] in ("W", "Y", "F"):
                clade_stats[key]["elm2_arom_c77"] += 1
            if row[COL_SANT_TRP1] == "W":
                clade_stats[key]["sant_w1_c163"] += 1
            if row[COL_SANT_TRP3] == "W":
                clade_stats[key]["sant_w3_c205"] += 1
            if GATA_RE.search(s):
                clade_stats[key]["gata_cxxc"] += 1
            if row[COL_GATA_CYS4] == "C":
                clade_stats[key]["gata_c4_c291"] += 1
            if ATRO_RE.search(s):
                clade_stats[key]["atro_box_exact"] += 1
            if row[COL_ATRO_LEU1] == "L" and row[COL_ATRO_LEU2] == "L" and row[COL_ATRO_TYR] == "Y":
                clade_stats[key]["atro_LLY_aligned"] += 1
            if HX_RE.search(s):
                clade_stats[key]["hx_repeat"] += 1

    # Survey all 32 indexed members (+ placozoan outgroup B3S020 for completeness)
    member_rows: list[dict] = []
    for acc, sf in indexed_members + [("B3S020", "PTHR13859:SF11")]:
        meta = fetch_uniprot_meta(acc)
        primary_acc = meta.get("primaryAccession", acc)
        is_alias = primary_acc != acc
        an = acc_to_an.get(acc) or acc_to_an.get(primary_acc)
        ptn = tree.ptn_of.get(an, "-") if an else "-"
        clade_branch = (
            "Bilateria"
            if an in bilat_leaves
            else "Non-Bilateria Eumetazoa"
            if an in eumet_leaves
            else "Viridiplantae"
            if an in virid_leaves
            else "-"
        )

        try:
            live_seq = sc.get(acc)
            sv = sc.sequence_version(acc)
            status = f"ACTIVE_ALIAS_OF_{primary_acc}" if is_alias else "ACTIVE"
        except InactiveEntryError as exc:
            # Fall back to PANTHER 19.0 embedded sequence only to report architecture of retired entry
            lid = tree.nodes[an].long_id if an else ""
            live_seq = panther_seqs.get(lid, "")
            sv = None
            status = f"INACTIVE ({exc.reason_type})"

        mods, feat_str = domain_summary_from_meta(meta)
        gata_hits = [
            f"{m.start() + 1}-{m.group(0)[:4]}..{m.group(0)[-4:]}-{m.end()}"
            for m in GATA_RE.finditer(live_seq)
        ]
        atro_hits = [
            f"{m.start() + 1}-{m.group(0)}-{m.end()}"
            for m in ATRO_RE.finditer(live_seq)
        ]
        hx_hits = [
            f"{m.start() + 1}-{m.group(0)}-{m.end()}"
            for m in HX_RE.finditer(live_seq)
        ]

        # Aligned coordinates from PANTHER 19.0 MSA when present in tree and sequences match
        col_coords: dict[str, str] = {}
        if an and live_seq and panther_seqs.get(tree.nodes[an].long_id) == live_seq:
            emb = embed_row(aln[an], live_seq)
            for cname, col in [
                ("c77_elm2", COL_ELM2_TRP),
                ("c163_sant_w1", COL_SANT_TRP1),
                ("c205_sant_w3", COL_SANT_TRP3),
                ("c291_gata_c4", COL_GATA_CYS4),
                ("c850_atro_a", COL_ATRO_ALA),
                ("c851_atro_l1", COL_ATRO_LEU1),
                ("c854_atro_l2", COL_ATRO_LEU2),
                ("c857_atro_y", COL_ATRO_TYR),
                ("c895_hx_h", COL_HX_MID),
            ]:
                aa = aln[an][col]
                pos, _ = emb[col]
                col_coords[cname] = "-" if aa == "-" or pos == 0 else f"{aa}{pos}"
        else:
            for cname in (
                "c77_elm2",
                "c163_sant_w1",
                "c205_sant_w3",
                "c291_gata_c4",
                "c850_atro_a",
                "c851_atro_l1",
                "c854_atro_l2",
                "c857_atro_y",
                "c895_hx_h",
            ):
                col_coords[cname] = "n/a"

        member_rows.append(
            {
                "accession": acc,
                "primary_accession": primary_acc,
                "status": status,
                "sv": str(sv) if sv is not None else "inactive",
                "gene": gene_label_from_meta(meta),
                "organism": meta.get("organism") or ("Danio rerio" if acc == "F6PDP0" else "-"),
                "subfamily": sf,
                "tree_ptn": ptn,
                "clade": clade_branch,
                "length": len(live_seq),
                "modules": "+".join(mods) if mods else "Atrophin-1_disordered_Cterm",
                "gata_motif": ",".join(gata_hits) or "-",
                "atro_box": ",".join(atro_hits) or "-",
                "hx_repeat": ",".join(hx_hits[:1]) or "-",
                "polyQ_8plus": "yes" if POLYQ_RE.search(live_seq) else "no",
                "RE_repeat_10plus": "yes" if RE_REPEAT_RE.search(live_seq) else "no",
                **col_coords,
                "uniprot_features": feat_str,
            }
        )

    # Write TSV
    tsv_path = OUT_DIR / "member_architectures.tsv"
    fieldnames = list(member_rows[0].keys())
    with tsv_path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        writer.writerows(member_rows)

    # Verify exact anchor & control residue coordinates on live sequences
    q9_seq = sc.get("Q9P2R6")
    p5_seq = sc.get("P54259")
    o3_seq = sc.get("O35126")
    q8_seq = sc.get("Q80TZ9")
    m9_seq = sc.get("M9PHT1")
    q0_seq = sc.get("Q09228")

    assert q9_seq[506:532] == "CRHCFTTTSKDWHHGGRENILLCTDC", q9_seq[506:532]
    assert q9_seq[1251:1259] == "ALRTLSEY", q9_seq[1251:1259]
    assert q8_seq[1243:1251] == "ALRTLSEY", q8_seq[1243:1251]
    assert p5_seq[881:889] == "ALRTLSEY", p5_seq[881:889]
    assert o3_seq[866:874] == "ALRTLSEY", o3_seq[866:874]
    assert m9_seq[1818:1826] == "ALRQLSEY", m9_seq[1818:1826]
    assert q0_seq[438:465] == "CHHCYGAESKDWHHANGLLLCTDCRLH", q0_seq[438:465]

    # Build RESULTS.md
    lines: list[str] = []
    lines.append("# PANTHER:PTHR13859 (`ATROPHIN-RELATED`) Non-Circular Sequence & Phylogenetic Survey")
    lines.append("")
    lines.append("## 1. Scope, Data Sources, and Non-Circularity")
    lines.append("")
    lines.append(
        "- **Sources**: PANTHER 19.0 `PTHR13859` phylogenetic tree (`PTN001015306`, 188 leaves across "
        "70 species and 12 subfamilies), 995-column family alignment, and live UniProtKB sequence/domain "
        "records (`SequenceCache` + stripped non-GO JSON metadata) for all **32 PANTHER 19.0 indexed "
        "accessions** in `.cache/panther/panther-members-19.0.tsv` plus the basal metazoan (*Trichoplax "
        "adhaerens*) outgroup `B3S020`."
    )
    lines.append(
        "- **Strict non-circularity**: Zero `*-goa.tsv` or QuickGO annotation files were read; all "
        "conclusions derive from primary amino-acid sequences, pinned UniProt sequence versions (`SV`), "
        "structural coordinates (`PDB:2YQK` human RERE SANT domain; `PDB:4XAI`/`PDB:4XAJ` TLX LBD--Atro-box "
        "crystal structures), and PANTHER tree topology."
    )
    lines.append(
        "- **Accession hygiene across the 32 indexed rows**: 28 rows are distinct active primary UniProtKB "
        "entries, 3 rows (`Q99495`, `Q99621`, `Q9UEK7`) are secondary accessions merged into human `ATN1` "
        "`P54259` (`SV 3`, 1190 aa), and 1 row (`F6PDP0`, *Danio rerio* `atn1` leaf `PTN001419645`, 1152 aa "
        "in PANTHER 19.0) is retired/deleted in current UniProtKB (`DELETED: Not part of a reference proteome`) "
        "and therefore excluded from live `representative_members` and `residue_sites` controls."
    )
    lines.append("")
    lines.append("## 2. Tree Partition and Architectural Regimes Across `PTHR13859`")
    lines.append("")
    lines.append(
        "The family root `PANTHER:PTN001015306` (`SPECIATION` at `Eukaryota`, 188 leaves) bifurcates into two "
        "deeply divergent branches:"
    )
    lines.append(
        "1. **`PANTHER:PTN002302860` (`Eumetazoa`, 58 leaves in 32 species)**: comprises 1 placozoan leaf "
        "(*Trichoplax adhaerens* `B3S020`, `PTN001015336`, retaining `BAH + ELM2 + SANT + GATA`) and "
        "**`PANTHER:PTN000355329` (`Bilateria`, `NCBITaxon:33213`, 57 leaves in 31 species)**. Inside Chordata, "
        "vertebrate duplication node `PANTHER:PTN001015309` separates full-length **`PTHR13859:SF12`** (`RERE` / "
        "Atrophin-2; clade `PTN002676590`, 21 leaves) from N-terminally truncated **`PTHR13859:SF9`** (`ATN1` / "
        "Atrophin-1; clade `PTN007627053`, 19 leaves), while 17 protostome and invertebrate chordate orthologs "
        "remain in **`PTHR13859:SF11`** (`GRUNGE, ISOFORM J`)."
    )
    lines.append(
        "2. **`PANTHER:PTN004444294` (`Viridiplantae`, 130 leaves in 38 species)**: comprises **48 basal/paraphyletic "
        "green-plant leaves assigned to ancestral `PTHR13859:SF11`** (including *Arabidopsis thaliana* `AT2G47820` "
        "`Q8GZA1`, leaf `PTN001419652`) plus **82 leaves across 9 wholly plant-specific daughter subfamilies** "
        "(`SF19` [4], `SF21` [9], `SF23` [5], `SF25` [4, incl. `F4HZC9`/`AT1G09040` and `Q8RX35`/`AT1G09050`], "
        "`SF27` [7], `SF31` [30, incl. `F4HYN6`/`AT1G55050` and `A0A2K1XZM6`], `SF32` [3], `SF33` [4], `SF34` "
        "[16, incl. `A0A2K1YMQ5`])."
    )
    lines.append("")
    lines.append("### Clade-Level Motif Conservation Across All 188 PANTHER 19.0 Tree Leaves")
    lines.append("")
    lines.append(
        "| Phylogenetic Clade | Leaves | ELM2 `W/Y/F` (col 77) | SANT `W1` (col 163) | SANT `W3` (col 205) | "
        "`GATA` `CXXC-X16..20-CXXC` | `GATA` `Cys4` (col 291) | Exact `Atro-box` (`AL..L..Y`) | Aligned `L..L..Y` (cols 851/854/857) | `HX` repeat (`H.H.H.H.H`) |"
    )
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for cname, label in [
        ("Vertebrate_SF12_RERE", "Vertebrate `SF12` (`RERE`, `PTN002676590`)"),
        ("Vertebrate_SF9_ATN1", "Vertebrate `SF9` (`ATN1`, `PTN007627053`)"),
        ("Invertebrate_Bilateria_SF11", "Invertebrate Bilateria `SF11` (`Gug`, `egl-27`, etc.)"),
        ("Basal_Eumetazoa_SF11", "Non-Bilateria Eumetazoa `SF11` (*Trichoplax* `B3S020`)"),
        ("Viridiplantae_all", "Viridiplantae (`PTN004444294`: plant `SF11` + `SF19..SF34`)"),
    ]:
        st = clade_stats[cname]
        n = st["n"]
        lines.append(
            f"| {label} | {n} | {st['elm2_arom_c77']}/{n} | {st['sant_w1_c163']}/{n} | "
            f"{st['sant_w3_c205']}/{n} | {st['gata_cxxc']}/{n} | {st['gata_c4_c291']}/{n} | "
            f"{st['atro_box_exact']}/{n} | {st['atro_LLY_aligned']}/{n} | {st['hx_repeat']}/{n} |"
        )
    lines.append("")
    lines.append("### Five Distinct Architectural Regimes")
    lines.append("")
    lines.append(
        "1. **Ancestral full-length metazoan corepressor (`BAH + ELM2 + SANT + GATA + PF03154 Atro-box/HX`) — "
        "Vertebrate `SF12` (`RERE`)**: Human `RERE` (`Q9P2R6` `SV 2`, 1566 aa) and mouse `Rere` (`Q80TZ9` `SV 3`, "
        "1558 aa) retain the complete N-terminal chromatin-modifying cassette (`BAH` 103-283, `ELM2` 284-387 with "
        "`W318` at col 77, `SANT` 391-443 [`PDB:2YQK`] with `W396`/`W438` at cols 163/205, and atypical `GATA` "
        "Zn finger `507-CRHCFTTTSKDWHHGGRENILLCTDC-532` with `C507`/`C510`/`C529`/`C532` [`C532` at col 291]) "
        "coupled to the C-terminal `PF03154` Atrophin-1 region containing the TLX-binding `Atro-box` "
        "(`1252-ALRTLSEY-1259` in `Q9P2R6`; `1244-ALRTLSEY-1251` in `Q80TZ9`), `RE` dipeptide repeats, and the "
        "`HX` repeat (`1424-HHHQHSHIHSHLHLHQ-1439` in `Q9P2R6`)."
    )
    lines.append(
        "2. **Vertebrate N-terminally truncated paralog (`PF03154 Atro-box/HX` without `BAH-ELM2-SANT-GATA`) — "
        "Vertebrate `SF9` (`ATN1`)**: Following chordate duplication `PTN001015309`, all 19 `SF9` leaves (`0/19` "
        "SANT `W1`, `0/19` SANT `W3`, `0/19` GATA `CXXC`) lost the entire N-terminal `BAH-ELM2-SANT-GATA` chromatin "
        "module. Human `ATN1` (`P54259` `SV 3`, 1190 aa) and mouse `Atn1` (`O35126` `SV 1`, 1175 aa) instead pair "
        "an N-terminal nuclear localization signal (`16-32`), caspase-3 cleavage site (`D109`), and polymorphic "
        "polyQ/proline-rich region with the conserved C-terminal `PF03154` corepressor region, retaining 100% "
        "sequence identity in the `Atro-box` (`882-ALRTLSEY-889` in `P54259`; `867-ALRTLSEY-874` in `O35126`; "
        "`19/19` `SF9` leaves) and the Zn2+/pH-sensitive "
        "`HX` repeat (`1049-HHHQHSHIHSHLHLHQ-1064` in `P54259`, mutated in CHEDDA syndrome, `PMID:30827498`)."
    )
    lines.append(
        "3. **Dipteran/arthropod `ELM2 + SANT + Atro-box` corepressor lacking `BAH` and `GATA` — Insect `SF11` "
        "(`Gug` / Atrophin)**: *Drosophila melanogaster* `Gug` (`M9PHT1` `SV 1`, 2007 aa) initiates directly "
        "with `ELM2` (`7-118`, `W49` at col 77) and `SANT` (`122-174`, `W127`/`W169` at cols 163/205), having "
        "secondarily lost N-terminal `BAH` and internal `GATA` (`N327` at col 291), while conserving the C-terminal "
        "`PF03154` `Atro-box` (`1819-ALRQLSEY-1826`, crystallized in complex with human and insect TLX LBDs in "
        "`PDB:4XAI` and `PDB:4XAJ`, `PMID:25691470`) and `HX`-like repeats."
    )
    lines.append(
        "4. **Nematode `BAH + ELM2 + SANT + GATA` coregulator with divergent C-terminus — *C. elegans* `SF11` "
        "(`egl-27`)**: *C. elegans* `egl-27` (`Q09228` `SV 2`, 1129 aa) retains all four ancestral N-terminal "
        "domains (`BAH` 87-223, `ELM2` 224-327 with `Y268` at col 77, `SANT` 332-384 with `W379` at col 205, and "
        "atypical `GATA` finger `439-CHHCYGAESKDWHHANGLLLCTDC-462` with `C439`/`C442`/`C459`/`C462` [`C462` at "
        "col 291]), followed by a Q/P/R/E-rich C-terminal tail that lacks the canonical `ALXXLXXY` TLX-binding "
        "`Atro-box` (`R1014`/`A1017` at cols 851/854) and `HX` repeat."
    )
    lines.append(
        "5. **Green-plant `DUF7952 + DUF7650` nuclear proteins (`PTN004444294`, 130 leaves across plant `SF11` "
        "and `SF19..SF34`)**: Viridiplantae members (`3/130` ELM2 col 77, `2/130` SANT `W3` col 205, `0/130` "
        "GATA `CXXC`, `0/130` aligned `Atro-box` `L..L..Y`, `0/130` `HX` repeat) lack `BAH`, `ELM2`, `GATA`, and `PF03154` "
        "Atrophin-1 homology, instead comprising a land-plant/chlorophyte `DUF7952` (`PF25826`/`IPR057712`, sharing "
        "only the homeodomain/SANT-like first-helix `W` at col 163 in `118/130` leaves) plus `DUF7650` "
        "(`PF24662`/`IPR056067`) architecture (`~805-924 aa`)."
    )
    lines.append("")
    lines.append("## 3. Subfamily Distribution Across PANTHER 19.0 Clades (PAINT Audit)")
    lines.append("")
    lines.append("| Subfamily | Official PANTHER 19.0 Label (`panther.obo`) | Total Leaves | `Bilateria` (`PTN000355329`) | Non-Bilat `Eumetazoa` | `Viridiplantae` (`PTN004444294`) |")
    lines.append("|---|---|---:|---:|---:|---:|")
    obo_labels = {
        "PTHR13859:SF9": "ATROPHIN-1",
        "PTHR13859:SF11": "GRUNGE, ISOFORM J",
        "PTHR13859:SF12": "ARGININE-GLUTAMIC ACID DIPEPTIDE REPEATS PROTEIN",
        "PTHR13859:SF19": "SANT DOMAIN-CONTAINING PROTEIN",
        "PTHR13859:SF21": "SANT DOMAIN-CONTAINING PROTEIN",
        "PTHR13859:SF23": "SANT DOMAIN-CONTAINING PROTEIN",
        "PTHR13859:SF25": "ARGININE-GLUTAMIC ACID DIPEPTIDE REPEAT PROTEIN",
        "PTHR13859:SF27": "HOMEOBOX-LIKE DOMAIN SUPERFAMILY PROTEIN",
        "PTHR13859:SF31": "ELM2 DOMAIN-CONTAINING PROTEIN",
        "PTHR13859:SF32": "ELM2 DOMAIN-CONTAINING PROTEIN",
        "PTHR13859:SF33": "SANT DOMAIN-CONTAINING PROTEIN",
        "PTHR13859:SF34": "SANT DOMAIN-CONTAINING PROTEIN",
    }
    for sf in sorted(sf_clade_table):
        c = sf_clade_table[sf]
        lines.append(
            f"| `{sf}` | `{obo_labels.get(sf, '-')}` | {c['total']} | {c['Bilateria']} | "
            f"{c['non_Bilateria_Eumetazoa']} | {c['Viridiplantae']} |"
        )
    lines.append("")
    lines.append(
        "- **PAINT consequence for `GO:0005634` (`nucleus`) at root `PTN001015306`**: `SOUND`. Supported by 11 "
        "experimental seeds spanning both `Bilateria` (`P54259`, `Q9P2R6`, `MGI:104725`, `MGI:2683486`, `RGD:61832`, "
        "`FBgn0010825`, `WBGene00001194`) and `Viridiplantae` (`AT1G09040`/`F4HZC9`, `AT1G09050`/`Q8RX35`, "
        "`AT1G55050`/`F4HYN6`, `AT2G47820`/`Q8GZA1`)."
    )
    lines.append(
        "- **PAINT consequence for `GO:0003714` (`transcription corepressor activity`) at root `PTN001015306`**: "
        "`TOO_DEEP`. All 4 experimental seeds (`FB:FBgn0010825`, `MGI:MGI:104725`, `MGI:MGI:2683486`, "
        "`UniProtKB:P54259`) — plus independently characterized *C. elegans* `egl-27` (`Q09228`) — reside inside "
        "`PANTHER:PTN000355329` (`Bilateria`, 57 leaves), whereas the 130-leaf `Viridiplantae` sister clade "
        "`PANTHER:PTN004444294` (`DUF7952 + DUF7650` proteins lacking `ELM2`, `GATA`, and `PF03154`/`Atro-box`) has "
        "zero experimental transcription-corepressor evidence. Moving the IBD via `MOVE_IBD` to `PANTHER:PTN000355329` "
        "(`NCBITaxon:33213` `Bilateria`) restricts propagation to bilaterian Atrophin/RERE/Gug/EGL-27 corepressors "
        "while excluding all 9 wholly plant subfamilies (`SF19`, `SF21`, `SF23`, `SF25`, `SF27`, `SF31`, `SF32`, "
        "`SF33`, `SF34`), the 48 paraphyletic plant `SF11` leaves (e.g. *A. thaliana* `Q8GZA1`), and uncharacterized "
        "placozoan `B3S020`."
    )
    lines.append("")
    lines.append("## 4. All 32 PANTHER 19.0 Indexed Members (+ Placozoan Outgroup `B3S020`)")
    lines.append("")
    lines.append(
        "| Accession (`SV`) | Status | Gene (`Organism`) | Subfamily | Clade (`PTN`) | Len | Modules | "
        "`c77` (ELM2) | `c163`/`c205` (SANT) | `GATA` (`c291`) | `Atro-box` (`c851`/`c854`/`c857`) | `HX` (`c895`) |"
    )
    lines.append("|---|---|---|---|---|---:|---|---|---|---|---|---|")
    for r in member_rows:
        acc_sv = f"`{r['accession']}` (`SV {r['sv']}`)" if r["sv"] != "inactive" else f"`{r['accession']}` (`inactive`)"
        sant_pair = f"`{r['c163_sant_w1']}`/`{r['c205_sant_w3']}`"
        gata_cell = f"`{r['gata_motif']}` (`{r['c291_gata_c4']}`)" if r["gata_motif"] != "-" else f"- (`{r['c291_gata_c4']}`)"
        atro_cell = (
            f"`{r['atro_box']}` (`{r['c851_atro_l1']}`/`{r['c854_atro_l2']}`/`{r['c857_atro_y']}`)"
            if r["atro_box"] != "-"
            else f"- (`{r['c851_atro_l1']}`/`{r['c854_atro_l2']}`/`{r['c857_atro_y']}`)"
        )
        hx_cell = f"`{r['hx_repeat']}` (`{r['c895_hx_h']}`)" if r["hx_repeat"] != "-" else f"- (`{r['c895_hx_h']}`)"
        lines.append(
            f"| {acc_sv} | {r['status']} | `{r['gene']}` (*{r['organism']}*) | `{r['subfamily']}` | "
            f"{r['clade']} (`{r['tree_ptn']}`) | {r['length']} | `{r['modules']}` | "
            f"`{r['c77_elm2']}` | {sant_pair} | {gata_cell} | {atro_cell} | {hx_cell} |"
        )
    lines.append("")
    lines.append("## 5. Pinned Anchor and Control Residue Coordinates (`Q9P2R6` `SV 2`)")
    lines.append("")
    lines.append(
        "- **`rere_atro_box_leucines`** (Anchor `UniProtKB:Q9P2R6` `SV 2`): `L1253` (MSA col 851) and `L1256` "
        "(MSA col 854) inside `1252-ALRTLSEY-1259` (`AL..L..Y`). Conserved in `Q80TZ9` (`SV 3`: `L1245`, `L1248`), "
        "`P54259` (`SV 3`: `L883`, `L886` in `882-ALRTLSEY-889`), `O35126` (`SV 1`: `L868`, `L871` in "
        "`867-ALRTLSEY-874`), `P54258` (`SV 1`: `L876`, `L879`), and *Drosophila* `Gug` `M9PHT1` (`SV 1`: `L1820`, "
        "`L1823` in `1819-ALRQLSEY-1826`, `PDB:4XAI`/`PDB:4XAJ`); substituted in *C. elegans* `egl-27` `Q09228` "
        "(`SV 2`: `R1014` at col 851, `A1017` at col 854) and *Arabidopsis* `Q8GZA1` (`SV 1`: `F740` at col 854) / "
        "`F4HZC9` (`SV 1`: `M799` at col 854)."
    )
    lines.append(
        "- **`rere_sant_helix3_trp`** (Anchor `UniProtKB:Q9P2R6` `SV 2`): `W438` (MSA col 205, window "
        f"`{window_at(q9_seq, 438)}`, SANT helix-3 hydrophobic-core Trp in `PDB:2YQK` alongside `W396` at col 163). "
        "Conserved across `ELM2-SANT` bilaterian corepressors (`Q80TZ9` `W438`, `M9PHT1` `W169`, `Q09228` `W379`); "
        "absent in N-terminally truncated vertebrate `ATN1` (`P54259` `P210`, `O35126` `P210`, `P54258` `P209`) and "
        "substituted by `K`/`S` in Viridiplantae `DUF7952` proteins (`Q8GZA1` `S193`, `F4HZC9` `K187`, `Q8RX35` `K187`, "
        "`F4HYN6` `K170`)."
    )
    lines.append(
        "- **`rere_gata_zn_cys`** (Anchor `UniProtKB:Q9P2R6` `SV 2`): `C507`, `C510`, `C529`, `C532` (`507-CRHCFTTTSKDWHHGGRENILLCTDC-532`, "
        "`C..C.{18}C..C`, with `C532` at MSA col 291). Conserved in vertebrate `SF12` (`Q80TZ9` `C507`/`C510`/`C529`/`C532`; "
        "`Q62901` `C506`/`C509`/`C528`/`C531`) and *C. elegans* `egl-27` `Q09228` (`SV 2`: `439-CHHCYGAESKDWHHANGLLLCTDC-462`, "
        "`C..C.{16}C..C`, with `C439`/`C442`/`C459`/`C462` and `C462` aligned at MSA col 291); lost in *Drosophila* `Gug` "
        "`M9PHT1` (`N327` at col 291), vertebrate `ATN1` (`P54259` `G319`, `O35126` `G321`), and Viridiplantae "
        "(`Q8GZA1` `A292`, `F4HZC9` `T287`)."
    )
    lines.append("")

    (OUT_DIR / "RESULTS.md").write_text("\n".join(lines) + "\n")
    print(f"Wrote {tsv_path} ({len(member_rows)} rows) and {OUT_DIR / 'RESULTS.md'}")


if __name__ == "__main__":
    main()
