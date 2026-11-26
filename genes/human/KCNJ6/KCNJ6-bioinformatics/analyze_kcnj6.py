# /// script
# requires-python = ">=3.11"
# dependencies = ["biopython>=1.83", "numpy", "requests", "pyyaml"]
# ///
"""Place KCNJ6 (GIRK2) disease variants on the protein and compute structural context.

Everything is fetched from primary resources at run time (UniProt, RCSB PDB, AlphaFold DB,
ClinVar, gnomAD) and cached under data/ (git-ignored). No result is hard-coded: if a
source is unreachable the corresponding block is reported as unavailable.

Run:  uv run analyze_kcnj6.py
Outputs: results/*.json, results/*.tsv  (RESULTS.md is written by hand from these).
"""
from __future__ import annotations

import json
import math
import sys
import time
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import requests
import yaml
from Bio import Align
from Bio.Align import substitution_matrices
from Bio.PDB import MMCIFParser, PPBuilder
from Bio.PDB.vectors import calc_dihedral

HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "results"
DATA.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

HUMAN = "P48051"
MOUSE = "P48542"
PARALOGS = {  # human Kir family members + bacterial reference
    "KCNJ3_GIRK1": "P48549", "KCNJ5_GIRK4": "P48544", "KCNJ9_GIRK3": "Q92806",
    "KCNJ2_Kir2.1": "P63252", "KCNJ11_Kir6.2": "Q14654", "KCNJ1_Kir1.1": "P48048",
    "KCNJ10_Kir4.1": "P78508",
}
ORTHOLOGS = {"mouse": "P48542", "rat": "P48550", "chicken_GIRK2?": None}
STRUCTURES = {
    # id: description. All are mouse GIRK2 (Kcnj6) constructs.
    "3SYA": "mouse GIRK2 + PIP2 (X-ray, 3.0 A), Whorton & MacKinnon 2011",
    "4KFM": "mouse GIRK2 + Gbeta1gamma2 + PIP2 + Na+ (X-ray, 3.45 A), Whorton & MacKinnon 2013",
    "3SYO": "mouse GIRK2 apo + Na+ (X-ray), Whorton & MacKinnon 2011",
}
# human-numbered residues whose distance to a site is reported in every subunit
PARTNERS = {171: [144, 147, 148, 150, 155, 157], 154: [148, 150, 155, 157], 152: [148, 150, 153]}
AA3 = {"ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E",
       "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F",
       "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"}


def get(url, name, binary=False, **kw):
    p = DATA / name
    if p.exists() and p.stat().st_size > 0:
        return p
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=120, **kw)
            if r.status_code == 200:
                p.write_bytes(r.content)
                return p
            err = f"HTTP {r.status_code}"
        except Exception as e:  # noqa: BLE001
            err = repr(e)
        time.sleep(2 * (attempt + 1))
    print(f"WARN could not fetch {url}: {err}", file=sys.stderr)
    return None


