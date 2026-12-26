#!/usr/bin/env python3
"""Residue-level feature map of human RORC (UniProtKB:P51449, canonical isoform 1).

Everything is derived at run time from public records; nothing is hardcoded
except the accession, the PDB entries chosen for contact analysis and the
contact cutoff. Outputs (written next to this script):

  results/feature_map.yaml      per-feature table (canonical numbering, plus isoform 2)
  results/residue_table.tsv     one row per residue (deterministic pipeline output)
  results/summary.md            the tables quoted in RESULTS.md

Run: python3 feature_map.py   (standard library only; needs HTTPS access to
rest.uniprot.org, www.ebi.ac.uk, alphafold.ebi.ac.uk and files.rcsb.org)
"""
from __future__ import annotations

import json
import math
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

ACC = "P51449"
HERE = Path(__file__).parent
DATA = HERE / "data"
OUT = HERE / "results"
CUTOFF = 4.0  # heavy-atom distance (angstrom) for a contact
# LBD structures used for contact analysis: (pdb id, why)
CONTACT_ENTRIES = {
    "3L0L": "LBD + 25-hydroxycholesterol (agonist) + NCOA2/SRC2 LXXLL peptide",
    "3B0W": "LBD + digoxin (inverse agonist/antagonist)",
}
# Residues the literature singles out, checked against both functional surfaces so that a
# variant is never described as "near the coactivator site" without a measured distance.
# (position, label, why) in canonical isoform-1 numbering.
QUERY_RESIDUES = [
    (38, "S38L / S17L", "IMD42 patient missense in the first C4 zinc finger (UniProt VARIANT)"),
    (45, "V45F / V24F", "patient missense in the DNA-binding domain"),
    (381, "K381I / K360I", "the one patient missense in the ligand-binding domain"),
    (327, "A327F", "UniProt mutagenesis: abolishes constitutive activity"),
    (378, "F378Q", "UniProt mutagenesis: abolishes constitutive activity"),
    (397, "I397N", "UniProt mutagenesis: nearly abolishes constitutive activity"),
    (336, "K336", "known coactivator-groove residue, included as a positive control"),
    (353, "L353", "known coactivator-groove residue, included as a positive control"),
    (501, "L501", "AF-2 helix residue, included as a positive control"),
]

THREE = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E",
    "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F",
    "PRO": "P", "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V", "MSE": "M",
}
KD = dict(A=1.8, R=-4.5, N=-3.5, D=-3.5, C=2.5, Q=-3.5, E=-3.5, G=-0.4, H=-3.2, I=4.5, L=3.8,
          K=-3.9, M=1.9, F=2.8, P=-1.6, S=-0.8, T=-0.7, W=-0.9, Y=-1.3, V=4.2)


def fetch(url: str, name: str) -> bytes:
    DATA.mkdir(exist_ok=True)
    path = DATA / name
    if not path.exists():
        req = urllib.request.Request(url, headers={"User-Agent": "feature-map-script"})
        with urllib.request.urlopen(req, timeout=120) as fh:
            path.write_bytes(fh.read())
    return path.read_bytes()


def ranges(positions):
    """Collapse a sorted list of ints into [start, end] ranges."""
    out, start, prev = [], None, None
    for p in sorted(positions):
        if start is None:
            start = prev = p
        elif p == prev + 1:
            prev = p
        else:
            out.append([start, prev]); start = prev = p
    if start is not None:
        out.append([start, prev])
    return out


def parse_pdb(text: str):
    atoms = []
    for line in text.splitlines():
        rec = line[:6].strip()
        if rec == "ENDMDL":
            break
        if rec not in ("ATOM", "HETATM"):
            continue
        if line[16] not in (" ", "A"):
            continue
        elem = line[76:78].strip() or line[12:16].strip()[0]
        if elem == "H":
            continue
        atoms.append(dict(rec=rec, name=line[12:16].strip(), res=line[17:20].strip(), chain=line[21],
                          num=int(line[22:26]), x=float(line[30:38]), y=float(line[38:46]),
                          z=float(line[46:54]), b=float(line[60:66])))
    return atoms


def contacts(protein_atoms, partner_atoms):
    hit = set()
    for a in protein_atoms:
        for b in partner_atoms:
            if abs(a["x"] - b["x"]) > CUTOFF or abs(a["y"] - b["y"]) > CUTOFF:
                continue
            if math.dist((a["x"], a["y"], a["z"]), (b["x"], b["y"], b["z"])) <= CUTOFF:
                hit.add(a["num"]); break
    return sorted(hit)


