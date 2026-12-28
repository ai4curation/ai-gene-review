#!/usr/bin/env python3
"""Feature map of human fast skeletal troponin C (TNNC2, UniProtKB:P02585).

Builds a per-residue map of the canonical 160-residue sequence from:
  * the UniProt flat file in the gene folder (EF-hand domains, Ca2+ ligands,
    secondary structure, natural variants, PTMs);
  * a PROSITE PS00018 (EF_HAND_1) scan of the sequence, done here;
  * PDBe SIFTS "best structures" (experimental coverage of P02585 itself);
  * the AlphaFold DB model (per-residue pLDDT);
  * interface and Ca2+-coordinating residues computed from experimental
    structures: PDB 7KAA (human TnC N-domain / TnI switch chimera with
    tirasemtiv, NMR) and PDB 1YTZ (chicken fast skeletal troponin core,
    Ca2+-activated, X-ray), the latter transferred to human numbering through a
    global pairwise alignment computed here;
  * a comparison of the four EF loops with human TNNC1 (P63316);
  * a Kyte-Doolittle hydropathy scan (no dedicated signal-peptide or TM
    predictor is run; the script says so in its output).

Nothing is hardcoded as a result: every number in feature_map.yaml and
RESULTS.md is computed from the downloaded inputs. Network is needed for
PDBe, RCSB, AlphaFold DB and UniProt; downloads are cached in ./cache.

Usage:  python3 tnnc2_feature_map.py
Requires: Python >= 3.9 and PyYAML.
"""
from __future__ import annotations

import json
import math
import re
import shlex
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache"
UNIPROT_FILE = HERE.parent / "TNNC2-uniprot.txt"
ACC = "P02585"
CONTACT_CUTOFF = 4.0  # heavy-atom distance, angstrom
CA_CUTOFF = 2.8  # Ca2+ - oxygen distance, angstrom

THREE2ONE = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M",
}
KD = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5, "Q": -3.5, "E": -3.5,
    "G": -0.4, "H": -3.2, "I": 4.5, "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8,
    "P": -1.6, "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}


def fetch(url: str, name: str) -> Path:
    CACHE.mkdir(exist_ok=True)
    path = CACHE / name
    if not path.exists() or path.stat().st_size == 0:
        req = urllib.request.Request(url, headers={"User-Agent": "feature-map-script"})
        with urllib.request.urlopen(req, timeout=120) as r:
            path.write_bytes(r.read())
    return path


# ---------------------------------------------------------------- UniProt
def parse_uniprot(path: Path):
    seq, feats, in_sq = "", [], False
    cur = None
    for line in path.read_text().splitlines():
        if line.startswith("SQ "):
            in_sq = True
            continue
        if in_sq:
            if line.startswith("//"):
                break
            seq += re.sub(r"\s", "", line)
            continue
        if line.startswith("FT   ") and not line.startswith("FT    "):
            m = re.match(r"FT   (\S+)\s+(\d+)(?:\.\.(\d+))?", line)
            if m:
                cur = {"type": m.group(1), "start": int(m.group(2)),
                       "end": int(m.group(3) or m.group(2)), "qual": ""}
                feats.append(cur)
        elif line.startswith("FT    ") and cur is not None:
            cur["qual"] += " " + line[5:].strip()
    for f in feats:
        q = f.pop("qual")
        for key in ("note", "ligand", "ligand_label", "evidence"):
            m = re.search(rf'/{key}="([^"]*)"', q)
            if m:
                f[key] = re.sub(r"\s+", " ", m.group(1))
    return seq, feats


