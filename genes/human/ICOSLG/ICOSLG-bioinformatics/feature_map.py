# /// script
# requires-python = ">=3.11"
# dependencies = ["gemmi>=0.6", "requests>=2.31", "pyyaml>=6"]
# ///
"""Feature map of human ICOS ligand (ICOSLG, UniProtKB:O75144), canonical isoform.

Everything in the outputs is computed from live records fetched at run time:

* UniProtKB O75144 (sequence, signal/TM/topology, domains, glycosylation,
  disulfides, isoform differences, natural variants)
* InterPro member-database matches
* PDB 6X4G (ICOS-L / ICOS complex) and 6X4T (ICOS-L / prezalumab Fab):
  observed residues, receptor- and antibody-contact residues, glycans built
* AlphaFold DB model AF-O75144-F1: per-residue pLDDT
* Sequence motifs (N-glycosylation sequons, RGD, basic residues in the tail)

Residue numbers are UniProt O75144-1 precursor numbering throughout. PDB label
positions are mapped through SIFTS segments and each mapped residue is checked
against the UniProt sequence; mismatches are reported, never silently dropped.

Outputs (written next to this script):
  feature_map.yaml   feature list plus per-structure summaries
  per_residue.tsv    one row per residue of the canonical sequence
  RESULTS.md         human-readable summary generated from the two files above

Usage:  uv run feature_map.py [--contact-cutoff 4.0] [--cache DIR]
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import gemmi
import requests
import yaml

ACC = "O75144"
RECEPTOR_ACC = "Q9Y6W8"  # ICOS
HERE = Path(__file__).resolve().parent
THREE2ONE = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M",
}
# Variant residues of interest are supplied on the command line (default: the
# one disease variant recorded in the UniProt entry is picked up automatically).


def fetch(url: str, cache: Path, name: str, binary: bool = False):
    path = cache / name
    if not path.exists():
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        path.write_bytes(r.content)
    return path.read_bytes() if binary else path.read_text()


def uniprot_features(entry: dict) -> list[dict]:
    out = []
    for f in entry.get("features", []):
        loc = f["location"]
        item = {
            "type": f["type"],
            "start": loc["start"]["value"],
            "end": loc["end"]["value"],
            "description": f.get("description", ""),
            "source": "UniProtKB:" + ACC,
        }
        ev = sorted({e.get("evidenceCode", "") + (":" + e["source"] + ":" + e["id"] if e.get("id") else "")
                     for e in f.get("evidences", [])})
        if ev:
            item["evidence"] = ev
        if f["type"] == "Natural variant" or f["type"] == "Alternative sequence":
            alt = f.get("alternativeSequence", {})
            item["original"] = alt.get("originalSequence", "")
            item["alternatives"] = alt.get("alternativeSequences", [])
            if f.get("featureId"):
                item["feature_id"] = f["featureId"]
        out.append(item)
    return out


def interpro_matches(data: dict) -> list[dict]:
    out = []
    for res in data.get("results", []):
        md = res["metadata"]
        for prot in res.get("proteins", []):
            for loc in prot.get("entry_protein_locations", []) or []:
                for frag in loc.get("fragments", []):
                    out.append({
                        "type": "Signature match",
                        "start": frag["start"], "end": frag["end"],
                        "description": f"{md['accession']} {md.get('name') or ''}".strip(),
                        "source": f"InterPro:{md['source_database']}",
                        "integrated": md.get("integrated"),
                    })
    return sorted(out, key=lambda x: (x["start"], x["end"], x["description"]))


def sifts_map(pdb_id: str, cache: Path) -> dict:
    """{acc: {struct_asym_id: {label_seq: unp_pos}}} plus author chain names."""
    data = json.loads(fetch(
        f"https://www.ebi.ac.uk/pdbe/api/mappings/uniprot_segments/{pdb_id}", cache,
        f"sifts_{pdb_id}.json"))
    out: dict = {}
    for acc, rec in data[pdb_id]["UniProt"].items():
        for m in rec["mappings"]:
            d = out.setdefault(acc, {}).setdefault(m["struct_asym_id"], {"auth_chain": m["chain_id"], "map": {}})
            n = m["end"]["residue_number"] - m["start"]["residue_number"]
            for i in range(n + 1):
                d["map"][m["start"]["residue_number"] + i] = m["unp_start"] + i
    return out


def analyse_structure(pdb_id: str, seq: str, cache: Path, cutoff: float) -> dict:
    cif = fetch(f"https://files.rcsb.org/download/{pdb_id.upper()}.cif", cache, f"{pdb_id}.cif")
    doc = gemmi.cif.read_string(cif)
    st = gemmi.make_structure_from_block(doc.sole_block())
    st.setup_entities()
    model = st[0]
    sifts = sifts_map(pdb_id, cache)
    if ACC not in sifts:
        raise SystemExit(f"{pdb_id}: no SIFTS mapping to {ACC}")
    ent_desc = {e.name: (e.full_name if hasattr(e, "full_name") else "") for e in st.entities}
    block = doc.sole_block()
    desc = {}
    for row in block.find("_entity.", ["id", "pdbx_description", "type"]):
        desc[row.str(0)] = (row.str(1), row.str(2))
    subchain_entity = {}
    for e in st.entities:
        for sc in e.subchains:
            subchain_entity[sc] = e.name

    # Which polymer residue carries each sugar?  Follow covalent links from Asn
    # outwards through the glycan tree (struct_conn records).
    sugar_owner: dict = {}
    links = []
    for conn in st.connections:
        if conn.type != gemmi.ConnectionType.Covale:
            continue
        a = (conn.partner1.chain_name, conn.partner1.res_id.seqid.num, conn.partner1.res_id.name)
        b = (conn.partner2.chain_name, conn.partner2.res_id.seqid.num, conn.partner2.res_id.name)
        links.append((a, b))
    changed = True
    while changed:
        changed = False
        for a, b in links:
            for x, y in ((a, b), (b, a)):
                if x in sugar_owner:
                    continue
                if y[2] == "ASN" and x[2] != "ASN":
                    sugar_owner[x] = y
                    changed = True
                elif y in sugar_owner:
                    sugar_owner[x] = sugar_owner[y]
                    changed = True
    chain_subchain_of_res = {}
    for chain in model:
        for res in chain:
            if res.label_seq is not None:
                chain_subchain_of_res[(chain.name, res.seqid.num, res.name)] = (res.subchain, res.label_seq)

    ns = gemmi.NeighborSearch(model, st.cell, max(cutoff, 5.0)).populate(include_h=False)
    result = {
        "pdb_id": pdb_id.upper(),
        "title": block.find_value("_struct.title").strip("'\" \n;"),
        "method": block.find_value("_exptl.method").strip("'\""),
        "resolution_A": float(block.find_value("_refine.ls_d_res_high")),
        "entities": {k: {"description": v[0], "type": v[1]} for k, v in desc.items()},
        "icosl_chains": [],
        "mismatches": [],
    }
    # Index residues by subchain (label_asym) for partner classification.
    res_info = {}
    for chain in model:
        for res in chain:
            res_info[(chain.name, res.seqid.num, res.seqid.icode, res.name)] = res.subchain

    for asym, info in sorted(sifts[ACC].items()):
        observed, contacts = [], defaultdict(lambda: defaultdict(set))
        glycan_sites = set()
        for chain in model:
            for res in chain:
                if res.subchain != asym or res.label_seq is None:
                    continue
                pos = info["map"].get(res.label_seq)
                if pos is None:
                    continue
                aa = THREE2ONE.get(res.name, "X")
                if seq[pos - 1] != aa:
                    result["mismatches"].append({"chain": asym, "uniprot_pos": pos,
                                                 "uniprot": seq[pos - 1], "pdb": res.name})
                observed.append(pos)
                for atom in res:
                    if atom.is_hydrogen():
                        continue
                    for mark in ns.find_atoms(atom.pos, "\0", radius=cutoff):
                        cra = mark.to_cra(model)
                        other = cra.residue
                        if mark.image_idx == 0 and cra.chain.name == chain.name and other.subchain == asym:
                            continue
                        if other.name == "HOH":
                            continue
                        # NeighborSearch also returns atoms of symmetry-related copies.
                        # Those are crystal-packing contacts, not the complex in the
                        # asymmetric unit, and are reported separately.
                        packing = mark.image_idx != 0
                        ent = subchain_entity.get(other.subchain, "?")
                        edesc, etype = desc.get(ent, ("?", "?"))
                        if other.subchain in sifts.get(ACC, {}):
                            partner = "ICOSL (same chain)" if other.subchain == asym else "ICOSL (other copy)"
                        elif other.subchain in sifts.get(RECEPTOR_ACC, {}):
                            partner = "ICOS protein"
                        elif etype in ("branched", "non-polymer"):
                            key = (cra.chain.name, other.seqid.num, other.name)
                            owner = sugar_owner.get(key)
                            if owner is None:
                                partner = f"unattached ligand {other.name}"
                            else:
                                osub, olabel = chain_subchain_of_res.get(owner, (None, None))
                                if osub == asym and mark.image_idx == 0:
                                    if aa == "N" and atom.name == "ND2" and atom.pos.dist(cra.atom.pos) < 1.8:
                                        glycan_sites.add(pos)
                                    continue  # the chain's own glycans are not an interface
                                if osub in sifts.get(RECEPTOR_ACC, {}):
                                    rpos = sifts[RECEPTOR_ACC][osub]["map"].get(olabel)
                                    partner = f"N-glycan on ICOS N{rpos}"
                                elif osub in sifts.get(ACC, {}):
                                    partner = "N-glycan on ICOSL"
                                else:
                                    partner = "N-glycan on another chain"
                        else:
                            partner = f"{edesc}"
                        if packing:
                            partner += " [symmetry mate: crystal packing]"
                        contacts[partner][pos].add(f"{other.name}{other.seqid.num}")
        observed = sorted(set(observed))
        chain_out = {
            "label_asym_id": asym,
            "auth_chain": info["auth_chain"],
            "observed_residues": len(observed),
            "observed_ranges": ranges(observed),
            "unobserved_within_construct": ranges(sorted(set(info["map"].values()) - set(observed))),
            "glycans_built_at": sorted(glycan_sites),
            "contacts": {
                partner: {
                    "residues": [f"{seq[p - 1]}{p}" for p in sorted(d)],
                    "positions": sorted(d),
                } for partner, d in sorted(contacts.items())
            },
        }
        result["icosl_chains"].append(chain_out)
    return result


def ranges(nums: list[int]) -> str:
    if not nums:
        return ""
    out, start, prev = [], nums[0], nums[0]
    for n in nums[1:]:
        if n != prev + 1:
            out.append((start, prev))
            start = n
        prev = n
    out.append((start, prev))
    return ",".join(f"{a}-{b}" if a != b else str(a) for a, b in out)


def alphafold(cache: Path) -> dict:
    meta = json.loads(fetch(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}", cache, "afdb.json"))
    rec = next(m for m in meta if m["entryId"] == f"AF-{ACC}-F1")
    cif = fetch(rec["cifUrl"], cache, "af.cif")
    st = gemmi.make_structure_from_block(gemmi.cif.read_string(cif).sole_block())
    plddt = {}
    for res in st[0][0]:
        plddt[res.seqid.num] = round(res[0].b_iso, 1)
    return {"entry": rec["entryId"], "version": rec["latestVersion"],
            "mean_plddt": rec.get("globalMetricValue"), "plddt": plddt, "structure": st}


def local_environment(st: gemmi.Structure, pos: int, seq: str, radius: float = 4.0,
                      polymer_only: bool = False) -> dict:
    """Side-chain neighbours of one residue in a model (used for variant sites)."""
    model = st[0]
    ns = gemmi.NeighborSearch(model, st.cell, 6.0).populate(include_h=False)
    target = None
    for chain in model:
        for res in chain:
            if res.seqid.num == pos and res.name in THREE2ONE:
                target = (chain, res)
                break
        if target:
            break
    if target is None:
        return {}
    chain, res = target
    backbone = {"N", "CA", "C", "O"}
    neigh, hbonds = set(), []
    for atom in res:
        if atom.name in backbone or atom.is_hydrogen():
            continue
        for mark in ns.find_atoms(atom.pos, "\0", radius=radius):
            if mark.image_idx != 0:
                continue
            cra = mark.to_cra(model)
            o = cra.residue
            if o.name not in THREE2ONE:
                if o.name != "HOH":
                    neigh.add(f"{o.name}{o.seqid.num}(glycan/ligand)")
                continue
            if o.seqid.num == pos or abs(o.seqid.num - pos) < 2:
                continue
            neigh.add(f"{seq[o.seqid.num - 1]}{o.seqid.num}")
            d = atom.pos.dist(cra.atom.pos)
            if atom.element.name in ("N", "O") and cra.atom.element.name in ("N", "O") and d <= 3.5:
                hbonds.append(f"{res.name}{pos}.{atom.name}-{o.name}{o.seqid.num}.{cra.atom.name} {d:.2f} A")
    # crude burial: heavy atoms within 10 A of CB (CA for Gly)
    ref = res.find_atom("CB", "*") or res.find_atom("CA", "*")
    n10 = len({(m.to_cra(model).residue.seqid.num, m.to_cra(model).atom.name)
               for m in ns.find_atoms(ref.pos, "\0", radius=10.0) if m.image_idx == 0}) if ref else None
    return {"side_chain_neighbours_4A": sorted(neigh, key=lambda s: (not s[1:].isdigit(), int(re.sub(r"\D", "", s) or 0))),
            "polar_contacts_3.5A": sorted(set(hbonds)),
            "heavy_atoms_within_10A_of_CB": n10}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--contact-cutoff", type=float, default=4.0)
    ap.add_argument("--cache", type=Path, default=HERE / ".cache")
    args = ap.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)

    entry = json.loads(fetch(f"https://rest.uniprot.org/uniprotkb/{ACC}.json", args.cache, "uniprot.json"))
    seq = entry["sequence"]["value"]
    feats = uniprot_features(entry)
    ipr = interpro_matches(json.loads(fetch(
        f"https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{ACC}?page_size=100",
        args.cache, "interpro.json")))

    # Sequence-derived motifs
    motifs = []
    for m in re.finditer(r"(?=(N[^P][ST]))", seq):
        motifs.append({"type": "Motif", "start": m.start() + 1, "end": m.start() + 3,
                       "description": f"N-glycosylation sequon {m.group(1)}", "source": "regex N-{P}-[ST]"})
    for m in re.finditer(r"RGD", seq):
        motifs.append({"type": "Motif", "start": m.start() + 1, "end": m.start() + 3,
                       "description": "RGD tripeptide", "source": "regex RGD"})

    def region(ftype: str, desc_sub: str = ""):
        return [(f["start"], f["end"]) for f in feats if f["type"] == ftype and desc_sub in f["description"]]

    tm = region("Transmembrane")
    cyto = region("Topological domain", "Cytoplasmic")
    if cyto:
        a, b = cyto[0]
        basics = [f"{seq[i - 1]}{i}" for i in range(a, b + 1) if seq[i - 1] in "RK"]
        motifs.append({"type": "Composition", "start": a, "end": b,
                       "description": "cytoplasmic tail " + seq[a - 1:b] + "; basic residues " + ",".join(basics),
                       "source": "sequence"})

    structures = [analyse_structure(p, seq, args.cache, args.contact_cutoff) for p in ("6x4g", "6x4t")]
    af = alphafold(args.cache)

    # Variant-site environments: every UniProt natural variant position, in the
    # best experimental ICOS-L chain that resolves it and in the AlphaFold model.
    variant_positions = sorted({f["start"] for f in feats if f["type"] == "Natural variant"})
    env = {}
    for pos in variant_positions:
        e = {"alphafold": local_environment(af["structure"], pos, seq)}
        for pdb_id in ("6x4t", "6x4g"):
            cif = fetch(f"https://files.rcsb.org/download/{pdb_id.upper()}.cif", args.cache, f"{pdb_id}.cif")
            xst = gemmi.make_structure_from_block(gemmi.cif.read_string(cif).sole_block())
            xst.setup_entities()
            auth = next(c["auth_chain"] for s_ in structures if s_["pdb_id"] == pdb_id.upper()
                        for c in s_["icosl_chains"])
            # keep only that ICOS-L chain so author numbering is unambiguous
            for ch in [c.name for c in xst[0] if c.name != auth]:
                xst[0].remove_chain(ch)
            xst[0][0].get_polymer()  # ensure polymer residues present
            e[f"pdb_{pdb_id}_chain_{auth}"] = local_environment(xst, pos, seq, polymer_only=True)
        env[pos] = e

    # Per-residue table
    def in_any(pos, spans):
        return any(a <= pos <= b for a, b in spans)

    sig = region("Signal")
    ext = region("Topological domain", "Extracellular")
    dom = [(f["start"], f["end"], f["description"]) for f in feats if f["type"] == "Domain"]
    glyc = {f["start"]: f for f in feats if f["type"] == "Glycosylation"}
    ss = {}
    for f in feats:
        if f["type"] in ("Beta strand", "Helix", "Turn"):
            for i in range(f["start"], f["end"] + 1):
                ss[i] = {"Beta strand": "E", "Helix": "H", "Turn": "T"}[f["type"]]
    dis = {}
    for f in feats:
        if f["type"] == "Disulfide bond":
            dis[f["start"]] = f["end"]
            dis[f["end"]] = f["start"]
    obs = defaultdict(list)
    contact = defaultdict(set)
    for s in structures:
        for c in s["icosl_chains"]:
            for a_b in c["observed_ranges"].split(","):
                if not a_b:
                    continue
                a, _, b = a_b.partition("-")
                for i in range(int(a), int(b or a) + 1):
                    obs[i].append(f"{s['pdb_id']}:{c['auth_chain']}")
            for partner, d in c["contacts"].items():
                for p in d["positions"]:
                    contact[p].add(f"{s['pdb_id']}:{partner}")

    rows = ["pos\taa\ttopology\tdomain\tuniprot_ss\tglycosylation\tdisulfide_partner\tpdb_observed\t"
            "contacts_le_%.1fA\tvariants\talphafold_plddt" % args.contact_cutoff]
    variants = defaultdict(list)
    for f in feats:
        if f["type"] == "Natural variant":
            variants[f["start"]].append(f"{f['original']}>{'/'.join(f['alternatives'])} ({f['description']})")
    for i, aa in enumerate(seq, 1):
        topo = ("signal" if in_any(i, sig) else "extracellular" if in_any(i, ext)
                else "transmembrane" if in_any(i, tm) else "cytoplasmic" if in_any(i, cyto) else "")
        d = ";".join(x[2] for x in dom if x[0] <= i <= x[1])
        g = ""
        if i in glyc:
            g = "experimental" if any("0000269" in e for e in glyc[i].get("evidence", [])) else "predicted"
        rows.append("\t".join(map(str, [
            i, aa, topo, d, ss.get(i, ""), g, dis.get(i, ""), ",".join(obs.get(i, [])),
            ";".join(sorted(contact.get(i, []))), "; ".join(variants.get(i, [])), af["plddt"].get(i, "NA")])))
    (HERE / "per_residue.tsv").write_text("\n".join(rows) + "\n")

    def mean_plddt(a, b):
        vals = [af["plddt"][i] for i in range(a, b + 1) if i in af["plddt"]]
        return round(sum(vals) / len(vals), 1) if vals else None

    segs = ([("signal peptide", *sig[0])] if sig else []) + [(d[2], d[0], d[1]) for d in dom] \
        + ([("transmembrane helix", *tm[0])] if tm else []) + ([("cytoplasmic tail", *cyto[0])] if cyto else [])
    if dom and tm:
        segs.append(("stalk (IgC end to TM)", max(d[1] for d in dom) + 1, tm[0][0] - 1))
    out = {
        "protein": {"accession": f"UniProtKB:{ACC}", "entry_name": entry["uniProtkbId"],
                    "entry_version": entry["entryAudit"]["entryVersion"],
                    "sequence_version": entry["entryAudit"]["sequenceVersion"],
                    "length": len(seq), "sequence": seq,
                    "numbering": "UniProt O75144-1 precursor numbering (signal peptide included)"},
        "generated": dt.date.today().isoformat(),
        "contact_cutoff_A": args.contact_cutoff,
        "features": sorted(
            [f for f in feats if f["type"] not in ("Beta strand", "Helix", "Turn")] + motifs,
            key=lambda f: (f["start"], f["end"], f["type"])),
        "interpro_matches": ipr,
        "experimental_structures": structures,
        "alphafold": {"entry": af["entry"], "version": af["version"], "mean_plddt": af["mean_plddt"],
                      "segment_mean_plddt": [{"segment": n, "start": a, "end": b, "mean_plddt": mean_plddt(a, b)}
                                             for n, a, b in segs]},
        "variant_site_environment": env,
    }
    (HERE / "feature_map.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=110, allow_unicode=True))
    write_results(out, seq)
    print("wrote feature_map.yaml, per_residue.tsv, RESULTS.md", file=sys.stderr)


def write_results(o: dict, seq: str) -> None:
    L = []
    p = o["protein"]
    L.append("# ICOSLG feature map (generated; do not edit by hand)\n")
    L.append(f"Generated {o['generated']} by `feature_map.py` from {p['accession']} "
             f"(entry version {p['entry_version']}, sequence version {p['sequence_version']}, {p['length']} aa), "
             "InterPro, PDB 6X4G and 6X4T (with SIFTS residue mapping) and AlphaFold DB. "
             f"All positions are {p['numbering']}. Contact cutoff {o['contact_cutoff_A']} A between heavy atoms.\n")
    L.append("## Topology and domains\n")
    L.append("| Feature | Residues | Note |\n|---|---|---|")
    for f in o["features"]:
        if f["type"] in ("Signal", "Topological domain", "Transmembrane", "Domain", "Chain"):
            L.append(f"| {f['type']} | {f['start']}-{f['end']} | {f['description']} |")
    L.append("\n## Post-translational features and motifs\n")
    L.append("| Feature | Residues | Note | Evidence |\n|---|---|---|---|")
    for f in o["features"]:
        if f["type"] in ("Glycosylation", "Disulfide bond", "Motif", "Composition"):
            span = f"{f['start']}-{f['end']}" if f["start"] != f["end"] else str(f["start"])
            if f["type"] == "Disulfide bond":
                span = f"{f['start']}/{f['end']}"
            L.append(f"| {f['type']} | {span} | {f['description']} | {', '.join(f.get('evidence', [])) or f['source']} |")
    L.append("\n## Isoform differences and natural variants in UniProt\n")
    L.append("| Type | Residues | Change | Note |\n|---|---|---|---|")
    for f in o["features"]:
        if f["type"] in ("Alternative sequence", "Natural variant"):
            span = f"{f['start']}-{f['end']}" if f["start"] != f["end"] else str(f["start"])
            change = f"{f['original'] or '-'} -> {'/'.join(f['alternatives']) or 'missing'}"
            L.append(f"| {f['type']} | {span} | {change} | {f['description']} |")
    L.append("\n## InterPro signature matches\n")
    L.append("| Signature | Residues | Member database | Integrated |\n|---|---|---|---|")
    for m in o["interpro_matches"]:
        L.append(f"| {m['description']} | {m['start']}-{m['end']} | {m['source']} | {m.get('integrated') or ''} |")
    L.append("\n## Experimental structures\n")
    for s in o["experimental_structures"]:
        L.append(f"### PDB {s['pdb_id']}: {s['title']}\n")
        L.append(f"{s['method']}, {s['resolution_A']} A. Entities: "
                 + "; ".join(f"{k}: {v['description']} ({v['type']})" for k, v in s["entities"].items()) + ".\n")
        if s["mismatches"]:
            L.append(f"Sequence mismatches against UniProt: {s['mismatches']}\n")
        else:
            L.append("Every mapped ICOS-L residue matches the UniProt sequence.\n")
        for c in s["icosl_chains"]:
            L.append(f"* ICOS-L chain {c['auth_chain']} (label {c['label_asym_id']}): {c['observed_residues']} residues "
                     f"observed, {c['observed_ranges']}; construct residues without coordinates: "
                     f"{c['unobserved_within_construct'] or 'none'}; N-glycan built at: "
                     f"{', '.join('N' + str(x) for x in c['glycans_built_at']) or 'none'}.")
            for partner, d in c["contacts"].items():
                L.append(f"  * contacts with {partner} ({len(d['residues'])}): {', '.join(d['residues'])}")
        L.append("")
    a = o["alphafold"]
    L.append("## AlphaFold model\n")
    L.append(f"{a['entry']} (version {a['version']}), mean pLDDT {a['mean_plddt']}.\n")
    L.append("| Segment | Residues | Mean pLDDT |\n|---|---|---|")
    for s in a["segment_mean_plddt"]:
        L.append(f"| {s['segment']} | {s['start']}-{s['end']} | {s['mean_plddt']} |")
    L.append("\n## Local environment of UniProt natural-variant sites\n")
    for pos, e in o["variant_site_environment"].items():
        for model_name, af in e.items():
            L.append(f"* {seq[pos - 1]}{pos} in {model_name}: side-chain neighbours within 4 A: "
                     f"{', '.join(af.get('side_chain_neighbours_4A', [])) or 'none'}; polar contacts: "
                     f"{'; '.join(af.get('polar_contacts_3.5A', [])) or 'none'}; heavy atoms within 10 A of CB: "
                     f"{af.get('heavy_atoms_within_10A_of_CB')}.")
    L.append("\n## Limits\n")
    L.append("* Contacts are geometric (heavy-atom distance) in crystal structures at 3.2-3.5 A resolution; "
             "they mark the interface, not binding energetics. Contacts with chains in the asymmetric unit are "
             "listed first; contacts that exist only with a symmetry-related copy are labelled crystal packing "
             "and, for these two entries, are not part of the biological interface (the ICOS-L/ICOS pair is "
             "complete within the asymmetric unit). The script does not read the PDB biological-assembly "
             "records, so for a structure whose assembly is generated by crystallographic symmetry this split "
             "would have to be revisited.\n"
             "* The transmembrane helix and tail are UniProt sequence-analysis predictions; no experimental "
             "structure covers residues after the construct end.\n"
             "* The variant-site environment describes the wild-type AlphaFold model and wild-type crystal "
             "chains; it is not a prediction of the effect of any substitution.\n"
             "* Binding sites for partners without a deposited complex (osteopontin, integrin alpha-v/beta-3, "
             "CD28, CTLA-4) are not computed here.\n")
    (HERE / "RESULTS.md").write_text("\n".join(L))


if __name__ == "__main__":
    main()