def main() -> int:
    OUT.mkdir(exist_ok=True)
    up = json.loads(fetch(f"https://rest.uniprot.org/uniprotkb/{ACC}.json", f"{ACC}.json"))
    seq = up["sequence"]["value"]
    n = len(seq)
    fmap = {"accession": ACC, "entry_version": up["entryAudit"]["entryVersion"],
            "sequence_version": up["entryAudit"]["sequenceVersion"], "length": n,
            "numbering": "canonical isoform 1 (P51449-1, RORgamma)"}

    # --- isoform 2 (RORgammaT) offset, derived from the VAR_SEQ features -------------
    varseq = [f for f in up["features"] if f["type"] == "Alternative sequence"]
    missing = [f for f in varseq if not f.get("alternativeSequence", {}).get("alternativeSequences")]
    offset = sum(f["location"]["end"]["value"] - f["location"]["start"]["value"] + 1 for f in missing)
    fmap["isoform_2"] = {
        "id": f"{ACC}-2", "name": "RORgammaT",
        "differences": [{"start": f["location"]["start"]["value"], "end": f["location"]["end"]["value"],
                         "change": f["description"]} for f in varseq],
        "numbering_offset": -offset,
        "note": f"isoform-2 residue = canonical residue - {offset} (for canonical residues after the "
                f"alternative N-terminus)",
    }

    # --- UniProt features -------------------------------------------------------------
    keep = {"Domain", "DNA binding", "Zinc finger", "Region", "Motif", "Compositional bias", "Binding site",
            "Active site", "Site", "Transmembrane", "Signal", "Transit peptide", "Modified residue",
            "Cross-link", "Disulfide bond", "Natural variant", "Mutagenesis", "Topological domain",
            "Intramembrane", "Coiled coil"}
    feats = []
    for f in up["features"]:
        if f["type"] not in keep:
            continue
        ev = sorted({e.get("evidenceCode", "") + ("|" + e["source"] + ":" + e["id"] if e.get("id") else "")
                     for e in f.get("evidences", [])})
        feats.append({"type": f["type"], "start": f["location"]["start"]["value"],
                      "end": f["location"]["end"]["value"], "description": f.get("description", ""),
                      "evidence": ev})
    fmap["uniprot_features"] = feats
    present = {f["type"] for f in feats}
    fmap["absent_feature_types"] = sorted(
        {"Active site", "Binding site", "Transmembrane", "Signal", "Transit peptide", "Modified residue"} - present)

    # --- zinc-coordinating cysteines: every Cys inside the two C4 zinc fingers ---------
    zf = [f for f in feats if f["type"] == "Zinc finger"]
    fmap["zinc_finger_cysteines"] = [
        {"finger": f"{f['start']}-{f['end']}",
         "cysteines": [i for i in range(f["start"], f["end"] + 1) if seq[i - 1] == "C"]} for f in zf]

    # --- InterPro member-database matches ----------------------------------------------
    ipr = json.loads(fetch(f"https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{ACC}?page_size=100",
                           "interpro.json"))
    matches = []
    for r in ipr["results"]:
        md = r["metadata"]
        for prot in r["proteins"]:
            for loc in prot["entry_protein_locations"]:
                for frag in loc["fragments"]:
                    matches.append({"db": md["source_database"], "id": md["accession"], "name": md["name"],
                                    "type": md["type"], "start": frag["start"], "end": frag["end"]})
    fmap["interpro_matches"] = sorted(matches, key=lambda m: (m["start"], m["db"], m["id"]))

    # --- experimental structure coverage from the UniProt PDB cross-references ----------
    cov = [0] * (n + 1)
    pdbs = []
    for x in up["uniProtKBCrossReferences"]:
        if x["database"] != "PDB":
            continue
        props = {p["key"]: p["value"] for p in x["properties"]}
        spans = set()
        for part in props.get("Chains", "").split(","):
            if "=" in part:
                s, e = part.split("=")[1].strip().split("-")
                spans.add((int(s), int(e)))
        for s, e in spans:
            for i in range(s, e + 1):
                cov[i] += 1
        pdbs.append({"id": x["id"], "method": props.get("Method"), "resolution": props.get("Resolution"),
                     "chains": props.get("Chains")})
    covered = [i for i in range(1, n + 1) if cov[i]]
    fmap["experimental_structures"] = {
        "n_pdb_entries": len(pdbs), "methods": sorted({p["method"] for p in pdbs}),
        "covered_ranges": ranges(covered), "covered_fraction": round(len(covered) / n, 3),
        "uncovered_ranges": ranges([i for i in range(1, n + 1) if not cov[i]]),
        "note": "construct ranges from UniProt PDB cross-references; not every residue of a construct is ordered",
    }

    # --- AlphaFold pLDDT ----------------------------------------------------------------
    afmeta = json.loads(fetch(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}", "alphafold_meta.json"))[0]
    af = parse_pdb(fetch(afmeta["pdbUrl"], "alphafold.pdb").decode())
    plddt = {a["num"]: a["b"] for a in af if a["name"] == "CA"}
    bands = {"very_high_ge90": [i for i, v in plddt.items() if v >= 90],
             "confident_70_90": [i for i, v in plddt.items() if 70 <= v < 90],
             "low_50_70": [i for i, v in plddt.items() if 50 <= v < 70],
             "very_low_lt50": [i for i, v in plddt.items() if v < 50]}
    fmap["alphafold"] = {"model": afmeta["pdbUrl"].rsplit("/", 1)[-1], "residues_modelled": len(plddt),
                         "mean_plddt": round(sum(plddt.values()) / len(plddt), 1),
                         "bands": {k: {"n": len(v), "ranges": ranges(v)} for k, v in bands.items()}}

    # --- ligand / coactivator contact residues from crystal structures -------------------
    contact_sets, contact_report = defaultdict(set), []
    for pid, why in CONTACT_ENTRIES.items():
        atoms = parse_pdb(fetch(f"https://files.rcsb.org/download/{pid}.pdb", f"{pid}.pdb").decode())
        chain_a = [a for a in atoms if a["rec"] == "ATOM" and a["chain"] == "A"]
        # numbering check: residue names in chain A must match the UniProt sequence at the same number
        ca = {a["num"]: a["res"] for a in chain_a if a["name"] == "CA"}
        agree = sum(1 for num, res in ca.items() if 1 <= num <= n and THREE.get(res) == seq[num - 1])
        entry = {"pdb": pid, "content": why, "chain": "A", "residues_observed": len(ca),
                 "first": min(ca), "last": max(ca), "numbering_matches_uniprot": f"{agree}/{len(ca)}"}
        if agree / len(ca) < 0.95:
            entry["skipped"] = "author numbering does not match UniProt numbering"
            contact_report.append(entry); continue
        hets = defaultdict(list)
        for a in atoms:
            if a["rec"] == "HETATM" and a["res"] != "HOH":
                hets[(a["res"], a["chain"], a["num"])].append(a)
        ligs = []
        for (res, chain, num), latoms in sorted(hets.items()):
            if len(latoms) < 10:
                continue  # ions, small buffer molecules
            c = contacts(chain_a, latoms)
            if c:
                ligs.append({"ligand": res, "ligand_chain": chain, "n_atoms": len(latoms), "contact_residues": c,
                             "labels": [f"{seq[i-1]}{i}" for i in c]})
                contact_sets[f"ligand:{res}"].update(c)
        entry["ligands"] = ligs
        peptides = []
        for chain in sorted({a["chain"] for a in atoms if a["rec"] == "ATOM"} - {"A"}):
            patoms = [a for a in atoms if a["rec"] == "ATOM" and a["chain"] == chain]
            nres = len({a["num"] for a in patoms})
            if nres > 40:
                continue  # another LBD copy, not a peptide
            c = contacts(chain_a, patoms)
            if c:
                peptides.append({"peptide_chain": chain, "n_residues": nres, "contact_residues": c,
                                 "labels": [f"{seq[i-1]}{i}" for i in c]})
                contact_sets["coactivator_peptide"].update(c)
        entry["peptides"] = peptides
        contact_report.append(entry)
    fmap["structure_contacts"] = {"cutoff_angstrom": CUTOFF, "entries": contact_report}

    # --- distance of named residues to each functional surface, measured not assumed --------
    # Uses 3L0L, the only entry here with both an agonist and a coactivator peptide bound.
    probe = []
    atoms = parse_pdb(fetch("https://files.rcsb.org/download/3L0L.pdb", "3L0L.pdb").decode())
    chain_a = {}
    for a in atoms:
        if a["rec"] == "ATOM" and a["chain"] == "A":
            chain_a.setdefault(a["num"], []).append(a)
    ligand = [a for a in atoms if a["rec"] == "HETATM" and a["res"] == "HC3" and a["chain"] == "A"]
    peptide = [a for a in atoms if a["rec"] == "ATOM" and a["chain"] == "C"]

    def nearest(group, other):
        if not group or not other:
            return None
        return round(min(math.dist((x["x"], x["y"], x["z"]), (y["x"], y["y"], y["z"]))
                         for x in group for y in other), 1)

    for pos, label, why in QUERY_RESIDUES:
        group = chain_a.get(pos)
        entry = {"position": pos, "label": label, "why": why,
                 "residue": seq[pos - 1] if pos <= n else None}
        if not group:
            entry["observed_in_3L0L"] = False
            entry["note"] = "outside the crystallised construct (3L0L covers 261-507); no distance measurable"
        else:
            d_lig = nearest(group, ligand)
            d_pep = nearest(group, peptide)
            entry.update({"observed_in_3L0L": True, "distance_to_agonist_angstrom": d_lig,
                          "distance_to_coactivator_peptide_angstrom": d_pep,
                          "in_ligand_pocket": bool(d_lig is not None and d_lig <= CUTOFF),
                          "in_coactivator_groove": bool(d_pep is not None and d_pep <= CUTOFF)})
            if not entry["in_ligand_pocket"] and not entry["in_coactivator_groove"]:
                # what it does touch instead: closest other residues of chain A
                side = [a for a in group if a["name"] not in ("N", "CA", "C", "O")] or group
                near = []
                for num, other in chain_a.items():
                    if abs(num - pos) < 2:
                        continue
                    d = nearest(side, other)
                    if d is not None and d <= 4.0:
                        near.append((d, f"{seq[num-1]}{num}"))
                entry["nearest_protein_contacts"] = [f"{lab} {d} A" for d, lab in sorted(near)[:6]]
        probe.append(entry)
    fmap["named_residue_locations"] = {
        "structure": "3L0L", "agonist": "HC3 (25-hydroxycholesterol)",
        "coactivator_peptide": "chain C (NCOA2/SRC-2 LXXLL peptide)",
        "cutoff_angstrom": CUTOFF, "residues": probe,
        "note": "Distances are minimum heavy-atom distances. A residue in neither site is not "
                "thereby unimportant: see its nearest_protein_contacts.",
    }

    # --- hydropathy scan as an independent check for TM segments -------------------------
    w = 19
    kd = [sum(KD[c] for c in seq[i:i + w]) / w for i in range(n - w + 1)]
    fmap["hydropathy_scan"] = {"scale": "Kyte-Doolittle", "window": w, "max_mean": round(max(kd), 2),
                               "max_window_start": kd.index(max(kd)) + 1, "tm_threshold": 1.6,
                               "windows_above_threshold": sum(1 for v in kd if v >= 1.6)}

    # --- write outputs -------------------------------------------------------------------
    def dump(obj, ind=0):
        sp = "  " * ind
        lines = []
        if isinstance(obj, dict):
            for k, v in obj.items():
                if isinstance(v, (dict, list)) and v:
                    if isinstance(v, list) and all(not isinstance(i, (dict, list)) for i in v):
                        lines.append(f"{sp}{k}: {json.dumps(v)}")
                    elif isinstance(v, list) and all(isinstance(i, list) for i in v):
                        lines.append(f"{sp}{k}: {json.dumps(v)}")
                    else:
                        lines.append(f"{sp}{k}:"); lines += dump(v, ind + 1)
                else:
                    lines.append(f"{sp}{k}: {json.dumps(v)}")
        else:
            for item in obj:
                sub = dump(item, ind + 1)
                sub[0] = sp + "- " + sub[0].lstrip()
                lines += sub
        return lines

    (OUT / "feature_map.yaml").write_text(
        "# generated by feature_map.py; do not edit by hand\n" + "\n".join(dump(fmap)) + "\n")

    dom = {}
    for f in feats:
        if f["type"] in ("Domain", "DNA binding", "Zinc finger", "Region", "Motif"):
            for i in range(f["start"], f["end"] + 1):
                dom.setdefault(i, []).append(f"{f['type']}:{f['description']}")
    rows = ["pos\taa\tisoform2_pos\tuniprot_features\tn_pdb_constructs\tAF_pLDDT\tcontacts"]
    for i in range(1, n + 1):
        iso2 = i - offset if i > max(f["location"]["end"]["value"] for f in varseq) else ""
        cs = ";".join(k for k, v in sorted(contact_sets.items()) if i in v)
        rows.append(f"{i}\t{seq[i-1]}\t{iso2}\t{'|'.join(dom.get(i, []))}\t{cov[i]}\t{plddt.get(i, '')}\t{cs}")
    (OUT / "residue_table.tsv").write_text("\n".join(rows) + "\n")

    md = [f"UniProtKB:{ACC} entry version {fmap['entry_version']}, sequence version {fmap['sequence_version']}, "
          f"{n} aa. Isoform 2 (RORgammaT) numbering = canonical - {offset}.", "",
          "| Feature | Canonical range | Source |", "|---|---|---|"]
    for f in feats:
        if f["type"] in ("Natural variant", "Mutagenesis", "Compositional bias"):
            continue
        md.append(f"| {f['type']}: {f['description'] or '-'} | {f['start']}-{f['end']} | UniProt "
                  f"{', '.join(f['evidence']) or 'no evidence tag'} |")
    for z in fmap["zinc_finger_cysteines"]:
        md.append(f"| Cys in C4 zinc finger {z['finger']} | {', '.join('C%d' % c for c in z['cysteines'])} | sequence |")
    es = fmap["experimental_structures"]
    md += ["", f"Experimental structures: {es['n_pdb_entries']} PDB entries ({', '.join(es['methods'])}); "
               f"constructs cover {es['covered_ranges']} = {es['covered_fraction']:.0%} of the sequence; "
               f"no experimental structure for {es['uncovered_ranges']}.", "",
           f"AlphaFold {fmap['alphafold']['model']}: mean pLDDT {fmap['alphafold']['mean_plddt']}.", "",
           "| pLDDT band | n | ranges |", "|---|---|---|"]
    for k, v in fmap["alphafold"]["bands"].items():
        md.append(f"| {k} | {v['n']} | {v['ranges']} |")
    md += ["", f"Contacts within {CUTOFF} A (chain A):", ""]
    for e in contact_report:
        md.append(f"- {e['pdb']} ({e['content']}); residues {e['first']}-{e['last']} observed; "
                  f"numbering check {e['numbering_matches_uniprot']}")
        for l in e.get("ligands", []):
            md.append(f"  - ligand {l['ligand']} ({l['n_atoms']} atoms): {', '.join(l['labels'])}")
        for p in e.get("peptides", []):
            md.append(f"  - peptide chain {p['peptide_chain']} ({p['n_residues']} residues): {', '.join(p['labels'])}")
    md += ["", "Named residues, measured against both functional surfaces in 3L0L (minimum heavy-atom "
               "distance to the 25-hydroxycholesterol agonist and to the NCOA2 coactivator peptide):", "",
           "| Residue | Why | To agonist | To coactivator peptide | In a site? |", "|---|---|---|---|---|"]
    for e in probe:
        if not e["observed_in_3L0L"]:
            md.append(f"| {e['label']} | {e['why']} | - | - | not in the construct |")
            continue
        site = ("ligand pocket" if e["in_ligand_pocket"] else
                "coactivator groove" if e["in_coactivator_groove"] else "neither")
        extra = ("; contacts " + ", ".join(e["nearest_protein_contacts"])) if e.get("nearest_protein_contacts") else ""
        md.append(f"| {e['label']} | {e['why']} | {e['distance_to_agonist_angstrom']} A | "
                  f"{e['distance_to_coactivator_peptide_angstrom']} A | {site}{extra} |")

    h = fmap["hydropathy_scan"]
    md += ["", f"Hydropathy (Kyte-Doolittle, window {h['window']}): maximum mean {h['max_mean']} at window start "
               f"{h['max_window_start']}; windows at or above the {h['tm_threshold']} TM threshold: "
               f"{h['windows_above_threshold']}. UniProt feature types absent from the record: "
               f"{', '.join(fmap['absent_feature_types'])}.", "",
           "Variants and mutagenesis in the UniProt record:", ""]
    for f in feats:
        if f["type"] in ("Natural variant", "Mutagenesis"):
            md.append(f"- {f['type']} {f['start']}: {f['description']}")
    (OUT / "summary.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0


if __name__ == "__main__":
    sys.exit(main())
