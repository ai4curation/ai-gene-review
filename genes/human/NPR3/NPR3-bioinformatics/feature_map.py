# /// script
# requires-python = ">=3.11"
# dependencies = ["gemmi>=0.6", "biopython>=1.83", "pyyaml>=6"]
# ///
"""Residue-level feature map of human NPR3 / NPR-C (UniProtKB P17342, canonical isoform 1).

Everything is computed from fetched records; nothing is hardcoded except the
*inputs* named in INPUTS below (accessions, PDB ids, a distance cutoff and the rat
cytoplasmic G-protein-activating peptide reported in the literature, which is
located in the human sequence by alignment).

Run:  uv run feature_map.py            (downloads into ./data, writes ./results)
      uv run feature_map.py --residue 148 363   (look up individual positions)

Outputs
  results/feature_map.yaml    regions, sites, PDB/AlphaFold coverage, interface sets
  results/residue_table.tsv   one row per residue of the canonical sequence
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

import gemmi
import yaml
from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).parent
DATA = HERE / "data"
RESULTS = HERE / "results"

INPUTS = {
    "uniprot_accession": "P17342",
    "rat_ortholog_accession": "P41740",
    "pdb_ids": ["1JDN", "1JDP", "1YK0", "1YK1"],
    "contact_cutoff_angstrom": 4.0,
    "chloride_cutoff_angstrom": 3.6,
    # Rat NPR-C "peptide 4", the 17-residue G(i)-activating sequence of the
    # cytoplasmic domain (PMID:10364194, PMID:11303026, PMID:12676657). The papers
    # number it R469-R485 on the mature rat protein. Only the peptide string is an
    # input; its position in the rat precursor and in human NPR3 is computed.
    "rat_gi_activator_peptide": "RRNHQEESNIGKHRELR",
    # Other cytoplasmic-domain peptides tested for adenylyl cyclase inhibition in
    # PMID:11303026 (rat sequence).
    # Residues whose mutation was assayed in the literature. Only the position, the
    # expected residue and the citation are inputs; the script checks the residue
    # identity against the fetched sequence and fails if it does not match.
    "literature_sites": [
        {"position": 473, "residue": "C", "source": "PMID:8621671",
         "note": "Cys473Ala prevents constitutive homodimer formation and halves net endocytosis and lysosomal hydrolysis of ANF (human receptor in CHO cells)"},
        {"position": 508, "residue": "Y", "source": "PMID:8621671",
         "note": "Tyr508Ala (alone or with Phe538Ala) reduces net endocytosis and lysosomal hydrolysis of ANF by 40-50%"},
        {"position": 538, "residue": "F", "source": "PMID:8621671",
         "note": "Phe538Ala tested together with Tyr508Ala"},
    ],
    # Mouse Npr3 positions reported in the literature, mapped to human by alignment.
    "mouse_ortholog_accession": "P70180",
    "mouse_sites": [
        {"position": 209, "residue": "Y", "source": "PMID:27959934",
         "note": "mouse p.Tyr209Asn allele; position as reported by the paper, mapped here to the human precursor"},
    ],
    "rat_cytoplasmic_peptides": {
        "peptide_1": "KKYRITIERRNH",
        "peptide_2": "RRNHQEESNIGK",
        "peptide_3": "HRELREDSIRSH",
    },
}

URLS = {
    "uniprot": "https://rest.uniprot.org/uniprotkb/{acc}.json",
    "interpro": "https://www.ebi.ac.uk/interpro/api/entry/all/protein/uniprot/{acc}?page_size=200",
    "pdb": "https://files.rcsb.org/download/{pdb}.cif",
    "afdb_api": "https://alphafold.ebi.ac.uk/api/prediction/{acc}",
}


def fetch(url: str, dest: Path) -> Path:
    if not dest.exists():
        DATA.mkdir(exist_ok=True)
        req = urllib.request.Request(url, headers={"User-Agent": "feature-map-script"})
        with urllib.request.urlopen(req, timeout=120) as r:
            dest.write_bytes(r.read())
    return dest


def ranges(positions) -> list[list[int]]:
    out: list[list[int]] = []
    for p in sorted(set(positions)):
        if out and p == out[-1][1] + 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    return out


def aligner() -> Align.PairwiseAligner:
    a = Align.PairwiseAligner()
    a.substitution_matrix = substitution_matrices.load("BLOSUM62")
    a.open_gap_score, a.extend_gap_score = -11, -1
    a.mode = "local"
    return a


def map_to_target(query: str, target: str) -> dict[int, int]:
    """0-based query index -> 0-based target index for aligned columns."""
    aln = aligner().align(target, query)[0]
    m = {}
    for (ts, te), (qs, qe) in zip(*aln.aligned):
        for k in range(te - ts):
            m[int(qs) + k] = int(ts) + k
    return m


def uniprot_features(acc: str):
    rec = json.loads(fetch(URLS["uniprot"].format(acc=acc), DATA / f"{acc}.json").read_text())
    seq = rec["sequence"]["value"]
    feats = []
    for f in rec.get("features", []):
        loc = f["location"]
        s, e = loc["start"].get("value"), loc["end"].get("value")
        ev = sorted({(x.get("source", "") + ":" + x.get("id", "")).strip(":") or x["evidenceCode"]
                     for x in f.get("evidences", [])})
        d = {"type": f["type"], "start": s, "end": e,
             "description": f.get("description", "")}
        if f.get("ligand"):
            d["ligand"] = f["ligand"].get("name")
        if f.get("alternativeSequence"):
            alt = f["alternativeSequence"]
            d["original"] = alt.get("originalSequence", "")
            d["alternative"] = "/".join(alt.get("alternativeSequences", []))
        if f.get("featureId"):
            d["feature_id"] = f["featureId"]
        if ev:
            d["evidence"] = ev
        feats.append(d)
    return rec, seq, feats


def interpro_matches(acc: str):
    raw = json.loads(fetch(URLS["interpro"].format(acc=acc), DATA / f"{acc}.interpro.json").read_text())
    out = []
    for r in raw.get("results", []):
        md = r["metadata"]
        for p in r.get("proteins", []):
            for loc in p.get("entry_protein_locations", []):
                for frag in loc.get("fragments", []):
                    out.append({"db": md["source_database"], "id": md["accession"], "name": md["name"],
                                "type": md.get("type"), "start": frag["start"], "end": frag["end"]})
    return sorted(out, key=lambda d: (d["start"], d["db"]))


def analyse_pdb(pdb_id: str, seq: str, cutoff: float):
    path = fetch(URLS["pdb"].format(pdb=pdb_id), DATA / f"{pdb_id}.cif")
    st = gemmi.read_structure(str(path))
    st.setup_entities()
    st.remove_hydrogens()
    model = st[0]
    info = {"pdb_id": pdb_id, "method": st.info["_exptl.method"] if "_exptl.method" in st.info else None,
            "resolution_angstrom": round(st.resolution, 2) if st.resolution else None,
            "title": st.info["_struct.title"] if "_struct.title" in st.info else None,
            "receptor_chains": {}, "peptide_chains": {}}
    receptor, peptide = {}, {}  # chain name -> {residue seqid tuple: uniprot pos}
    for ent in st.entities:
        if ent.entity_type != gemmi.EntityType.Polymer:
            continue
        full = gemmi.one_letter_code(ent.full_sequence)
        m = map_to_target(full, seq)
        ident = sum(1 for q, t in m.items() if full[q] == seq[t])
        is_receptor = len(full) > 100 and ident / max(len(full), 1) > 0.8
        for sub in ent.subchains:
            for ch in model:
                span = ch.get_subchain(sub)
                if len(span) == 0:
                    continue
                if is_receptor:
                    mp = {}
                    offsets = set()
                    for res in span:
                        idx = res.label_seq - 1
                        if idx in m:
                            mp[(res.seqid.num, res.seqid.icode)] = m[idx] + 1
                            offsets.add(m[idx] + 1 - res.seqid.num)
                    receptor[ch.name] = mp
                    info["receptor_chains"][ch.name] = {
                        "construct_uniprot_range": [min(m.values()) + 1, max(m.values()) + 1],
                        "construct_identity_to_canonical": round(ident / len(m), 4),
                        "observed_ranges": ranges(mp.values()),
                        "observed_residue_count": len(mp),
                        "uniprot_minus_author_numbering": sorted(offsets),
                    }
                else:
                    peptide[ch.name] = {(r.seqid.num, r.seqid.icode) for r in span}
                    info["peptide_chains"][ch.name] = {"sequence": full,
                                                       "observed_residue_count": len(span)}
    ns = gemmi.NeighborSearch(model, st.cell, cutoff + 1).populate(include_h=False)
    hormone, dimer, chloride = defaultdict(set), set(), set()
    hormone_by_receptor_chain = defaultdict(set)
    glyco = set()
    for ch in model:
        for res in ch:
            for atom in res:
                for mark in ns.find_atoms(atom.pos, "\0", radius=cutoff):
                    if mark.image_idx != 0:
                        continue  # same asymmetric unit only: no crystal-packing contacts
                    cra = mark.to_cra(model)
                    if cra.chain.name == ch.name and cra.residue.seqid == res.seqid:
                        continue
                    key = (cra.residue.seqid.num, cra.residue.seqid.icode)
                    partner_is_receptor = (cra.chain.name in receptor
                                           and key in receptor[cra.chain.name])
                    if not partner_is_receptor:
                        continue
                    pos = receptor[cra.chain.name][key]
                    me_key = (res.seqid.num, res.seqid.icode)
                    if ch.name in peptide and me_key in peptide[ch.name]:
                        hormone[ch.name].add(pos)
                        hormone_by_receptor_chain[cra.chain.name].add(pos)
                    elif ch.name in receptor and me_key in receptor[ch.name] and ch.name != cra.chain.name:
                        dimer.add(pos)
                    elif res.name == "CL" and atom.pos.dist(cra.atom.pos) <= INPUTS["chloride_cutoff_angstrom"]:
                        chloride.add(pos)
                    elif res.name in ("NAG", "NDG", "MAN", "BMA", "FUC", "GAL") and atom.name == "C1" \
                            and cra.residue.name == "ASN" and cra.atom.name == "ND2" \
                            and atom.pos.dist(cra.atom.pos) < 1.8:
                        glyco.add(pos)
    het = sorted({res.name for ch in model for res in ch
                  if res.het_flag == "H" and res.name != "HOH"})
    info["hetero_groups"] = het
    info["hormone_contact_residues"] = {c: sorted(v) for c, v in hormone.items()}
    info["hormone_contact_residues_by_receptor_chain"] = {
        c: sorted(v) for c, v in sorted(hormone_by_receptor_chain.items())}
    info["dimer_interface_residues"] = sorted(dimer)
    info["chloride_contact_residues"] = sorted(chloride)
    info["glycosylated_asn_observed"] = sorted(glyco)
    return info


def alphafold(acc: str, n: int):
    meta = json.loads(fetch(URLS["afdb_api"].format(acc=acc), DATA / f"{acc}.afdb.json").read_text())[0]
    plddt_doc = json.loads(fetch(meta["plddtDocUrl"], DATA / f"{acc}.afdb.plddt.json").read_text())
    pl = plddt_doc["confidenceScore"]
    assert len(pl) == n, "AlphaFold model length differs from canonical sequence"
    return meta, pl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--residue", type=int, nargs="*", help="print the rows for these positions")
    args = ap.parse_args()
    acc = INPUTS["uniprot_accession"]
    rec, seq, feats = uniprot_features(acc)
    n = len(seq)
    ipr = interpro_matches(acc)

    # --- cytoplasmic G(i)-activator peptide located by alignment
    _, rat_seq, rat_feats = uniprot_features(INPUTS["rat_ortholog_accession"])
    motifs = {}
    rat_signal_end = next((f["end"] for f in rat_feats if f["type"] == "Signal"), None)
    for name, pep in {"gi_activator_17mer": INPUTS["rat_gi_activator_peptide"],
                      **INPUTS["rat_cytoplasmic_peptides"]}.items():
        i = rat_seq.find(pep)
        if i < 0:
            motifs[name] = {"rat_peptide": pep, "found_in_rat_precursor": False}
            continue
        m = map_to_target(rat_seq, seq)
        hs = [m[k] for k in range(i, i + len(pep)) if k in m]
        hseq = seq[hs[0]:hs[-1] + 1]
        motifs[name] = {
            "rat_peptide": pep,
            "rat_precursor_range": [i + 1, i + len(pep)],
            "human_range": [hs[0] + 1, hs[-1] + 1],
            "human_sequence": hseq,
            "identical_positions": sum(a == b for a, b in zip(pep, hseq)),
            "length": len(pep),
        }

    lit_sites = []
    for site in INPUTS["literature_sites"]:
        found = seq[site["position"] - 1]
        if found != site["residue"]:
            raise SystemExit(f"literature site {site} does not match sequence residue {found}")
        lit_sites.append(dict(site, residue_confirmed_in_sequence=True))
    _, mouse_seq, _ = uniprot_features(INPUTS["mouse_ortholog_accession"])
    mm = map_to_target(mouse_seq, seq)
    mouse_sites = []
    for site in INPUTS["mouse_sites"]:
        i = site["position"] - 1
        entry = dict(site, mouse_residue_found=mouse_seq[i],
                     matches_reported_residue=mouse_seq[i] == site["residue"])
        if i in mm:
            entry["human_position"] = mm[i] + 1
            entry["human_residue"] = seq[mm[i]]
        mouse_sites.append(entry)

    pdbs = [analyse_pdb(p, seq, INPUTS["contact_cutoff_angstrom"]) for p in INPUTS["pdb_ids"]]
    af_meta, plddt = alphafold(acc, n)

    # --- per-residue table
    rows = [{"pos": i + 1, "aa": seq[i]} for i in range(n)]
    def mark(col, positions, value="1"):
        for p in positions:
            if 1 <= p <= n:
                cur = rows[p - 1].get(col)
                rows[p - 1][col] = value if not cur else (cur if value in cur.split(";") else cur + ";" + value)
    region_types = {"Signal": "signal_peptide", "Transmembrane": "transmembrane", "Topological domain": None}
    for f in feats:
        if f["start"] is None or f["end"] is None:
            continue
        span = range(f["start"], f["end"] + 1)
        if f["type"] == "Signal":
            mark("topology", span, "signal_peptide")
        elif f["type"] == "Transmembrane":
            mark("topology", span, "transmembrane")
        elif f["type"] == "Topological domain":
            mark("topology", span, f["description"].lower())
        elif f["type"] == "Binding site":
            mark("uniprot_binding", span, f.get("ligand") or "ligand")
        elif f["type"] == "Glycosylation":
            mark("glycosylation", span, f["description"])
        elif f["type"] == "Disulfide bond":
            partner = f"{f['start']}-{f['end']}" if f["start"] != f["end"] else "interchain"
            mark("disulfide", [f["start"], f["end"]], partner)
        elif f["type"] in ("Helix", "Beta strand", "Turn"):
            mark("pdb_secondary_structure", span, f["type"].lower().replace(" ", "_"))
        elif f["type"] == "Natural variant":
            mark("uniprot_variant", span, f"{f.get('original','')}>{f.get('alternative','')} {f['description']}".strip())
        elif f["type"] == "Alternative sequence":
            mark("isoform_difference", span, f.get("feature_id", "VSP"))
    for d in ipr:
        mark("domains", range(d["start"], d["end"] + 1), f"{d['id']}")
    for site in lit_sites:
        mark("literature_site", [site["position"]], site["source"])
    for site in mouse_sites:
        if "human_position" in site:
            mark("literature_site", [site["human_position"]], f"mouse {site['residue']}{site['position']} {site['source']}")
    for name, mo in motifs.items():
        if "human_range" in mo:
            mark("cytoplasmic_motif", range(mo["human_range"][0], mo["human_range"][1] + 1), name)
    union_h, union_d, union_cl = set(), set(), set()
    for p in pdbs:
        obs = set()
        for c in p["receptor_chains"].values():
            for s, e in c["observed_ranges"]:
                obs.update(range(s, e + 1))
        mark("pdb_observed", obs, p["pdb_id"])
        pep_label = {tuple(sorted(v)): k for k, v in p["hormone_contact_residues"].items()}
        allh = set().union(*p["hormone_contact_residues"].values()) if p["hormone_contact_residues"] else set()
        mark("hormone_contact", allh, p["pdb_id"])
        mark("dimer_interface", p["dimer_interface_residues"], p["pdb_id"])
        mark("chloride_contact", p["chloride_contact_residues"], p["pdb_id"])
        union_h |= allh; union_d |= set(p["dimer_interface_residues"]); union_cl |= set(p["chloride_contact_residues"])
    for i, v in enumerate(plddt):
        rows[i]["alphafold_plddt"] = f"{v:.1f}"

    cols = ["pos", "aa", "topology", "domains", "pdb_observed", "pdb_secondary_structure",
            "hormone_contact", "dimer_interface", "chloride_contact", "uniprot_binding",
            "glycosylation", "disulfide", "cytoplasmic_motif", "literature_site", "isoform_difference",
            "uniprot_variant", "alphafold_plddt"]
    RESULTS.mkdir(exist_ok=True)
    with open(RESULTS / "residue_table.tsv", "w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in rows:
            fh.write("\t".join(str(r.get(c, "")) for c in cols) + "\n")

    def topo(kind):
        return ranges([r["pos"] for r in rows if r.get("topology") == kind])
    def mean(ps):
        ps = list(ps)
        return round(sum(plddt[p - 1] for p in ps) / len(ps), 1) if ps else None
    all_obs = {r["pos"] for r in rows if r.get("pdb_observed")}
    fm = {
        "protein": {
            "uniprot_accession": acc,
            "entry_name": rec["uniProtkbId"],
            "isoform": f"{acc}-1 (canonical, displayed)",
            "length": n,
            "sequence_version": rec["entryAudit"]["sequenceVersion"],
            "sequence_md5": hashlib.md5(seq.encode()).hexdigest(),
            "uniprot_entry_version": rec["entryAudit"]["entryVersion"],
            "numbering": "UniProtKB P17342 precursor numbering (signal peptide included)",
        },
        "topology": {k: topo(k) for k in ["signal_peptide", "extracellular", "transmembrane", "cytoplasmic"]},
        "domains_interpro": ipr,
        "uniprot_sites": [f for f in feats if f["type"] in
                          ("Binding site", "Glycosylation", "Disulfide bond", "Natural variant",
                           "Alternative sequence", "Sequence conflict", "Modified residue", "Region", "Motif")],
        "cytoplasmic_motifs_from_rat_peptides": motifs,
        "literature_mutagenesis_sites": lit_sites,
        "mouse_sites_mapped_to_human": mouse_sites,
        "experimental_structures": pdbs,
        "structure_derived_sets": {
            "cutoff_angstrom": INPUTS["contact_cutoff_angstrom"],
            "hormone_contact_union": sorted(union_h),
            "hormone_contact_in_all_liganded_structures": sorted(
                set.intersection(*[set().union(*p["hormone_contact_residues"].values())
                                   for p in pdbs if p["hormone_contact_residues"]])
                if any(p["hormone_contact_residues"] for p in pdbs) else []),
            "dimer_interface_union": sorted(union_d),
            "chloride_contact_union": sorted(union_cl),
            "pdb_observed_ranges_union": ranges(all_obs),
            "residues_never_observed_in_pdb": ranges(set(range(1, n + 1)) - all_obs),
        },
        "alphafold": {
            "model": af_meta.get("entryId") or af_meta.get("modelEntityId"),
            "version": af_meta.get("latestVersion"),
            "model_created": af_meta.get("modelCreatedDate"),
            "covers": [af_meta.get("uniprotStart"), af_meta.get("uniprotEnd")],
            "mean_plddt": round(sum(plddt) / n, 1),
            "mean_plddt_by_region": {
                k: mean(r["pos"] for r in rows if r.get("topology") == k)
                for k in ["signal_peptide", "extracellular", "transmembrane", "cytoplasmic"]},
            "mean_plddt_pdb_observed": mean(all_obs),
            "mean_plddt_not_in_pdb": mean(set(range(1, n + 1)) - all_obs),
            "low_confidence_ranges_plddt_below_70": ranges(i + 1 for i, v in enumerate(plddt) if v < 70),
        },
        "inputs": INPUTS,
    }
    with open(RESULTS / "feature_map.yaml", "w") as fh:
        yaml.safe_dump(fm, fh, sort_keys=False, width=110)

    if args.residue:
        for p in args.residue:
            print({k: v for k, v in rows[p - 1].items() if v != ""})
    else:
        print(f"wrote {RESULTS/'feature_map.yaml'} and residue_table.tsv ({n} residues)")


if __name__ == "__main__":
    sys.exit(main())
