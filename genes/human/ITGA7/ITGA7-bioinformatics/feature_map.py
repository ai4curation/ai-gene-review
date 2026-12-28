#!/usr/bin/env python3
"""Residue-level feature map of human integrin alpha-7 (UniProtKB Q13683, displayed isoform).

Inputs (nothing is hard-coded except the segment names in SEGMENTS, whose
boundaries are taken from the UniProt/InterPro features fetched here):
  * ../ITGA7-uniprot.txt       local UniProt flat file (features, sequence)
  * InterPro API               member-database domain matches
  * AlphaFold DB API + model   per-residue pLDDT
  * PDBe SIFTS best_structures experimental PDB coverage (may be empty)

Outputs: feature_map.yaml (machine-readable), RESULTS.md (summary).
All coordinates are in the numbering of the displayed sequence Q13683-1
(isoform Alpha-7X1X2B, 1181 aa, signal peptide included).

Run:  python3 feature_map.py            (network needed; stdlib + PyYAML only)
"""
from __future__ import annotations

import json
import re
import ssl
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import yaml

ACC = "Q13683"
HERE = Path(__file__).resolve().parent
UNIPROT = HERE.parent / "ITGA7-uniprot.txt"

# Structural segments of an integrin alpha chain without an inserted (alpha-I) domain.
# Each is defined by the named source feature, not by typed-in numbers.
SEGMENTS = [
    ("signal_peptide", "uniprot", "SIGNAL", None),
    ("beta_propeller", "interpro", "IPR028994", None),
    ("thigh", "pfam", "PF08441", None),
    ("calf_1", "pfam", "PF20805", None),
    ("calf_2", "pfam", "PF20806", None),
    ("transmembrane", "uniprot", "TRANSMEM", None),
    ("cytoplasmic_tail", "uniprot", "TOPO_DOM", "Cytoplasmic"),
]