# ---------------------------------------------------------------- mmCIF
def parse_loops(path: Path, wanted: tuple[str, ...]):
    """Minimal mmCIF reader for the loop_ (or key-value) categories we need."""
    out = {w: [] for w in wanted}
    lines = path.read_text().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("loop_"):
            i += 1
            cols = []
            while i < len(lines) and lines[i].startswith("_"):
                cols.append(lines[i].strip())
                i += 1
            cat = cols[0].split(".")[0] if cols else ""
            names = [c.split(".")[1] for c in cols]
            rows, buf = [], []
            while i < len(lines) and not lines[i].startswith(("loop_", "#", "_", "data_")):
                ln = lines[i]
                if ln.startswith(";"):
                    text = [ln[1:]]
                    i += 1
                    while not lines[i].startswith(";"):
                        text.append(lines[i])
                        i += 1
                    buf.append("".join(text))
                else:
                    if cat in wanted:
                        buf.extend(shlex.split(ln) if ('"' in ln or "'" in ln) and cat != "_atom_site" else ln.split())
                i += 1
                while len(buf) >= len(names) and names:
                    rows.append(dict(zip(names, buf[: len(names)])))
                    buf = buf[len(names):]
            if cat in wanted:
                out[cat].extend(rows)
            continue
        if line.startswith("_"):
            cat = line.split(".")[0]
            if cat in wanted:
                # key-value block (single-row category)
                row = {}
                while i < len(lines) and lines[i].startswith(cat + "."):
                    parts = lines[i].split(None, 1)
                    key = parts[0].split(".")[1]
                    if len(parts) > 1:
                        val = parts[1].strip().strip("'\"")
                        i += 1
                    else:
                        i += 1
                        text = [lines[i][1:]]
                        i += 1
                        while not lines[i].startswith(";"):
                            text.append(lines[i])
                            i += 1
                        i += 1
                        val = "".join(text)
                    row[key] = val
                out[cat].append(row)
                continue
        i += 1
    return out


def load_structure(pdb_id: str):
    path = fetch(f"https://files.rcsb.org/download/{pdb_id}.cif", f"{pdb_id}.cif")
    d = parse_loops(path, ("_atom_site", "_entity", "_entity_poly"))
    first_model = None
    atoms = []
    for a in d["_atom_site"]:
        model = a.get("pdbx_PDB_model_num", "1")
        if first_model is None:
            first_model = model
        if model != first_model or a["type_symbol"] == "H":
            continue
        atoms.append({
            "group": a["group_PDB"], "atom": a["label_atom_id"].strip('"'),
            "el": a["type_symbol"], "res": a["label_comp_id"],
            "chain": a["label_asym_id"], "auth_chain": a["auth_asym_id"],
            "entity": a["label_entity_id"],
            "seq": int(a["label_seq_id"]) if a["label_seq_id"] not in (".", "?") else None,
            "auth_seq": a["auth_seq_id"],
            "xyz": (float(a["Cartn_x"]), float(a["Cartn_y"]), float(a["Cartn_z"])),
        })
    ent = {e["id"]: e.get("pdbx_description", "") for e in d["_entity"]}
    poly = {p["entity_id"]: re.sub(r"\s", "", p.get("pdbx_seq_one_letter_code_can", ""))
            for p in d["_entity_poly"]}
    return atoms, ent, poly


def dist(a, b):
    return math.dist(a["xyz"], b["xyz"])


