#!/usr/bin/env python3
"""Build a per-feature and per-residue feature map for one UniProt entry.

Inputs
  * a UniProt flat file (parsed; no feature is retyped)
  * optional online resources, each recorded with URL / HTTP status in the output:
      InterPro API        (signature boundaries)
      PDBe best_structures (SIFTS-mapped PDB chain ranges)
      RCSB data API       (entry title, polymer entity descriptions)
      AlphaFold DB API    (per-residue pLDDT)
  * optional sequence motifs given on the command line as NAME=REGEX
  * optional interface YAML written by interfaces.py (adds per-residue columns)

Outputs (in OUTDIR, prefixed by the gene name from the flat file)
  <GENE>-feature-map.yaml, <GENE>-feature-map.tsv, <GENE>-feature-map.svg

The script reports data only; interpretation belongs in RESULTS.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

import requests
import yaml

TIMEOUT = 60
RANGED_STRUCTURAL = ("SIGNAL", "TRANSIT", "PROPEP", "TOPO_DOM", "TRANSMEM", "INTRAMEM",
                     "DOMAIN", "REPEAT", "ZN_FING", "DNA_BIND", "COILED", "REGION")
SITE_TYPES = ("ACT_SITE", "BINDING", "SITE", "MOD_RES", "CARBOHYD", "LIPID", "DISULFID", "CROSSLNK")
SECSTRUCT = ("HELIX", "STRAND", "TURN")


# --------------------------------------------------------------------------- flat file
def parse_location(loc: str):
    """Return (start, end, raw). Unknown / cross-isoform positions give None."""
    raw = loc
    if ":" in loc:  # isoform-specific location, e.g. P12345-2:10..20
        loc = loc.split(":", 1)[1]
    parts = loc.split("..")
    vals = []
    for p in parts:
        m = re.search(r"\d+", p)
        vals.append(int(m.group()) if m else None)
    if len(vals) == 1:
        vals = [vals[0], vals[0]]
    return vals[0], vals[1], raw


def parse_flatfile(path: Path) -> dict:
    entry = {"features": [], "dr": [], "dt": [], "accessions": []}
    seq_lines, in_seq = [], False
    cur = None
    cur_key = None
    for line in path.read_text().splitlines():
        code, body = line[:2], line[5:]
        if in_seq:
            if code == "//":
                break
            seq_lines.append(line)
            continue
        if code == "ID":
            entry["entry_name"] = body.split()[0]
            entry["id_line"] = body.strip()
        elif code == "AC":
            entry["accessions"] += [a.strip() for a in body.split(";") if a.strip()]
        elif code == "DT":
            entry["dt"].append(body.strip())
        elif code == "GN" and "gene" not in entry:
            m = re.search(r"Name=([^;{]+)", body)
            if m:
                entry["gene"] = m.group(1).strip()
        elif code == "OS" and "organism" not in entry:
            entry["organism"] = body.strip().rstrip(".")
        elif code == "DR":
            fields = [f.strip() for f in body.rstrip(".").split(";")]
            entry["dr"].append(fields)
        elif code == "SQ":
            entry["sq_line"] = body.strip()
            in_seq = True
        elif code == "FT":
            if line[5:21].strip():  # new feature
                ftype = line[5:21].strip()
                s, e, raw = parse_location(line[21:].strip())
                cur = {"type": ftype, "start": s, "end": e, "location": raw}
                cur_key = None
                entry["features"].append(cur)
            else:
                text = line[21:]
                m = re.match(r"/(\w+)=\"?(.*)$", text)
                if m:
                    cur_key = m.group(1)
                    cur[cur_key] = m.group(2)
                elif cur_key:
                    # UniProt wraps qualifier text at word boundaries
                    cur[cur_key] += " " + text.strip()
    for f in entry["features"]:
        for k in ("note", "evidence", "id", "ligand", "ligand_id", "ligand_part"):
            if k in f:
                f[k] = f[k].rstrip('"')
    entry["sequence"] = "".join("".join(l.split()) for l in seq_lines)
    if not entry.get("gene"):
        entry["gene"] = entry["accessions"][0]
    return entry


# --------------------------------------------------------------------------- online
class Fetcher:
    def __init__(self, offline: bool):
        self.offline = offline
        self.log = []

    def get(self, url: str, kind: str = "json"):
        rec = {"url": url}
        self.log.append(rec)
        if self.offline:
            rec["status"] = "not attempted (--offline)"
            return None
        try:
            r = requests.get(url, timeout=TIMEOUT, headers={"Accept": "application/json"})
        except requests.RequestException as exc:  # unreachable host: record, continue
            rec["status"] = f"request failed: {type(exc).__name__}"
            return None
        rec["status"] = r.status_code
        if r.status_code != 200:
            return None
        return r.json() if kind == "json" else r.text


def fetch_interpro(fx: Fetcher, acc: str):
    out = []
    url = f"https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{acc}?page_size=200"
    while url:
        d = fx.get(url)
        if d is None:
            return out or None
        for r in d["results"]:
            m = r["metadata"]
            for p in r["proteins"]:
                for loc in p.get("entry_protein_locations") or []:
                    for frag in loc["fragments"]:
                        out.append({
                            "type": "SIGNATURE", "start": frag["start"], "end": frag["end"],
                            "name": m["name"], "accession": m["accession"],
                            "database": m["source_database"], "entry_type": m["type"],
                            "integrated_into": m.get("integrated"),
                            "source": "InterPro API",
                        })
        url = d.get("next")
    return sorted(out, key=lambda x: (x["start"], x["end"], x["accession"]))


def fetch_pdb(fx: Fetcher, entry: dict):
    """PDB coverage. SIFTS ranges from PDBe best_structures when reachable, else DR PDB lines."""
    acc = entry["accessions"][0]
    pdbs: dict[str, dict] = {}
    for f in entry["dr"]:
        if f[0] != "PDB":
            continue
        chains = []
        for part in f[4].split(","):
            part = part.strip()
            m = re.match(r"([^=]+)=(\d+)-(\d+)", part)
            if m:
                for c in m.group(1).split("/"):
                    chains.append({"chain": c, "start": int(m.group(2)), "end": int(m.group(3))})
        res = re.match(r"([\d.]+) A", f[3])
        pdbs[f[1].upper()] = {"pdb_id": f[1].upper(), "method": f[2],
                              "resolution_A": float(res.group(1)) if res else None,
                              "uniprot_dr_chains": chains, "source": "UniProt DR PDB line"}
    best = fx.get(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{acc}")
    if best and acc in best:
        for b in best[acc]:
            p = pdbs.setdefault(b["pdb_id"].upper(), {"pdb_id": b["pdb_id"].upper(),
                                                      "method": b.get("experimental_method"),
                                                      "resolution_A": b.get("resolution")})
            p.setdefault("sifts_chains", []).append(
                {"chain": b["chain_id"], "start": b["unp_start"], "end": b["unp_end"]})
            p["source"] = (p.get("source", "") + " + PDBe best_structures (SIFTS)").lstrip(" +")
    for pid, p in pdbs.items():
        d = fx.get(f"https://data.rcsb.org/rest/v1/core/entry/{pid}")
        if not d:
            continue
        p["title"] = d.get("struct", {}).get("title")
        p["deposit_date"] = (d.get("rcsb_accession_info", {}).get("deposit_date") or "")[:10]
        n = d.get("rcsb_entry_info", {}).get("polymer_entity_count") or 0
        ents = []
        for i in range(1, n + 1):
            e = fx.get(f"https://data.rcsb.org/rest/v1/core/polymer_entity/{pid}/{i}")
            if not e:
                continue
            ids = e.get("rcsb_polymer_entity_container_identifiers", {})
            ents.append({
                "entity_id": i,
                "description": e.get("rcsb_polymer_entity", {}).get("pdbx_description"),
                "uniprot_ids": ids.get("uniprot_ids") or [],
                "auth_chains": ids.get("auth_asym_ids") or [],
                "organism": sorted({o.get("scientific_name") for o in e.get("rcsb_entity_source_organism") or [] if o.get("scientific_name")}),
                "mutation": e.get("rcsb_polymer_entity", {}).get("pdbx_mutation"),
            })
        p["polymer_entities"] = ents
        p["other_polymer_entities"] = [e["description"] for e in ents if acc not in e["uniprot_ids"]]
        p["source"] = p.get("source", "") + " + RCSB data API"
    return [pdbs[k] for k in sorted(pdbs)]


def fetch_alphafold(fx: Fetcher, acc: str, seq: str):
    d = fx.get(f"https://alphafold.ebi.ac.uk/api/prediction/{acc}")
    if not d:
        return None
    m = d[0]
    info = {k: m.get(k) for k in ("modelEntityId", "latestVersion", "toolUsed", "modelCreatedDate",
                                 "globalMetricValue", "fractionPlddtVeryLow", "fractionPlddtLow",
                                 "fractionPlddtConfident", "fractionPlddtVeryHigh",
                                 "sequenceStart", "sequenceEnd", "plddtDocUrl")}
    info["sequence_identical_to_flatfile"] = (m.get("sequence") or m.get("uniprotSequence")) == seq
    conf = fx.get(m["plddtDocUrl"]) if m.get("plddtDocUrl") else None
    plddt = {}
    if conf:
        plddt = dict(zip(conf["residueNumber"], conf["confidenceScore"]))
    return info, plddt


# --------------------------------------------------------------------------- helpers
def ranges(positions):
    out, start, prev = [], None, None
    for p in sorted(set(positions)):
        if start is None:
            start = prev = p
        elif p == prev + 1:
            prev = p
        else:
            out.append([start, prev])
            start = prev = p
    if start is not None:
        out.append([start, prev])
    return out


def fmt_ranges(rs):
    return ",".join(f"{a}-{b}" if a != b else f"{a}" for a, b in rs)


def mean(vals):
    vals = [v for v in vals if v is not None]
    return round(sum(vals) / len(vals), 1) if vals else None


def span(f):
    if f["start"] is None or f["end"] is None:
        return []
    return range(f["start"], f["end"] + 1)


def label(f):
    bits = [f["type"]]
    if f.get("note"):
        bits.append(f["note"])
    if f.get("ligand"):
        bits.append(f["ligand"])
    return ": ".join(bits)


# --------------------------------------------------------------------------- main build
def build(args):
    entry = parse_flatfile(Path(args.flatfile))
    seq, acc, gene = entry["sequence"], entry["accessions"][0], entry["gene"]
    L = len(seq)
    fx = Fetcher(args.offline)

    features = []
    for f in entry["features"]:
        rec = {"type": f["type"], "start": f["start"], "end": f["end"]}
        if f["location"] not in (str(f["start"]), f"{f['start']}..{f['end']}"):
            rec["location_raw"] = f["location"]
        if f["start"] and f["end"] and f["end"] <= L and ":" not in f["location"]:
            rec["sequence"] = seq[f["start"] - 1:f["end"]] if f["end"] - f["start"] < 60 else None
        for k in ("note", "ligand", "ligand_id", "ligand_part", "evidence", "id"):
            if k in f:
                rec[k] = f[k]
        rec["name"] = f.get("note") or f.get("ligand") or f["type"]
        rec["source"] = "UniProt FT line"
        features.append({k: v for k, v in rec.items() if v is not None})

    # computed motifs
    computed = []
    for spec in args.motif or []:
        name, _, rx = spec.partition("=")
        for m in re.finditer(f"(?=({rx}))", seq):
            s, e = m.start(1) + 1, m.end(1)
            overl = sorted({label(f) for f in entry["features"]
                            if f["type"] not in SECSTRUCT + ("CHAIN", "TOPO_DOM")
                            and f["start"] and f["end"] and f["start"] <= e and f["end"] >= s
                            and f["type"] in ("MOTIF", "ACT_SITE", "BINDING", "SITE", "DOMAIN", "REPEAT")})
            computed.append({"type": "COMPUTED_MOTIF", "start": s, "end": e, "name": name,
                             "regex": rx, "sequence": m.group(1),
                             "residues": [f"{aa}{s + i}" for i, aa in enumerate(m.group(1))],
                             "overlapping_uniprot_features": overl,
                             "source": "computed (regex on flat-file sequence)"})

    interpro = fetch_interpro(fx, acc)
    ipr_root = fx.get("https://www.ebi.ac.uk/interpro/api/") or {}
    ipr_versions = {k: v.get("version") for k, v in (ipr_root.get("databases") or {}).items()
                    if k in ("interpro", "pfam", "panther", "profile", "cathgene3d", "ssf", "smart")}
    # logged only: the per-accession SIFTS mapping endpoint (coverage itself comes from best_structures)
    fx.get(f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot/{acc}")
    dr_sigs = [{"database": f[0], "accession": f[1], "name": f[2], "source": "UniProt DR line (no coordinates)"}
               for f in entry["dr"] if f[0] in ("InterPro", "Pfam", "PANTHER", "SMART", "PROSITE", "Gene3D",
                                                "SUPFAM", "CDD", "NCBIfam", "PIRSF", "PRINTS", "HAMAP", "SFLD", "FunFam")]
    pdbs = fetch_pdb(fx, entry)
    af = fetch_alphafold(fx, acc, seq)
    af_info, plddt = af if af else (None, {})

    # per-residue PDB coverage (mapped ranges: SIFTS if present, else DR line)
    pdb_cov = defaultdict(set)
    for p in pdbs:
        chains = p.get("sifts_chains") or p.get("uniprot_dr_chains") or []
        p["mapped_range_union"] = ranges([i for c in chains for i in range(c["start"], c["end"] + 1)])
        for c in chains:
            for i in range(c["start"], c["end"] + 1):
                pdb_cov[i].add(p["pdb_id"])
    pdb_union = ranges(pdb_cov.keys())

    # optional interface data
    iface = None
    if args.interfaces and Path(args.interfaces).exists():
        iface = yaml.safe_load(Path(args.interfaces).read_text())

    # segmentation for pLDDT
    cuts = {1, L + 1}
    for f in entry["features"]:
        if f["type"] in ("SIGNAL", "TRANSIT", "TOPO_DOM", "TRANSMEM", "INTRAMEM", "DOMAIN", "REPEAT") and f["start"] and f["end"]:
            cuts |= {f["start"], f["end"] + 1}
    for a, b in pdb_union:
        cuts |= {a, b + 1}
    cuts = sorted(c for c in cuts if 1 <= c <= L + 1)
    segments = []
    for a, b in zip(cuts, cuts[1:]):
        b -= 1
        names = [label(f) for f in entry["features"]
                 if f["type"] in ("SIGNAL", "TRANSIT", "TOPO_DOM", "TRANSMEM", "INTRAMEM", "DOMAIN", "REPEAT")
                 and f["start"] and f["end"] and f["start"] <= a and f["end"] >= b]
        segments.append({"start": a, "end": b, "length": b - a + 1,
                         "uniprot_features": names,
                         "in_pdb_mapped_range": all(i in pdb_cov for i in range(a, b + 1)),
                         "mean_plddt": mean([plddt.get(i) for i in range(a, b + 1)]),
                         "min_plddt": min([plddt[i] for i in range(a, b + 1) if i in plddt], default=None)})
    feat_plddt = []
    for f in entry["features"]:
        if f["type"] in RANGED_STRUCTURAL + ("MOTIF",) and f["start"] and f["end"]:
            feat_plddt.append({"feature": label(f), "start": f["start"], "end": f["end"],
                               "mean_plddt": mean([plddt.get(i) for i in span(f)])})
    for c in computed:
        feat_plddt.append({"feature": f"COMPUTED_MOTIF: {c['name']}", "start": c["start"], "end": c["end"],
                           "mean_plddt": mean([plddt.get(i) for i in range(c["start"], c["end"] + 1)])})
    if pdb_union:
        inp = [plddt.get(i) for i in range(1, L + 1) if i in pdb_cov]
        outp = [plddt.get(i) for i in range(1, L + 1) if i not in pdb_cov]
        feat_plddt.append({"feature": "residues inside PDB mapped-range union", "mean_plddt": mean(inp), "n": len(inp)})
        feat_plddt.append({"feature": "residues outside PDB mapped-range union", "mean_plddt": mean(outp), "n": len(outp)})

    doc = {
        "entry": {"accession": acc, "secondary_accessions": entry["accessions"][1:],
                  "entry_name": entry["entry_name"], "gene": gene, "organism": entry.get("organism"),
                  "length": L, "sq_line": entry.get("sq_line"), "dt_lines": entry["dt"],
                  "flatfile": str(args.flatfile)},
        "generated": {"date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
                      "script": Path(__file__).name, "motif_arguments": args.motif or [],
                      "requests": fx.log},
        "uniprot_features": [f for f in features if f["type"] not in SECSTRUCT],
        "uniprot_secondary_structure": [f for f in features if f["type"] in SECSTRUCT],
        "computed_motifs": computed,
        "signatures": {"with_coordinates_from_interpro_api": interpro,
                       "interpro_api_reachable": interpro is not None,
                       "interpro_api_database_versions": ipr_versions,
                       "uniprot_dr_lines_without_coordinates": dr_sigs},
        "pdb": {"entries": pdbs, "n_entries": len(pdbs), "mapped_range_union": pdb_union,
                "note": "ranges are UniProt-numbered construct/SIFTS ranges, not lists of residues with coordinates; "
                        "see the interfaces YAML (observed_ranges) for residues actually modelled"},
        "alphafold": {"reachable": af is not None, "model": af_info,
                      "segment_plddt": segments, "feature_plddt": feat_plddt},
    }
    if iface:
        doc["interfaces_file"] = str(args.interfaces)

    outdir = Path(args.outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    (outdir / f"{gene}-feature-map.yaml").write_text(
        yaml.safe_dump(doc, sort_keys=False, allow_unicode=True, width=110))

    # ---------------------------------------------------------------- per-residue table
    def collect(types, fmt):
        d = defaultdict(list)
        for f in entry["features"]:
            if f["type"] in types and ":" not in f["location"]:
                for i in span(f):
                    d[i].append(fmt(f))
        return d

    topo = collect(("SIGNAL", "TRANSIT", "TOPO_DOM", "TRANSMEM", "INTRAMEM"),
                   lambda f: f.get("note") if f["type"] == "TOPO_DOM" else label(f))
    dom = collect(("DOMAIN", "REPEAT", "REGION", "ZN_FING", "COILED", "DNA_BIND"), label)
    motif = collect(("MOTIF",), lambda f: f.get("note", "MOTIF"))
    for c in computed:
        for i in range(c["start"], c["end"] + 1):
            motif[i].append(f"{c['name']} (computed, {c['start']}-{c['end']})")
    sites = collect(SITE_TYPES, label)
    muta = collect(("MUTAGEN",), lambda f: f"[{f['location']}] {f.get('note', '')}")
    vari = collect(("VARIANT",), lambda f: f"[{f['location']}] {f.get('note', '')} {f.get('id', '')}".strip())
    ss = collect(SECSTRUCT, lambda f: f["type"])
    sig = defaultdict(list)
    for s in interpro or []:
        for i in range(s["start"], s["end"] + 1):
            sig[i].append(s["accession"])

    if_cols, if_data = [], {}
    if iface:
        for key in iface.get("per_residue_summary", {}):
            if_cols.append(key)
            if_data[key] = {int(k): v for k, v in iface["per_residue_summary"][key].items()}

    header = ["position", "aa", "topology", "domain_repeat_region", "motif", "sites", "mutagenesis",
              "variants", "secondary_structure_uniprot", "signatures", "in_pdb_mapped_range",
              "n_pdb_entries", "plddt"] + if_cols
    rows = ["\t".join(header)]
    for i in range(1, L + 1):
        row = [str(i), seq[i - 1], "; ".join(topo[i]), "; ".join(dom[i]), "; ".join(motif[i]),
               "; ".join(sites[i]), " | ".join(muta[i]), " | ".join(vari[i]), ";".join(ss[i]),
               ";".join(sig[i]), "y" if i in pdb_cov else "n", str(len(pdb_cov.get(i, ()))),
               "" if i not in plddt else f"{plddt[i]:.1f}"]
        for key in if_cols:
            row.append(str(if_data[key].get(i, "")))
        rows.append("\t".join(c.replace("\t", " ") for c in row))
    (outdir / f"{gene}-feature-map.tsv").write_text("\n".join(rows) + "\n")

    write_svg(outdir / f"{gene}-feature-map.svg", entry, computed, interpro, pdb_union, plddt, gene, acc)
    print(f"{gene} ({acc}, {L} aa): {len(features)} UniProt features, {len(computed)} computed motif hits, "
          f"{len(interpro or [])} InterPro-API signature locations, {len(pdbs)} PDB entries, "
          f"pLDDT for {len(plddt)} residues", file=sys.stderr)
    for r in fx.log:
        if r["status"] != 200:
            print(f"  non-200: {r['status']}  {r['url']}", file=sys.stderr)


# --------------------------------------------------------------------------- SVG
def write_svg(path, entry, computed, interpro, pdb_union, plddt, gene, acc):
    L = len(entry["sequence"])
    W, left, right = 1100, 150, 30
    sx = lambda p: left + (p - 1) / L * (W - left - right)
    esc = lambda s: str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    tracks = []

    def track(name, items, color):
        tracks.append((name, items, color))

    track("Topology", [(f["start"], f["end"], f.get("note") or f["type"]) for f in entry["features"]
                       if f["type"] in ("SIGNAL", "TRANSIT", "TOPO_DOM", "TRANSMEM", "INTRAMEM") and f["start"] and f["end"]], "#8da0cb")
    track("Domain / repeat", [(f["start"], f["end"], f.get("note") or f["type"]) for f in entry["features"]
                              if f["type"] in ("DOMAIN", "REPEAT", "ZN_FING") and f["start"] and f["end"]], "#66c2a5")
    track("Motif (UniProt)", [(f["start"], f["end"], f"{f['start']}-{f['end']}") for f in entry["features"]
                              if f["type"] == "MOTIF" and f["start"]], "#e78ac3")
    track("Motif (computed)", [(c["start"], c["end"], f"{c['name']} {c['start']}-{c['end']}") for c in computed], "#fc8d62")
    track("Sites", [(f["start"], f["end"], "") for f in entry["features"] if f["type"] in SITE_TYPES and f["start"] and f["end"]], "#d53e4f")
    track("Mutagenesis", [(f["start"], f["end"], "") for f in entry["features"] if f["type"] == "MUTAGEN" and f["start"] and f["end"]], "#555555")
    track("Variants", [(f["start"], f["end"], str(f["start"])) for f in entry["features"] if f["type"] == "VARIANT" and f["start"] and f["end"]], "#000000")
    for s in interpro or []:
        if s["database"] in ("pfam", "smart", "profile", "cdd", "cathgene3d"):
            track(s["accession"], [(s["start"], s["end"], s["name"])], "#a6d854")
    track("PDB mapped union", [(a, b, f"{a}-{b}") for a, b in pdb_union], "#b3b3b3")
    h = 24
    H = 60 + h * (len(tracks) + 3)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
           f'<rect width="{W}" height="{H}" fill="white"/>',
           f'<text x="10" y="18" font-size="14">{esc(gene)} ({esc(acc)}), {L} aa: feature map</text>']
    y = 40
    for t in range(0, L + 1, 50):
        p = max(t, 1)
        out.append(f'<line x1="{sx(p):.1f}" y1="{y - 6}" x2="{sx(p):.1f}" y2="{H - 10}" stroke="#eeeeee"/>')
        out.append(f'<text x="{sx(p):.1f}" y="{y - 8}" text-anchor="middle" fill="#666">{p}</text>')
    for name, items, color in tracks:
        out.append(f'<text x="10" y="{y + 12}">{esc(name)}</text>')
        out.append(f'<line x1="{sx(1):.1f}" y1="{y + 8}" x2="{sx(L):.1f}" y2="{y + 8}" stroke="#cccccc"/>')
        for a, b, lab in items:
            w = max(sx(b + 1) - sx(a), 2)
            out.append(f'<rect x="{sx(a):.1f}" y="{y + 2}" width="{w:.1f}" height="12" fill="{color}" stroke="#333" stroke-width="0.3"><title>{esc(lab)} {a}-{b}</title></rect>')
            if lab and w > 6 * len(lab):
                out.append(f'<text x="{sx(a) + w / 2:.1f}" y="{y + 12}" text-anchor="middle" font-size="9">{esc(lab)}</text>')
        y += h
    if plddt:
        out.append(f'<text x="10" y="{y + 22}">pLDDT (0-100)</text>')
        pts = " ".join(f"{sx(i):.1f},{y + 40 - plddt[i] * 0.4:.1f}" for i in sorted(plddt))
        for v in (50, 70, 90):
            out.append(f'<line x1="{sx(1):.1f}" y1="{y + 40 - v * 0.4:.1f}" x2="{sx(L):.1f}" y2="{y + 40 - v * 0.4:.1f}" stroke="#dddddd" stroke-dasharray="3,3"/>')
        out.append(f'<polyline points="{pts}" fill="none" stroke="#1f78b4" stroke-width="1"/>')
    out.append("</svg>")
    path.write_text("\n".join(out) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("flatfile", help="UniProt flat file")
    ap.add_argument("outdir", help="output directory")
    ap.add_argument("--motif", action="append", metavar="NAME=REGEX",
                    help="sequence motif to locate by regex (repeatable)")
    ap.add_argument("--interfaces", help="YAML written by interfaces.py; adds per-residue columns")
    ap.add_argument("--offline", action="store_true", help="do not query any web service")
    build(ap.parse_args())


if __name__ == "__main__":
    main()