def fasta(acc):
    p = get(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", f"{acc}.fasta")
    if not p:
        return None
    return "".join(l.strip() for l in p.read_text().splitlines() if not l.startswith(">"))


def aligner():
    a = Align.PairwiseAligner()
    a.substitution_matrix = substitution_matrices.load("BLOSUM62")
    a.open_gap_score, a.extend_gap_score = -10, -0.5
    a.mode = "global"
    return a


def pos_map(a_seq, b_seq):
    """1-based map a position -> b position (None in gaps) from a global alignment."""
    aln = aligner().align(a_seq, b_seq)[0]
    m = {}
    for (a0, a1), (b0, b1) in zip(*aln.aligned):
        for i, j in zip(range(a0, a1), range(b0, b1)):
            m[i + 1] = j + 1
    ident = sum(1 for i, j in m.items() if a_seq[i - 1] == b_seq[j - 1])
    return m, ident / len(a_seq)


def uniprot_features(acc):
    p = get(f"https://rest.uniprot.org/uniprotkb/{acc}.json", f"{acc}.json")
    if not p:
        return []
    feats = []
    for f in json.loads(p.read_text()).get("features", []):
        loc = f["location"]
        feats.append({"type": f["type"], "start": loc["start"]["value"], "end": loc["end"]["value"],
                      "description": f.get("description", ""),
                      "evidence": sorted({e.get("evidenceCode", "") for e in f.get("evidences", [])})})
    return feats


def features_at(feats, pos):
    return [f"{f['type']}:{f['start']}-{f['end']}" + (f" ({f['description']})" if f["description"] else "")
            for f in feats if f["start"] <= pos <= f["end"]
            and f["type"] not in ("Chain", "Natural variant", "Mutagenesis")]


# ---------------------------------------------------------------- structures
def load_assembly(pdb_id):
    p = get(f"https://files.rcsb.org/download/{pdb_id}-assembly1.cif", f"{pdb_id}-assembly1.cif")
    if not p:
        return None
    return MMCIFParser(QUIET=True).get_structure(pdb_id, str(p))[0]


def chain_seq_map(chain, ref_seq):
    """Map structure residue numbers of a protein chain onto ref_seq positions by alignment."""
    res = [r for r in chain if r.id[0] == " " and r.get_resname() in AA3]
    if len(res) < 30:
        return None
    s = "".join(AA3[r.get_resname()] for r in res)
    a = aligner()
    a.mode = "local"
    aln = a.align(s, ref_seq)[0]
    m, ident, n = {}, 0, 0
    for (a0, a1), (b0, b1) in zip(*aln.aligned):
        for i, j in zip(range(a0, a1), range(b0, b1)):
            m[j + 1] = res[i]
            n += 1
            ident += s[i] == ref_seq[j]
    return m, (ident / n if n else 0), n


def pore_axis(maps, positions):
    """4-fold axis from centroids of equivalent CA atoms of the channel chains."""
    cents = []
    for pos in positions:
        pts = [m[pos]["CA"].coord for m in maps if pos in m and "CA" in m[pos]]
        if len(pts) == len(maps):
            cents.append(np.mean(pts, axis=0))
    cents = np.array(cents)
    c0 = cents.mean(axis=0)
    _, _, vt = np.linalg.svd(cents - c0)
    return c0, vt[0]


def dist_to_axis(pt, c0, d):
    v = pt - c0
    return float(np.linalg.norm(v - np.dot(v, d) * d)), float(np.dot(v, d))


def phi_psi(chain_residues, residue):
    idx = chain_residues.index(residue)
    try:
        prev, nxt = chain_residues[idx - 1], chain_residues[idx + 1]
        phi = calc_dihedral(prev["C"].get_vector(), residue["N"].get_vector(),
                            residue["CA"].get_vector(), residue["C"].get_vector())
        psi = calc_dihedral(residue["N"].get_vector(), residue["CA"].get_vector(),
                            residue["C"].get_vector(), nxt["N"].get_vector())
        return round(math.degrees(phi), 1), round(math.degrees(psi), 1)
    except Exception:  # noqa: BLE001
        return None, None


def analyse_structure(pdb_id, mouse_seq, h2m, human_seq, sites):
    model = load_assembly(pdb_id)
    if model is None:
        return {"pdb": pdb_id, "status": "unavailable"}
    chan, other = [], []
    for ch in model:
        r = chain_seq_map(ch, mouse_seq)
        if r and r[1] > 0.9 and r[2] > 150:
            chan.append((ch, r[0], r[1], r[2]))
        elif any(res.id[0] == " " for res in ch):
            other.append(ch)
    out = {"pdb": pdb_id, "description": STRUCTURES[pdb_id], "n_channel_chains": len(chan),
           "channel_chain_ids": [c[0].id for c in chan],
           "chain_identity_to_mouse_P48542": round(chan[0][2], 4) if chan else None,
           "other_protein_chains": [c.id for c in other]}
    if len(chan) != 4:
        out["status"] = f"expected 4 channel chains, found {len(chan)}"
        return out
    maps = [c[1] for c in chan]
    observed = sorted(set.intersection(*[set(m) for m in maps]))
    out["observed_mouse_range"] = [observed[0], observed[-1]]
    c0, d = pore_axis(maps, observed)
    # orient axis so that the selectivity filter (extracellular side) is at larger z than M2 end
    het = [(res, ch.id) for ch in model for res in ch if res.id[0] != " " and res.get_resname() != "HOH"]
    out["hetero_groups"] = dict(Counter(res.get_resname().strip() for res, _ in het))
    k_ions = [res for res, _ in het if res.get_resname().strip() == "K"]
    out["K_ions_on_axis"] = sorted(round(dist_to_axis(a.coord, c0, d)[1], 1)
                                   for res in k_ions for a in res if dist_to_axis(a.coord, c0, d)[0] < 2.0)
    all_atoms = [(a, ch.id, res) for ch in model for res in ch for a in res
                 if res.get_resname() != "HOH"]
    coords = np.array([a.coord for a, _, _ in all_atoms])
    rows = []
    for hpos in sites:
        mpos = h2m.get(hpos)
        row = {"human_pos": hpos, "human_aa": human_seq[hpos - 1], "mouse_pos": mpos,
               "mouse_aa": mouse_seq[mpos - 1] if mpos else None}
        if not mpos or mpos not in maps[0]:
            row["status"] = "not resolved in structure"
            rows.append(row)
            continue
        res = maps[0][mpos]
        row["structure_resname"] = AA3[res.get_resname()]
        row["structure_resnum"] = res.id[1]
        row["residue_matches_human"] = AA3[res.get_resname()] == human_seq[hpos - 1]
        ca = res["CA"].coord
        r_ax, z = dist_to_axis(ca, c0, d)
        row["CA_dist_to_pore_axis_A"] = round(r_ax, 2)
        row["axial_position_A"] = round(z, 2)
        side = [a for a in res if a.get_id() not in ("N", "C", "O", "CA")] or [res["CA"]]
        row["min_sidechain_dist_to_axis_A"] = round(min(dist_to_axis(a.coord, c0, d)[0] for a in side), 2)
        row["min_any_atom_dist_to_axis_A"] = round(min(dist_to_axis(a.coord, c0, d)[0] for a in res), 2)
        chres = [r for r in chan[0][0] if r.id[0] == " "]
        row["phi"], row["psi"] = phi_psi(chres, res)
        # contacts within 4.0 A of any atom of this residue
        contacts = defaultdict(lambda: 99.0)
        for a in res:
            dd = np.linalg.norm(coords - a.coord, axis=1)
            for k in np.where(dd < 4.0)[0]:
                b, bch, bres = all_atoms[k]
                if bres is res:
                    continue
                if bch == chan[0][0].id and bres.id[0] == " " and abs(bres.id[1] - res.id[1]) < 2:
                    continue
                if bres.id[0] == " ":
                    kind = "same_subunit" if bch == chan[0][0].id else (
                        "other_channel_subunit" if bch in out["channel_chain_ids"] else "partner_protein")
                    key = (kind, bch, f"{AA3.get(bres.get_resname(), bres.get_resname())}{bres.id[1]}")
                else:
                    key = ("ligand_or_ion", bch, f"{bres.get_resname().strip()}{bres.id[1]}")
                contacts[key] = min(contacts[key], float(dd[k]))
        row["inter_subunit_contacts"] = sorted(
            f"{k[2]}[{k[1]}]:{v:.1f}" for k, v in contacts.items() if k[0] == "other_channel_subunit")
        row["partner_contacts"] = sorted(
            f"{k[2]}[{k[1]}]:{v:.1f}" for k, v in contacts.items() if k[0] == "partner_protein")
        row["ligand_ion_contacts"] = sorted(
            f"{k[2]}:{v:.1f}" for k, v in contacts.items() if k[0] == "ligand_or_ion")
        row["n_same_subunit_contact_residues"] = sum(1 for k in contacts if k[0] == "same_subunit")
        # distances from this residue to named residues (human numbering) in each subunit
        pd = {}
        for partner in PARTNERS.get(hpos, []):
            mp = h2m[partner]
            for ci, m in enumerate(maps):
                if mp in m and not (ci == 0 and mp == mpos):
                    dmin = min(float(np.linalg.norm(a.coord - b.coord)) for a in res for b in m[mp])
                    pd[f"{human_seq[partner-1]}{partner}[{chan[ci][0].id}]"] = round(dmin, 1)
        row["dist_to_named_residues_A"] = pd
        # glycine: where would a side chain go? build a virtual CB from ideal backbone geometry
        if res.get_resname() == "GLY":
            n, cac, c = res["N"].coord, res["CA"].coord, res["C"].coord
            b, cv_ = cac - n, c - cac
            cb = -0.58273431 * np.cross(b, cv_) + 0.56802827 * b - 0.54067466 * cv_ + cac
            row["virtualCB_dist_to_axis_A"] = round(dist_to_axis(cb, c0, d)[0], 2)
            dd = np.linalg.norm(coords - cb, axis=1)
            near = {}
            for k in np.where(dd < 3.6)[0]:
                a2, bch, bres = all_atoms[k]
                if bres is res:
                    continue
                key = f"{AA3.get(bres.get_resname(), bres.get_resname().strip())}{bres.id[1]}[{bch}].{a2.get_id()}"
                near[key] = round(float(dd[k]), 1)
            row["atoms_within_3.6A_of_virtualCB"] = near
        # nearest K+ ion (any atom)
        if k_ions:
            row["min_dist_to_K_ion_A"] = round(min(
                float(np.linalg.norm(a.coord - ka.coord)) for a in res for kr in k_ions for ka in kr), 2)
        rows.append(row)
    out["sites"] = rows
    # residue-level landmarks along the axis for orientation
    marks = {}
    for label, hpos in (("filter_T152", 152), ("filter_G154", 154), ("filter_G156", 156),
                        ("M2_gate_F190?", 190), ("Gloop_M317?", 317)):
        mpos = h2m.get(hpos)
        if mpos in maps[0]:
            marks[f"{label}(mouse {mpos})"] = round(dist_to_axis(maps[0][mpos]["CA"].coord, c0, d)[1], 1)
    out["axial_landmarks_A"] = marks
    out["status"] = "ok"
    return out


# ---------------------------------------------------------------- variant resources
def clinvar():
    base = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
    p = get(base + "esearch.fcgi", "clinvar_ids.json",
            params={"db": "clinvar", "term": "KCNJ6[gene]", "retmode": "json", "retmax": 2000})
    if not p:
        return None
    ids = json.loads(p.read_text())["esearchresult"]["idlist"]
    recs = []
    for i in range(0, len(ids), 150):
        time.sleep(0.5)
        q = get(base + "esummary.fcgi", f"clinvar_sum_{i}.json",
                params={"db": "clinvar", "retmode": "json", "id": ",".join(ids[i:i + 150])})
        if not q:
            return None
        res = json.loads(q.read_text())["result"]
        for u in res["uids"]:
            r = res[u]
            genes = [g["symbol"] for g in r.get("genes", [])]
            recs.append({
                "variation_id": u, "accession": r.get("accession"), "title": r.get("title"),
                "type": r.get("obj_type"), "genes": genes,
                "protein_change": r.get("protein_change"),
                "classification": (r.get("germline_classification") or {}).get("description"),
                "review_status": (r.get("germline_classification") or {}).get("review_status"),
                "conditions": sorted({t.get("trait_name", "") for t in
                                      (r.get("germline_classification") or {}).get("trait_set", [])}),
                "consequence": r.get("molecular_consequence_list"),
            })
    return recs


def gnomad():
    q = """{gene(gene_symbol:"KCNJ6",reference_genome:GRCh38){
      canonical_transcript_id
      gnomad_constraint{pLI oe_lof oe_lof_lower oe_lof_upper oe_mis oe_mis_lower oe_mis_upper mis_z lof_z exp_mis obs_mis exp_lof obs_lof}
      variants(dataset:gnomad_r4){variant_id hgvsp hgvsc consequence transcript_id
        exome{ac an} genome{ac an}}}}"""
    p = DATA / "gnomad.json"
    if not p.exists():
        for attempt in range(4):
            try:
                r = requests.post("https://gnomad.broadinstitute.org/api", json={"query": q}, timeout=180)
                if r.status_code == 200 and "data" in r.json():
                    p.write_text(r.text)
                    break
            except Exception as e:  # noqa: BLE001
                print("WARN gnomAD", e, file=sys.stderr)
            time.sleep(5)
    if not p.exists():
        return None
    return json.loads(p.read_text())["data"]["gene"]


def alphafold(acc):
    p = get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}", f"af_{acc}.json")
    if not p:
        return None
    meta = json.loads(p.read_text())[0]
    c = get(meta["cifUrl"], f"af_{acc}.cif")
    if not c:
        return None
    model = MMCIFParser(QUIET=True).get_structure("af", str(c))[0]
    plddt = {res.id[1]: float(res["CA"].get_bfactor()) for ch in model for res in ch if "CA" in res}
    return {"model": meta.get("entryId") or meta.get("modelEntityId"),
            "version": meta.get("latestVersion"), "plddt": plddt}


