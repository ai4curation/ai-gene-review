#!/usr/bin/env python3
"""Residues of a UniProt protein that contact partner chains or ligands in its PDB entries.

For every PDB id in the flat file's `DR PDB` lines (or a subset given with --pdb) the mmCIF
is downloaded to a scratch directory, and for each author/software-defined biological
assembly 1 the script lists residues of the target protein with any non-hydrogen atom
within CUTOFF of
  * another copy of the same entity          (homo-oligomer interface)
  * a polymer chain of a different entity    (hetero interface; partner named from _entity)
  * a non-polymer, non-water group           (ligand contacts)
Chain identities come from the mmCIF _entity / _struct_ref records. Residue numbers are
author numbers; they are compared with the UniProt sequence and the match fraction is
reported (mismatches = engineered substitutions or numbering offsets).

The script reports data only; interpretation belongs in RESULTS.md.
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys
from collections import defaultdict
from pathlib import Path

import gemmi
import requests
import yaml

from feature_map import fmt_ranges, parse_flatfile, ranges

URLS = ["https://files.rcsb.org/download/{id}.cif",
        "https://www.ebi.ac.uk/pdbe/entry-files/download/{idl}_updated.cif"]


def download(pdb_id: str, scratch: Path, log: list):
    dest = scratch / f"{pdb_id}.cif"
    if dest.exists() and dest.stat().st_size > 0:
        log.append({"pdb_id": pdb_id, "status": "reused file already in scratch dir"})
        return dest
    for tmpl in URLS:
        url = tmpl.format(id=pdb_id, idl=pdb_id.lower())
        try:
            r = requests.get(url, timeout=120)
        except requests.RequestException as exc:
            log.append({"url": url, "status": f"request failed: {type(exc).__name__}"})
            continue
        log.append({"url": url, "status": r.status_code, "bytes": len(r.content)})
        if r.status_code == 200:
            dest.write_bytes(r.content)
            return dest
    return None


def table(block, prefix, tags):
    t = block.find(prefix, tags)
    return [[gemmi.cif.as_string(v) if not gemmi.cif.is_null(v) else None for v in row] for row in t]


def analyse(path: Path, pdb_id: str, acc: str, seq: str, cutoff: float):
    doc = gemmi.cif.read(str(path))
    block = doc.sole_block()
    ent_desc = {r[0]: {"type": r[1], "description": r[2]}
                for r in table(block, "_entity.", ["id", "type", "pdbx_description"])}
    for r in table(block, "_struct_ref.", ["entity_id", "db_name", "db_code", "pdbx_db_accession"]):
        ent_desc[r[0]].setdefault("db_refs", []).append({"db": r[1], "code": r[2], "accession": r[3]})
    title = block.find_value("_struct.title")
    st = gemmi.make_structure_from_block(block)
    st.setup_entities()
    sub2ent = {s: e.name for e in st.entities for s in e.subchains}
    target_ents = {eid for eid, d in ent_desc.items()
                   if any(ref["accession"] == acc for ref in d.get("db_refs", []))}
    res = {"pdb_id": pdb_id, "title": gemmi.cif.as_string(title) if title else None,
           "entities": [{"entity_id": k, **v} for k, v in ent_desc.items() if v["type"] != "water"],
           "target_entity_ids": sorted(target_ents)}
    if not target_ents:
        res["error"] = f"no entity with _struct_ref accession {acc}"
        return res
    model = st[0]

    # observed residues + numbering check (asymmetric unit)
    obs = {}
    for ch in model:
        nums, match, mism = [], 0, []
        for r in ch:
            if sub2ent.get(r.subchain) in target_ents and r.find_atom("CA", "*"):
                n = r.seqid.num
                nums.append(n)
                one = gemmi.find_tabulated_residue(r.name).one_letter_code.upper()
                if 1 <= n <= len(seq) and seq[n - 1] == one:
                    match += 1
                else:
                    mism.append(f"{seq[n - 1] if 1 <= n <= len(seq) else '?'}{n}->{r.name}")
        if nums:
            obs[ch.name] = {"n_residues_with_CA": len(nums), "observed_ranges": fmt_ranges(ranges(nums)),
                            "fraction_matching_uniprot_numbering": round(match / len(nums), 3),
                            "residues_differing_from_uniprot": mism}
    res["target_chains_asymmetric_unit"] = obs
    res["numbering_verified"] = bool(obs) and all(
        o["fraction_matching_uniprot_numbering"] >= 0.95 for o in obs.values())

    # assembly 1
    res["assemblies"] = [{"id": a.name, "oligomeric_details": a.oligomeric_details,
                          "author_determined": a.author_determined,
                          "software_determined": a.software_determined,
                          "special_kind": str(a.special_kind).split(".")[-1]} for a in st.assemblies]
    atoms = []  # (x, y, z, instance, entity, kind, auth_chain, resname, resnum)

    def add(chain, subchains, tr, opname):
        for r in chain:
            if subchains is not None and r.subchain not in subchains:
                continue
            eid = sub2ent.get(r.subchain)
            etype = ent_desc.get(eid, {}).get("type")
            if etype == "water" or eid is None:
                continue
            inst = f"{chain.name}/{r.subchain}" + ("" if opname is None else f"@op{opname}")
            if etype != "polymer":  # each ligand residue is its own instance
                inst += f"/{r.name}{r.seqid.num}"
            for a in r:
                if a.is_hydrogen():
                    continue
                p = tr.apply(a.pos) if tr is not None else a.pos
                atoms.append((p.x, p.y, p.z, inst, eid, etype, chain.name, r.name, r.seqid.num))

    if st.assemblies:
        asm = st.assemblies[0]
        res["assembly_used"] = asm.name
        nops = 0
        for gen in asm.generators:
            for op in gen.operators:
                nops += 1
                ident = op.transform.is_identity()
                for ch in model:
                    if gen.subchains:
                        add(ch, set(gen.subchains), None if ident else op.transform, None if ident else op.name)
                    elif ch.name in gen.chains:
                        add(ch, None, None if ident else op.transform, None if ident else op.name)
    else:
        res["assembly_used"] = "none defined; asymmetric unit used"
        for ch in model:
            add(ch, None, None, None)

    grid = defaultdict(list)
    for i, a in enumerate(atoms):
        grid[(int(a[0] // cutoff), int(a[1] // cutoff), int(a[2] // cutoff))].append(i)
    c2 = cutoff * cutoff
    homo = defaultdict(lambda: defaultdict(set))    # instance -> partner instance -> resnums
    hetero = defaultdict(lambda: defaultdict(lambda: defaultdict(set)))  # instance -> partner entity -> resnum -> partner residues
    lig = defaultdict(lambda: defaultdict(set))     # instance -> ligand name -> resnums
    for i, a in enumerate(atoms):
        if a[4] not in target_ents or a[5] != "polymer":
            continue
        gx, gy, gz = int(a[0] // cutoff), int(a[1] // cutoff), int(a[2] // cutoff)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for j in grid.get((gx + dx, gy + dy, gz + dz), ()):
                        b = atoms[j]
                        if b[3] == a[3]:
                            continue
                        if (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2 > c2:
                            continue
                        if b[5] != "polymer":
                            lig[a[3]][b[7]].add(a[8])
                        elif b[4] in target_ents:
                            homo[a[3]][b[3]].add(a[8])
                        else:
                            hetero[a[3]][b[4]][a[8]].add(f"{b[7]}{b[8]}")

    def lab(nums):
        return [f"{seq[n - 1] if 1 <= n <= len(seq) else '?'}{n}" for n in sorted(nums)]

    res["homo_interface"] = [{"chain_instance": inst, "partner_instance": p, "n_residues": len(nums),
                              "residue_numbers": sorted(nums), "residues_uniprot_aa": lab(nums)}
                             for inst, d in sorted(homo.items()) for p, nums in sorted(d.items())]
    res["hetero_interface"] = [{"chain_instance": inst, "partner_entity_id": eid,
                                "partner_description": ent_desc[eid]["description"],
                                "partner_db_refs": ent_desc[eid].get("db_refs", []),
                                "n_residues": len(d2), "residue_numbers": sorted(d2),
                                "residues_uniprot_aa": lab(d2),
                                "partner_residues_author_numbering": sorted({x for v in d2.values() for x in v},
                                                                            key=lambda s: int(s[3:]))}
                               for inst, d in sorted(hetero.items()) for eid, d2 in sorted(d.items())]
    res["ligand_contacts"] = [{"chain_instance": inst, "ligand": name, "residue_numbers": sorted(nums),
                               "residues_uniprot_aa": lab(nums)}
                              for inst, d in sorted(lig.items()) for name, nums in sorted(d.items())]
    return res


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("flatfile")
    ap.add_argument("output", help="output YAML")
    ap.add_argument("--scratch", required=True, help="directory for downloaded mmCIF files (outside the repo)")
    ap.add_argument("--pdb", action="append", help="restrict to these PDB ids (repeatable)")
    ap.add_argument("--cutoff", type=float, default=4.0, help="distance cutoff in Angstrom (default 4.0)")
    args = ap.parse_args()

    entry = parse_flatfile(Path(args.flatfile))
    acc, seq = entry["accessions"][0], entry["sequence"]
    ids = [f[1].upper() for f in entry["dr"] if f[0] == "PDB"]
    if args.pdb:
        ids = [i for i in ids if i in {p.upper() for p in args.pdb}]
    scratch = Path(args.scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    log, results = [], []
    for pid in ids:
        path = download(pid, scratch, log)
        if path is None:
            results.append({"pdb_id": pid, "error": "coordinates could not be downloaded"})
            continue
        results.append(analyse(path, pid, acc, seq, args.cutoff))
        print(f"{pid}: done", file=sys.stderr)

    # summaries over entries whose numbering was verified against the UniProt sequence
    homo_e, het_e, lig_e, obs_e = defaultdict(set), defaultdict(lambda: defaultdict(set)), defaultdict(set), defaultdict(set)
    lig_names = defaultdict(set)
    by_lig = defaultdict(lambda: defaultdict(set))
    for r in results:
        if not r.get("numbering_verified"):
            continue
        for ch, o in r["target_chains_asymmetric_unit"].items():
            for part in o["observed_ranges"].split(","):
                a, _, b = part.partition("-") if not part.startswith("-") else (part, "", "")
                for n in range(int(a), int(b or a) + 1):
                    obs_e[n].add(r["pdb_id"])
        for h in r["homo_interface"]:
            for n in h["residue_numbers"]:
                homo_e[n].add(r["pdb_id"])
        for h in r["hetero_interface"]:
            for n in h["residue_numbers"]:
                het_e[h["partner_description"]][n].add(r["pdb_id"])
        for l in r["ligand_contacts"]:
            for n in l["residue_numbers"]:
                lig_e[n].add(r["pdb_id"])
                lig_names[n].add(l["ligand"])
                by_lig[l["ligand"]][n].add(r["pdb_id"])

    def lab(n):
        return f"{seq[n - 1] if 1 <= n <= len(seq) else '?'}{n}"

    n_homo = sorted({r["pdb_id"] for r in results if r.get("homo_interface")})
    summary = {
        "entries_with_homo_interface_in_assembly_1": n_homo,
        "homo_interface_union": [lab(n) for n in sorted(homo_e)],
        "homo_interface_in_all_entries_with_homo_interface":
            [lab(n) for n in sorted(homo_e) if len(homo_e[n]) == len(n_homo)],
        "homo_interface_entry_counts": {lab(n): len(homo_e[n]) for n in sorted(homo_e)},
        "hetero_interface": {desc: {"entries": sorted({p for s in d.values() for p in s}),
                                    "union": [lab(n) for n in sorted(d)],
                                    "in_all_entries": [lab(n) for n in sorted(d)
                                                       if len(d[n]) == len({p for s in d.values() for p in s})]}
                             for desc, d in het_e.items()},
        "ligand_contacts_by_ligand": {name: {"entries": sorted({p for s in d.values() for p in s}),
                                             "residues": [lab(n) for n in sorted(d)]}
                                      for name, d in sorted(by_lig.items())},
        "observed_union_ranges": fmt_ranges(ranges(obs_e.keys())),
        "observed_in_every_verified_entry": fmt_ranges(ranges(
            [n for n in obs_e if len(obs_e[n]) == len({r["pdb_id"] for r in results if r.get("numbering_verified")})])),
    }
    per_res = {
        "n_pdb_entries_residue_modelled": {n: len(s) for n, s in sorted(obs_e.items())},
        "homo_interface_n_entries": {n: len(s) for n, s in sorted(homo_e.items())},
        "ligand_contacts": {n: ",".join(sorted(lig_names[n])) for n in sorted(lig_e)},
    }
    for desc, d in het_e.items():
        per_res[f"hetero_interface_n_entries [{desc}]"] = {n: len(s) for n, s in sorted(d.items())}

    out = {"target": {"accession": acc, "gene": entry["gene"], "length": len(seq)},
           "generated": {"date_utc": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
                         "script": Path(__file__).name, "gemmi_version": gemmi.__version__,
                         "cutoff_A": args.cutoff, "atoms": "non-hydrogen, all altlocs, model 1",
                         "assembly": "first assembly in _pdbx_struct_assembly",
                         "downloads": log},
           "summary": summary, "per_residue_summary": per_res, "entries": results}
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    Path(args.output).write_text(yaml.safe_dump(out, sort_keys=False, width=150))


if __name__ == "__main__":
    main()