def fetch(url: str) -> bytes | None:
    ctx = ssl.create_default_context()
    for attempt in range(5):
        try:
            with urllib.request.urlopen(url, context=ctx, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code < 500 or attempt == 4:
                raise
            time.sleep(3 * (attempt + 1))


def parse_uniprot(path: Path):
    feats, seq, in_seq = [], [], False
    cur = None
    for line in path.read_text().splitlines():
        if line.startswith("SQ "):
            in_seq = True
            continue
        if in_seq:
            if line.startswith("//"):
                break
            seq.append(re.sub(r"\s", "", line))
            continue
        if not line.startswith("FT "):
            continue
        m = re.match(r"FT   (\S+)\s+(\S+)$", line)
        if m:
            key, loc = m.groups()
            nums = [int(x) for x in re.findall(r"\d+", loc)]
            if not nums:
                cur = None
                continue
            cur = {"type": key, "start": nums[0], "end": nums[-1], "quals": {}}
            feats.append(cur)
            lastq = None
            continue
        if cur is None:
            continue
        q = re.match(r'FT\s+/(\w+)="?(.*?)"?$', line)
        if q:
            lastq = q.group(1)
            cur["quals"][lastq] = q.group(2)
        elif lastq:
            sep = "" if lastq == "note" and cur["type"] == "VAR_SEQ" else " "
            cur["quals"][lastq] += sep + line[21:].rstrip('"')
    return feats, "".join(seq)


def interpro_matches():
    raw = fetch(f"https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{ACC}?page_size=200")
    out = []
    if raw is None:
        return out
    for r in json.loads(raw)["results"]:
        m = r["metadata"]
        for p in r["proteins"]:
            for loc in p["entry_protein_locations"]:
                for f in loc["fragments"]:
                    out.append({"db": m["source_database"], "accession": m["accession"],
                                "name": m["name"], "entry_type": m["type"],
                                "start": f["start"], "end": f["end"]})
    return sorted(out, key=lambda x: (x["start"], x["end"], x["accession"]))


def alphafold():
    raw = fetch(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}")
    if raw is None:
        return None, {}
    entry = next(e for e in json.loads(raw) if e["entryId"] == f"AF-{ACC}-F1")
    pdb = fetch(entry["pdbUrl"]).decode()
    plddt = {}
    for line in pdb.splitlines():
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            plddt[int(line[22:26])] = float(line[60:66])
    meta = {k: entry[k] for k in ("entryId", "latestVersion", "uniprotStart", "uniprotEnd",
                                  "globalMetricValue", "pdbUrl")}
    return meta, plddt


def pdb_coverage():
    raw = fetch(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{ACC}")
    if raw is None:
        return []
    return [{k: e.get(k) for k in ("pdb_id", "chain_id", "unp_start", "unp_end",
                                   "experimental_method", "resolution")}
            for e in json.loads(raw).get(ACC, [])]


def stats(plddt, start, end):
    vals = [plddt[i] for i in range(start, end + 1) if i in plddt]
    if not vals:
        return None
    return {"mean_plddt": round(sum(vals) / len(vals), 1),
            "fraction_plddt_ge_70": round(sum(v >= 70 for v in vals) / len(vals), 2),
            "fraction_plddt_lt_50": round(sum(v < 50 for v in vals) / len(vals), 2)}


def main():
    feats, seq = parse_uniprot(UNIPROT)
    ipr = interpro_matches()
    af_meta, plddt = alphafold()
    pdbs = pdb_coverage()

    segments = []
    for name, src, key, note in SEGMENTS:
        if src == "uniprot":
            hits = [f for f in feats if f["type"] == key
                    and (note is None or note in f["quals"].get("note", ""))]
        else:
            hits = [m for m in ipr if m["accession"] == key]
        if not hits:
            segments.append({"name": name, "source": f"{src}:{key}", "status": "not found"})
            continue
        s, e = min(h["start"] for h in hits), max(h["end"] for h in hits)
        seg = {"name": name, "start": s, "end": e, "source": f"{src}:{key}"}
        st = stats(plddt, s, e)
        if st:
            seg["alphafold"] = st
        segments.append(seg)

    def fl(types):
        out = []
        for f in feats:
            if f["type"] in types:
                d = {"type": f["type"], "start": f["start"], "end": f["end"]}
                for q in ("note", "ligand", "evidence", "id"):
                    if q in f["quals"]:
                        d[q] = f["quals"][q]
                if f["start"] == f["end"]:
                    d["residue"] = seq[f["start"] - 1]
                out.append(d)
        return out

    low = []
    run = None
    for i in range(1, len(seq) + 1):
        if plddt.get(i, 100) < 50:
            run = [i, i] if run is None else [run[0], i]
        elif run:
            if run[1] - run[0] >= 9:
                low.append({"start": run[0], "end": run[1]})
            run = None
    if run and run[1] - run[0] >= 9:
        low.append({"start": run[0], "end": run[1]})

    # Offsets between the displayed precursor numbering and numbering schemes that omit the
    # signal peptide and/or a wholly missing splice segment. Computed from the features only.
    sig = next((f["end"] for f in feats if f["type"] == "SIGNAL"), 0)
    offsets = []
    for f in feats:
        if f["type"] == "VAR_SEQ" and f["quals"].get("note", "").startswith("Missing"):
            length = f["end"] - f["start"] + 1
            offsets.append({
                "segment_missing": f"{f['start']}-{f['end']}",
                "isoforms": f["quals"]["note"],
                "applies_to_displayed_positions_after": f["end"],
                "subtract_for_precursor_numbering_of_that_isoform": length,
                "subtract_for_mature_chain_numbering_of_that_isoform": length + sig,
            })

    doc = {
        "accession": ACC,
        "numbering": "UniProtKB Q13683-1 (isoform Alpha-7X1X2B, displayed sequence), precursor numbering",
        "sequence_length": len(seq),
        "structural_segments": segments,
        "topology_and_chains": fl({"SIGNAL", "CHAIN", "TOPO_DOM", "TRANSMEM"}),
        "repeats": fl({"REPEAT"}),
        "regions_and_motifs": fl({"REGION", "MOTIF"}),
        "metal_binding_residues": fl({"BINDING"}),
        "cleavage_sites": fl({"SITE"}),
        "glycosylation_sites": fl({"CARBOHYD"}),
        "disulfide_bonds": fl({"DISULFID"}),
        "modified_residues": fl({"MOD_RES"}),
        "alternative_splicing_segments": fl({"VAR_SEQ"}),
        "uniprot_natural_variants": fl({"VARIANT"}),
        "numbering_offsets": offsets,
        "interpro_member_database_matches": ipr,
        "experimental_structures": {
            "source": "PDBe SIFTS best_structures",
            "entries": pdbs,
            "note": None if pdbs else "No experimental PDB entry maps to Q13683 (endpoint returned no data).",
        },
        "alphafold": {"model": af_meta, "low_confidence_runs_plddt_lt_50_min10": low},
    }
    (HERE / "feature_map.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, width=110, allow_unicode=True))

    L = [f"# ITGA7 (Q13683) feature map: results", "",
         "Generated by `feature_map.py`; do not edit by hand. Coordinates are precursor numbering of the",
         f"displayed isoform Q13683-1 (Alpha-7X1X2B, {len(seq)} aa). Full detail is in `feature_map.yaml`.", "",
         "## Structural segments", "",
         "| Segment | Start | End | Source feature | Mean pLDDT | Fraction pLDDT >= 70 |",
         "|---|---|---|---|---|---|"]
    for s in segments:
        a = s.get("alphafold", {})
        L.append(f"| {s['name']} | {s.get('start','-')} | {s.get('end','-')} | {s['source']} | "
                 f"{a.get('mean_plddt','-')} | {a.get('fraction_plddt_ge_70','-')} |")
    L += ["", "## Experimental structure coverage", ""]
    if pdbs:
        for p in pdbs:
            L.append(f"- {p['pdb_id']} chain {p['chain_id']}: {p['unp_start']}-{p['unp_end']} "
                     f"({p['experimental_method']}, {p['resolution']} A)")
    else:
        L.append("PDBe SIFTS returns no experimental structure for Q13683. Variant placement on structure "
                 "therefore rests on the AlphaFold model alone.")
    L += ["", "## AlphaFold model", ""]
    if af_meta:
        L.append(f"{af_meta['entryId']} v{af_meta['latestVersion']} covers {af_meta['uniprotStart']}-"
                 f"{af_meta['uniprotEnd']}; mean pLDDT {af_meta['globalMetricValue']}.")
        L.append("")
        L.append("Runs of at least 10 residues with pLDDT < 50: " +
                 (", ".join(f"{r['start']}-{r['end']}" for r in low) or "none") + ".")
    else:
        L.append("AlphaFold DB returned no model.")
    L += ["", "## Functional sites recorded in UniProt", ""]
    for title, key in (("Metal (Ca2+) binding residues", "metal_binding_residues"),
                       ("Proteolytic cleavage sites", "cleavage_sites"),
                       ("Regions and motifs", "regions_and_motifs"),
                       ("Alternative splicing segments", "alternative_splicing_segments"),
                       ("N-glycosylation sites", "glycosylation_sites"),
                       ("Disulfide bonds", "disulfide_bonds")):
        L.append(f"### {title}")
        L.append("")
        for f in doc[key]:
            loc = str(f["start"]) if f["start"] == f["end"] else f"{f['start']}-{f['end']}"
            res = f" ({f['residue']})" if "residue" in f else ""
            extra = f.get("note") or f.get("ligand") or f.get("id") or ""
            L.append(f"- {loc}{res} {extra}".rstrip())
        L.append("")
    L += ["## Converting positions from isoform numbering", "",
          f"Signal peptide length {sig}. For a position after the missing segment, displayed position = "
          "isoform position + the offset below.", "",
          "| Segment missing | Isoforms | Offset (isoform precursor numbering) | Offset (isoform mature-chain numbering) |",
          "|---|---|---|---|"]
    for o in offsets:
        L.append(f"| {o['segment_missing']} | {o['isoforms']} | {o['subtract_for_precursor_numbering_of_that_isoform']} | "
                 f"{o['subtract_for_mature_chain_numbering_of_that_isoform']} |")
    L.append("")
    cnt = len(doc["uniprot_natural_variants"])
    L.append(f"UniProt records {cnt} natural-variant features on this entry (listed in the YAML).")
    L.append("")
    (HERE / "RESULTS.md").write_text("\n".join(L))
    print(f"wrote feature_map.yaml and RESULTS.md ({len(seq)} aa, {len(ipr)} InterPro matches, "
          f"{len(pdbs)} PDB entries, pLDDT for {len(plddt)} residues)")


if __name__ == "__main__":
    sys.exit(main())