# ---------------------------------------------------------------- alignment
def needleman_wunsch(a: str, b: str, match=2, mismatch=-1, gap=-3):
    n, m = len(a), len(b)
    S = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        S[i][0] = i * gap
    for j in range(1, m + 1):
        S[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            S[i][j] = max(S[i - 1][j - 1] + (match if a[i - 1] == b[j - 1] else mismatch),
                          S[i - 1][j] + gap, S[i][j - 1] + gap)
    i, j, pairs = n, m, []
    while i > 0 and j > 0:
        if S[i][j] == S[i - 1][j - 1] + (match if a[i - 1] == b[j - 1] else mismatch):
            pairs.append((i, j))
            i, j = i - 1, j - 1
        elif S[i][j] == S[i - 1][j] + gap:
            i -= 1
        else:
            j -= 1
    pairs.reverse()
    ident = sum(1 for i, j in pairs if a[i - 1] == b[j - 1])
    return dict(pairs), ident, len(pairs)


def ranges(positions):
    out, positions = [], sorted(set(positions))
    for p in positions:
        if out and p == out[-1][1] + 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    return [f"{a}-{b}" if a != b else str(a) for a, b in out]


def main():
    seq, feats = parse_uniprot(UNIPROT_FILE)
    L = len(seq)
    per = {i: {"pos": i, "aa": seq[i - 1], "features": []} for i in range(1, L + 1)}
    features = []

    def add(kind, start, end, source, note=None, positions=None, **extra):
        rec = {"type": kind, "start": start, "end": end, "source": source}
        if note:
            rec["note"] = note
        if positions is not None:
            rec["positions"] = sorted(set(positions))
        rec.update(extra)
        features.append(rec)
        for p in (positions if positions is not None else range(start, end + 1)):
            if 1 <= p <= L:
                per[p]["features"].append(kind if not note else f"{kind}:{note}")

    # --- UniProt features
    for f in feats:
        t = f["type"]
        if t == "DOMAIN":
            add("domain", f["start"], f["end"], "UniProt FT DOMAIN (PROSITE-ProRule PRU00448)", f.get("note"))
        elif t == "BINDING":
            add("ca_ligand_uniprot", f["start"], f["end"], "UniProt FT BINDING (PROSITE-ProRule PRU00448)",
                f"Ca2+ site {f.get('ligand_label')}")
        elif t in ("HELIX", "STRAND"):
            add(t.lower() + "_7KAA", f["start"], f["end"], "UniProt FT (PDB 7KAA)")
        elif t == "VARIANT":
            add("variant", f["start"], f["end"], "UniProt FT VARIANT", f.get("note"))
        elif t in ("MOD_RES", "INIT_MET"):
            add(t.lower(), f["start"], f["end"], "UniProt FT " + t, f.get("note"))
    has_signal = any(f["type"] in ("SIGNAL", "TRANSIT") for f in feats)
    has_tm = any(f["type"] in ("TRANSMEM", "INTRAMEM") for f in feats)

    # --- PROSITE PS00018 scan
    ps00018 = re.compile(
        r"D[^W][DNS][^ILVFYW][DENSTG][DNQGHRK][^GP][LIVMC][DENQSTAGC].{2}[DE][LIVMFYW]")
    ef_loops = []
    for m in re.finditer(f"(?=({ps00018.pattern}))", seq):
        s = m.start() + 1
        ef_loops.append(s)
        add("ef_loop_PS00018", s, s + 11, "PROSITE PS00018 scan (this script)",
            f"12-residue loop, ligand positions 1,3,5,7,9,12 = {[s, s+2, s+4, s+6, s+8, s+11]}")

    # --- experimental structures of P02585 itself
    best = json.loads(fetch(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{ACC}",
                            "pdbe_best_structures.json").read_text())[ACC]
    covered = set()
    structures = []
    for b in best:
        structures.append({k: b[k] for k in ("pdb_id", "chain_id", "experimental_method",
                                               "resolution", "unp_start", "unp_end", "coverage")})
        covered.update(range(b["unp_start"], b["unp_end"] + 1))
        add("pdb_coverage", b["unp_start"], b["unp_end"], f"PDBe SIFTS best_structures ({b['pdb_id']})",
            f"{b['pdb_id']} chain {b['chain_id']} {b['experimental_method']}")

    # --- AlphaFold
    af = json.loads(fetch(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}", "alphafold.json").read_text())[0]
    af_pdb = fetch(af["pdbUrl"], "alphafold_model.pdb").read_text()
    plddt = {}
    for line in af_pdb.splitlines():
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            plddt[int(line[22:26])] = float(line[60:66])
    assert af["sequence"] == seq, "AlphaFold model sequence differs from UniProt canonical"
    for p, v in plddt.items():
        per[p]["plddt"] = v

    # --- 7KAA: human TnC(1-88)-TnI switch chimera + tirasemtiv
    b7 = next(b for b in best if b["pdb_id"] == "7kaa")
    off = b7["unp_start"] - b7["start"]  # label_seq -> UniProt numbering
    atoms, ent, poly = load_structure("7KAA")
    chim = [a for a in atoms if a["group"] == "ATOM"]
    lig = [a for a in atoms if a["group"] == "HETATM" and a["res"] not in ("HOH", "CA")]
    cas = [a for a in atoms if a["res"] == "CA" and a["group"] == "HETATM"]
    tnc_part = [a for a in chim if b7["start"] <= a["seq"] <= b7["end"]]
    rest = [a for a in chim if a["seq"] > b7["end"]]
    lig_names = sorted({a["res"] for a in lig})
    lig_contacts = sorted({a["seq"] + off for a in tnc_part for l in lig if dist(a, l) <= CONTACT_CUTOFF})
    # contacts of the TnC part with the fused non-TnC part, ignoring residues within 8 of the junction
    sw_contacts = sorted({a["seq"] + off for a in tnc_part for r in rest
                          if r["seq"] - b7["end"] > 8 and dist(a, r) <= CONTACT_CUTOFF})
    sw_partner = sorted({r["seq"] for a in tnc_part for r in rest
                         if r["seq"] - b7["end"] > 8 and dist(a, r) <= CONTACT_CUTOFF})
    ca7 = sorted({a["seq"] + off for a in tnc_part for c in cas if a["el"] == "O" and dist(a, c) <= CA_CUTOFF})
    if lig_contacts:
        add("ligand_contact_7KAA", min(lig_contacts), max(lig_contacts),
            "PDB 7KAA model 1, heavy atoms <= 4.0 A (this script)",
            f"contacts ligand {','.join(lig_names)} (tirasemtiv)", positions=lig_contacts)
    if sw_contacts:
        add("tni_switch_contact_7KAA", min(sw_contacts), max(sw_contacts),
            "PDB 7KAA model 1, heavy atoms <= 4.0 A (this script)",
            "contacts the fused troponin I switch segment", positions=sw_contacts)

    # --- 1YTZ: chicken fast skeletal troponin core, Ca2+-activated
    atoms, ent, poly = load_structure("1YTZ")
    tnc_ent = next(e for e, d in ent.items() if re.search(r"troponin C", d, re.I))
    chick = poly[tnc_ent]
    c2h, ident, npairs = needleman_wunsch(chick, seq)
    tnc_atoms = [a for a in atoms if a["entity"] == tnc_ent and a["group"] == "ATOM"]
    tnc_chain = tnc_atoms[0]["chain"]
    tnc_atoms = [a for a in tnc_atoms if a["chain"] == tnc_chain]
    partner = defaultdict(list)
    for a in atoms:
        if a["group"] == "ATOM" and a["entity"] != tnc_ent:
            partner[ent[a["entity"]]].append(a)
    interface_1ytz = {}
    for name, patoms in partner.items():
        # one copy of each partner: the chain with most contacts
        by_chain = defaultdict(lambda: (set(), set()))
        for a in tnc_atoms:
            for p in patoms:
                if abs(a["xyz"][0] - p["xyz"][0]) <= CONTACT_CUTOFF and dist(a, p) <= CONTACT_CUTOFF:
                    by_chain[p["chain"]][0].add(a["seq"])
                    by_chain[p["chain"]][1].add(int(p["auth_seq"]))
        if not by_chain:
            continue
        ch, (tres, pres) = max(by_chain.items(), key=lambda kv: len(kv[1][0]))
        human = sorted(c2h[s] for s in tres if s in c2h)
        interface_1ytz[name] = {"partner_chain": ch, "human_positions": human,
                                "partner_residues_author_numbering": ranges(pres)}
    ca_sites_1ytz = []
    ca_atoms_1ytz = []
    backbone_only = {}
    for c in [a for a in atoms if a["res"] == "CA" and a["group"] == "HETATM"]:
        lig_atoms = [a for a in tnc_atoms if a["el"] == "O" and dist(a, c) <= CA_CUTOFF]
        lig_res = sorted({(a["seq"], a["res"]) for a in lig_atoms})
        if lig_res:
            ca_sites_1ytz.append(sorted(c2h[s] for s, _ in lig_res if s in c2h))
            ca_atoms_1ytz.append(sorted(
                [{"position": c2h[a["seq"]], "residue_in_1YTZ": a["res"], "atom": a["atom"],
                  "kind": "backbone carbonyl" if a["atom"] == "O" else "side chain",
                  "distance": round(dist(a, c), 2)} for a in lig_atoms if a["seq"] in c2h],
                key=lambda x: (x["position"], x["atom"])))
            for seq_id, _ in lig_res:
                names = {a["atom"] for a in lig_atoms if a["seq"] == seq_id}
                if names == {"O"} and seq_id in c2h:
                    backbone_only[seq_id] = c
    ca_sites_1ytz.sort()
    ca_atoms_1ytz.sort(key=lambda site: site[0]["position"])
    # Residues that give only a backbone oxygen to Ca2+: where does the side chain point?
    side_chain_partners = []
    for seq_id, c in sorted(backbone_only.items()):
        sc = [a for a in tnc_atoms if a["seq"] == seq_id and a["el"] in ("O", "N")
              and a["atom"] not in ("N", "O", "OXT")]
        if not sc:
            continue
        partners = sorted(
            {(c2h[b["seq"]], b["res"], b["atom"], a["atom"], round(dist(a, b), 2))
             for a in sc for b in tnc_atoms
             if b["seq"] != seq_id and b["el"] in ("O", "N") and b["seq"] in c2h and dist(a, b) <= 3.2})
        side_chain_partners.append({
            "position": c2h[seq_id], "residue_in_1YTZ": sc[0]["res"],
            "side_chain_to_ca_min_distance": round(min(dist(a, c) for a in sc), 2),
            "polar_partners_within_3.2A": [
                {"position": p, "residue_in_1YTZ": r, "atom": at, "from_atom": fa, "distance": d}
                for p, r, at, fa, d in partners]})
    other_het = defaultdict(set)
    for h in [a for a in atoms if a["group"] == "HETATM" and a["res"] not in ("HOH", "CA")]:
        for a in tnc_atoms:
            if dist(a, h) <= CONTACT_CUTOFF and a["seq"] in c2h:
                other_het[h["res"]].add(c2h[a["seq"]])

    def tni_class(pos_set, pres):
        return pos_set

    for name, rec in interface_1ytz.items():
        key = "tni_contact_1YTZ" if re.search(r"troponin I", name, re.I) else (
            "tnt_contact_1YTZ" if re.search(r"troponin T", name, re.I) else "partner_contact_1YTZ")
        if rec["human_positions"]:
            add(key, min(rec["human_positions"]), max(rec["human_positions"]),
                "PDB 1YTZ (chicken, by alignment), heavy atoms <= 4.0 A (this script)",
                f"contacts {name}", positions=rec["human_positions"])
    for i, site in enumerate(ca_sites_1ytz, 1):
        if site:
            add("ca_ligand_1YTZ", min(site), max(site),
                "PDB 1YTZ (chicken, by alignment), Ca-O <= 2.8 A (this script)",
                f"Ca2+ ion {i}", positions=site)

    # --- TNNC1 comparison of EF loops
    t1 = fetch("https://rest.uniprot.org/uniprotkb/P63316.fasta", "P63316.fasta").read_text()
    tnnc1 = "".join(t1.splitlines()[1:])
    h2c1, ident1, n1 = needleman_wunsch(seq, tnnc1)
    loops_cmp = []
    for f in [x for x in feats if x["type"] == "DOMAIN"]:
        lig = [b["start"] for b in feats if b["type"] == "BINDING" and f["start"] <= b["start"] <= f["end"]]
        s = min(lig)
        loop2 = seq[s - 1: s + 11]
        loop1 = "".join(tnnc1[h2c1[p] - 1] if p in h2c1 else "-" for p in range(s, s + 12))
        loops_cmp.append({"ef_hand": f.get("note"), "TNNC2_loop": f"{s}-{s+11} {loop2}",
                          "TNNC1_aligned": loop1,
                          "TNNC1_matches_PS00018": bool(ps00018.fullmatch(loop1 + "X" * 0) or ps00018.match(loop1 + tnnc1[h2c1.get(s + 12, 1) - 1]))})

    # --- hydropathy
    w = 19
    kd = [sum(KD[a] for a in seq[i: i + w]) / w for i in range(L - w + 1)]
    kd_max = max(kd)
    kd_pos = kd.index(kd_max) + 1
    nterm_h = max(sum(KD[a] for a in seq[i: i + 8]) / 8 for i in range(0, 25))

    # --- write outputs
    out = {
        "protein": {"accession": f"UniProtKB:{ACC}", "gene": "TNNC2", "length": L,
                    "numbering": "UniProt canonical sequence P02585 (sequence version 2), Met1 = 1",
                    "sequence": seq},
        "experimental_structures_of_P02585": structures,
        "experimental_coverage": {"residues": ranges(covered), "fraction": round(len(covered) / L, 3)},
        "alphafold": {"model": af["modelEntityId"], "version": af["latestVersion"],
                      "mean_plddt": round(sum(plddt.values()) / len(plddt), 1),
                      "residues_plddt_below_70": ranges([p for p, v in plddt.items() if v < 70]),
                      "residues_plddt_90_or_more": ranges([p for p, v in plddt.items() if v >= 90])},
        "homolog_structure": {"pdb": "1YTZ", "tnc_entity": ent[tnc_ent],
                              "alignment_to_human": {"identical": ident, "aligned": npairs,
                                                     "chicken_length": len(chick), "human_length": L},
                              "interfaces": interface_1ytz,
                              "ca_ligand_positions_human": ca_sites_1ytz,
                              "ca_ligand_atoms": ca_atoms_1ytz,
                              "backbone_only_ligands_side_chain_partners": side_chain_partners,
                              "other_hetero_contacts_human": {k: sorted(v) for k, v in other_het.items()}},
        "structure_7KAA": {"ligands": lig_names, "ligand_contacts": lig_contacts,
                           "tni_switch_contacts": sw_contacts,
                           "fused_segment_label_seq_in_contact": ranges(sw_partner),
                           "ca_ligand_positions": ca7},
        "ef_loop_comparison_with_TNNC1": {"identity": f"{ident1}/{n1}", "loops": loops_cmp},
        "topology": {"uniprot_signal_or_transit_feature": has_signal,
                     "uniprot_transmembrane_feature": has_tm,
                     "kyte_doolittle_window": w, "max_mean_hydropathy": round(kd_max, 2),
                     "max_window_start": kd_pos,
                     "n_terminal_max_8mer_hydropathy_first_32": round(nterm_h, 2),
                     "note": "Kyte-Doolittle 19-residue means above about 1.6 suggest a TM helix. "
                             "No dedicated signal-peptide or TM predictor was run."},
        "features": features,
        "per_residue": [
            {"pos": r["pos"], "aa": r["aa"], "plddt": r.get("plddt"),
             "pdb_7KAA": r["pos"] in covered, "features": r["features"]}
            for r in per.values()],
    }
    (HERE / "feature_map.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=200))
    print(yaml.safe_dump({k: v for k, v in out.items() if k not in ("features", "per_residue", "protein")},
                         sort_keys=False, width=160))
    print("PS00018 loop starts:", ef_loops)
    return 0


if __name__ == "__main__":
    sys.exit(main())