THREE = {v.capitalize(): k for k, v in ((k, v) for k, v in
         {a: n for n, a in AA3.items()}.items())}


def parse_hgvsp(h):
    """p.Gly154Ser -> (154, 'G', 'S'); returns None for non-missense."""
    import re
    m = re.match(r"p\.([A-Z][a-z]{2})(\d+)([A-Z][a-z]{2})$", h or "")
    if not m:
        return None
    a, n, b = m.groups()
    a1, b1 = AA3.get(a.upper()), AA3.get(b.upper())
    if not a1 or not b1 or a1 == b1:
        return None
    return int(n), a1, b1


def region_of(pos, feats):
    for f in feats:
        if f["type"] in ("Transmembrane", "Intramembrane", "Topological domain") and f["start"] <= pos <= f["end"]:
            return f"{f['type']} {f['start']}-{f['end']}" + (f" {f['description']}" if f["description"] else "")
    return "unassigned"


def main():
    human, mouse = fasta(HUMAN), fasta(MOUSE)
    if not human or not mouse:
        sys.exit("cannot fetch UniProt sequences; nothing computed")
    feats = uniprot_features(HUMAN)
    variants = yaml.safe_load((HERE / "variants.yaml").read_text())["variants"]
    res = {"human_accession": HUMAN, "human_length": len(human), "mouse_accession": MOUSE,
           "mouse_length": len(mouse)}

    # 1. numbering: human vs mouse (all experimental structures are mouse GIRK2)
    h2m, ident = pos_map(human, mouse)
    offsets = Counter((h2m[i] - i) for i in h2m)
    diffs = [f"{human[i-1]}{i}->{mouse[j-1]}{j}" for i, j in sorted(h2m.items()) if human[i - 1] != mouse[j - 1]]
    res["human_mouse"] = {"identity_over_human": round(ident, 4), "offset_counts(mouse-human)": dict(offsets),
                          "unaligned_human_positions": [i for i in range(1, len(human) + 1) if i not in h2m],
                          "substitutions": diffs}

    # 2. reference-residue check + UniProt features for each literature variant
    sites = sorted({v["position"] for v in variants} | {148, 150, 152, 153, 154, 155, 156, 157, 182, 190})
    vrows = []
    for v in variants:
        p = v["position"]
        vrows.append({**{k: v[k] for k in ("hgvs_p", "hgvs_c", "position", "ref", "alt", "sources")},
                      "ref_matches_P48051": human[p - 1] == v["ref"],
                      "sequence_context": f"{human[p-6:p-1]}[{human[p-1]}]{human[p:p+5]}",
                      "mouse_equivalent": f"{mouse[h2m[p]-1]}{h2m[p]}",
                      "uniprot_features": features_at(feats, p)})
    res["literature_variants"] = vrows

    # 3. conservation across human Kir paralogs at the sites
    cons = {}
    para_seqs = {n: fasta(a) for n, a in PARALOGS.items()}
    for p in sites:
        col = {"KCNJ6_GIRK2": human[p - 1]}
        for n, s in para_seqs.items():
            if not s:
                col[n] = "NA"
                continue
            m, _ = pos_map(human, s)
            col[n] = f"{s[m[p]-1]}{m[p]}" if p in m else "-"
        cons[p] = col
    res["paralog_conservation"] = cons
    res["paralog_identity_to_KCNJ6"] = {n: round(pos_map(human, s)[1], 3) for n, s in para_seqs.items() if s}

    # 4. experimental structures
    res["structures"] = [analyse_structure(pid, mouse, h2m, human, sites) for pid in STRUCTURES]

    # 5. AlphaFold
    af = alphafold(HUMAN)
    if af:
        pl = af["plddt"]
        res["alphafold"] = {"model": af["model"], "version": af["version"],
                            "mean_plddt": round(float(np.mean(list(pl.values()))), 1),
                            "site_plddt": {p: pl.get(p) for p in sites},
                            "mean_plddt_by_region": {}}
        for f in feats:
            if f["type"] in ("Transmembrane", "Intramembrane", "Topological domain", "Region", "Motif"):
                vals = [pl[i] for i in range(f["start"], f["end"] + 1) if i in pl]
                res["alphafold"]["mean_plddt_by_region"][
                    f"{f['type']} {f['start']}-{f['end']} {f['description']}".strip()] = round(float(np.mean(vals)), 1)
    else:
        res["alphafold"] = "unavailable"

    # 6. ClinVar
    cv = clinvar()
    if cv is None:
        res["clinvar"] = "unavailable"
    else:
        # small variants named on the KCNJ6 transcript; large CNVs spanning many genes are excluded
        single = [r for r in cv if (r["title"] or "").startswith("NM_002240")]
        res["clinvar"] = {"n_records_any": len(cv), "n_on_NM_002240": len(single),
                          "classification_counts_on_NM_002240": dict(Counter(r["classification"] for r in single))}
        keep = [r for r in single if r["classification"] and any(
            k in r["classification"].lower() for k in ("pathogenic", "uncertain", "conflicting"))]
        res["clinvar"]["n_P_LP_VUS_conflicting_on_NM_002240"] = len(keep)
        with open(OUT / "clinvar_kcnj6.tsv", "w") as fh:
            fh.write("variation_id\taccession\ttitle\tprotein_change\tclassification\treview_status\tconditions\tregion\n")
            for r in sorted(keep, key=lambda r: r["title"] or ""):
                import re
                m = re.search(r"\(p\.([A-Za-z]{3})(\d+)", r["title"] or "")
                reg = region_of(int(m.group(2)), feats) if m else ""
                fh.write("\t".join(str(x) for x in (r["variation_id"], r["accession"], r["title"], r["protein_change"],
                                                     r["classification"], r["review_status"],
                                                     "; ".join(r["conditions"]), reg)) + "\n")
        plp = [r for r in single if r["classification"] and "pathogenic" in r["classification"].lower()
               and "conflicting" not in r["classification"].lower()]
        res["clinvar"]["pathogenic_or_likely_pathogenic_on_NM_002240"] = [
            {k: r[k] for k in ("accession", "title", "classification", "review_status", "conditions")} for r in plp]

    # 7. gnomAD constraint and positional distribution of missense variation
    g = gnomad()
    if g is None:
        res["gnomad"] = "unavailable"
    else:
        tx = g["canonical_transcript_id"]
        mis = []
        for v in g["variants"]:
            if v["consequence"] != "missense_variant" or v["transcript_id"] != tx:
                continue
            ph = parse_hgvsp(v["hgvsp"])
            if not ph:
                continue
            ac = sum((v[k] or {}).get("ac", 0) for k in ("exome", "genome"))
            if ac > 0:
                mis.append((ph[0], ph[1], ph[2], ac, v["variant_id"]))
        bad_ref = [m for m in mis if human[m[0] - 1] != m[1]]
        regions = [("N-terminal cytoplasmic 1-89", 1, 89), ("M1 90-114", 90, 114),
                   ("turret/extracellular 115-138", 115, 138), ("pore helix + filter 139-157", 139, 157),
                   ("extracellular 158-166", 158, 166), ("M2 167-188", 167, 188),
                   ("C-terminal cytoplasmic 189-423", 189, 423)]
        dist = {}
        for name, s, e in regions:
            pos = {m[0] for m in mis if s <= m[0] <= e}
            dist[name] = {"length": e - s + 1, "distinct_missense_variants": sum(1 for m in mis if s <= m[0] <= e),
                          "positions_with_missense": len(pos),
                          "fraction_positions_hit": round(len(pos) / (e - s + 1), 3),
                          "total_allele_count": sum(m[3] for m in mis if s <= m[0] <= e)}
        res["gnomad"] = {"dataset": "gnomad_r4", "canonical_transcript": tx,
                         "constraint": g["gnomad_constraint"],
                         "n_missense_variants_AC>0": len(mis),
                         "n_missense_with_reference_mismatch_to_P48051": len(bad_ref),
                         "missense_distribution": dist,
                         "missense_at_disease_positions": {
                             p: [f"{m[1]}{m[0]}{m[2]} AC={m[3]}" for m in mis if m[0] == p] for p in (152, 154, 171)},
                         "missense_in_filter_150_157": [f"{m[1]}{m[0]}{m[2]} AC={m[3]}" for m in mis if 150 <= m[0] <= 157]}
        with open(OUT / "gnomad_missense.tsv", "w") as fh:
            fh.write("position\tref\talt\tallele_count\tvariant_id\tregion\n")
            for m in sorted(mis):
                fh.write("\t".join(map(str, m)) + "\t" + region_of(m[0], feats) + "\n")

    (OUT / "kcnj6_variant_analysis.json").write_text(json.dumps(res, indent=1, default=str) + "\n")
    print(json.dumps(res, indent=1, default=str))


if __name__ == "__main__":
    main()
