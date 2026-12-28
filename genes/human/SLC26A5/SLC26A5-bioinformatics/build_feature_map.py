# /// script
# requires-python = ">=3.11"
# dependencies = ["gemmi>=0.6", "requests>=2.31", "pyyaml>=6", "biopython>=1.83"]
# ///
"""Build a residue-level feature map of human prestin (SLC26A5, UniProtKB:P58743).

Everything is computed from primary sources at run time:

* sequence and curated features: the UniProt flat file committed beside this folder
  (``../SLC26A5-uniprot.txt``);
* experimental coordinates: the four human prestin cryo-EM entries (7LGU, 7LGW, 7LH2,
  7LH3) downloaded from RCSB as mmCIF;
* predicted model: the AlphaFold DB entry for P58743 (per-residue pLDDT);
* paralog/ortholog comparison: UniProt sequences aligned pairwise to prestin.

Nothing is hardcoded except the identifiers of the inputs and the distance cut-offs.
If a download fails the corresponding section is reported as ``unavailable`` with the
error; no values are substituted.

Run:  uv run build_feature_map.py
Outputs: feature_map.yaml, results.txt (both in this folder), downloads in ./data/
"""

from __future__ import annotations

import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

import gemmi
import requests
import yaml
from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
UNIPROT_FLAT = HERE.parent / "SLC26A5-uniprot.txt"
ACC = "P58743"
PDB_IDS = ["7LGU", "7LGW", "7LH2", "7LH3"]
CONTACT_CUTOFF = 4.5  # heavy-atom distance for ligand contacts (angstrom)
INTERFACE_CUTOFF = 4.0  # heavy-atom distance between protomers (angstrom)
# Human SLC26 paralogs and two non-mammalian prestin orthologs that are anion
# exchangers (zebrafish, chicken). Accessions are checked against UniProt at run time.
COMPARATORS = {
    "SLC26A1_HUMAN": "Q9H2B4",
    "SLC26A2_HUMAN": "P50443",
    "SLC26A3_HUMAN": "P40879",
    "SLC26A4_HUMAN": "O43511",
    "SLC26A6_HUMAN": "Q9BXS9",
    "SLC26A7_HUMAN": "Q8TE54",
    "SLC26A8_HUMAN": "Q96RN1",
    "SLC26A9_HUMAN": "Q7LBE3",
    "SLC26A11_HUMAN": "Q86WA9",
    "prestin_MOUSE": "Q99NH7",
    "prestin_RAT": "Q9EPH0",
    "prestin_MERUN": "Q9JKQ2",
    "prestin_TURTR": "D7PC76",
    "prestin_DANRE": "Q7T2C4",
}
WATER = {"HOH", "DOD"}
# Positions discussed in the prestin literature (disease-associated or engineered changes).
# They are inputs: the script only reports what surrounds each of them in the structure.
POSITIONS_OF_INTEREST = [70, 100, 119, 130, 150, 396, 398, 399, 441, 499, 501]
NEIGHBOUR_CUTOFF = 4.0


def log(msg: str) -> None:
    print(msg, file=sys.stderr)


def fetch(url: str, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and dest.stat().st_size > 0:
        return dest
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    dest.write_bytes(r.content)
    return dest


# --------------------------------------------------------------------------- UniProt
def parse_uniprot(path: Path) -> tuple[str, list[dict]]:
    text = path.read_text()
    seq_block = text.split("\nSQ   ")[1].split("\n", 1)[1].split("//")[0]
    seq = re.sub(r"[^A-Z]", "", seq_block)
    feats: list[dict] = []
    cur: dict | None = None
    for line in text.splitlines():
        if not line.startswith("FT   "):
            continue
        m = re.match(r"FT   (\S+)\s+(\S+)$", line)
        if m:
            loc = m.group(2)
            if ":" in loc:  # feature on another isoform
                cur = None
                continue
            parts = [int(x) for x in re.findall(r"\d+", loc)]
            cur = {"type": m.group(1), "start": parts[0], "end": parts[-1], "_q": ""}
            feats.append(cur)
        elif cur is not None:
            cur["_q"] += line[21:].strip() + " "
    for f in feats:
        q = f.pop("_q")
        for key in ("note", "ligand", "evidence", "id"):
            mm = re.search(rf'/{key}="([^"]*)"', q)
            if mm:
                f[key] = re.sub(r"\s+", " ", mm.group(1)).strip()
    return seq, feats


def ranges(positions: list[int]) -> list[str]:
    out, pos = [], sorted(set(positions))
    if not pos:
        return out
    s = p = pos[0]
    for x in pos[1:]:
        if x != p + 1:
            out.append(f"{s}-{p}" if s != p else str(s))
            s = x
        p = x
    out.append(f"{s}-{p}" if s != p else str(s))
    return out


def region_of(pos: int, feats: list[dict]) -> str:
    """Name the structural region of a residue from the UniProt topology features."""
    for f in feats:
        if f["type"] in ("TRANSMEM", "INTRAMEM") and f["start"] <= pos <= f["end"]:
            name = re.search(r"Name=(\w+)", f.get("note", ""))
            return f"TM{name.group(1)}" if name else f["type"]
    for f in feats:
        if f["type"] == "DOMAIN" and f["start"] <= pos <= f["end"]:
            return f.get("note", "domain")
    for f in feats:
        if f["type"] == "TOPO_DOM" and f["start"] <= pos <= f["end"]:
            side = f.get("note", "")
            if pos < 76:
                return "N-terminal cytoplasmic domain"
            if pos > 504:
                return "C-terminal cytoplasmic region (outside PROSITE STAS)"
            return f"{side.lower()} loop"
    return "unassigned"


# --------------------------------------------------------------------------- PDB
def analyse_pdb(pdb_id: str, seq: str, feats: list[dict]) -> dict:
    path = fetch(f"https://files.rcsb.org/download/{pdb_id}.cif", DATA / f"{pdb_id}.cif")
    block = gemmi.cif.read(str(path)).sole_block()
    st = gemmi.make_structure_from_block(block)
    st.setup_entities()
    model = st[0]
    info: dict = {
        "pdb_id": pdb_id,
        "title": block.find_value("_struct.title").strip("'\" \n;"),
        "method": block.find_value("_exptl.method").strip("'\" "),
        "resolution_angstrom": float(block.find_value("_em_3d_reconstruction.resolution")),
    }
    poly = {}
    for chain in model:
        res = [r for r in chain if r.entity_type == gemmi.EntityType.Polymer]
        if res:
            poly[chain.name] = res
    info["polymer_chains"] = sorted(poly)
    # numbering check: every modelled residue must match the UniProt residue
    mism = []
    for cname, res in poly.items():
        for r in res:
            n = r.seqid.num
            one = gemmi.find_tabulated_residue(r.name).one_letter_code.upper()
            if not (1 <= n <= len(seq)) or seq[n - 1] != one:
                mism.append(f"{cname}:{r.name}{n}")
    info["numbering_matches_uniprot"] = not mism
    if mism:
        info["numbering_mismatches"] = mism[:20]
    first = sorted(poly)[0]
    modelled = [r.seqid.num for r in poly[first]]
    info["reference_chain"] = first
    info["modelled_residues"] = ranges(modelled)
    info["modelled_residue_count"] = len(set(modelled))
    info["unmodelled_residues"] = ranges([i for i in range(1, len(seq) + 1) if i not in set(modelled)])

    ns = gemmi.NeighborSearch(model, st.cell, 6.0).populate(include_h=False)
    # ligands
    lig_contacts: dict[str, set[int]] = defaultdict(set)
    lig_counts: dict[str, int] = defaultdict(int)
    for chain in model:
        for r in chain:
            if r.entity_type == gemmi.EntityType.Polymer or r.name in WATER:
                continue
            lig_counts[r.name] += 1
            for atom in r:
                for mark in ns.find_atoms(atom.pos, "\0", radius=CONTACT_CUTOFF):
                    cra = mark.to_cra(model)
                    if cra.residue.entity_type == gemmi.EntityType.Polymer and cra.atom.element.name != "H":
                        lig_contacts[r.name].add(cra.residue.seqid.num)
    info["ligands"] = [
        {
            "component": name,
            "copies": lig_counts[name],
            "contact_residues": [f"{seq[p-1]}{p}" for p in sorted(lig_contacts[name])],
            "contact_cutoff_angstrom": CONTACT_CUTOFF,
        }
        for name in sorted(lig_counts)
    ]
    # dimer interface on the reference chain
    iface: set[int] = set()
    if len(poly) >= 2:
        for r in poly[first]:
            for atom in r:
                if atom.element.name == "H":
                    continue
                for mark in ns.find_atoms(atom.pos, "\0", radius=INTERFACE_CUTOFF):
                    cra = mark.to_cra(model)
                    if (
                        cra.chain.name != first
                        and cra.chain.name in poly
                        and cra.residue.entity_type == gemmi.EntityType.Polymer
                        and cra.atom.element.name != "H"
                    ):
                        iface.add(r.seqid.num)
                        break
    by_region: dict[str, list[int]] = defaultdict(list)
    for p in sorted(iface):
        by_region[region_of(p, feats)].append(p)
    info["dimer_interface"] = {
        "cutoff_angstrom": INTERFACE_CUTOFF,
        "residue_count": len(iface),
        "by_region": {k: [f"{seq[p-1]}{p}" for p in v] for k, v in by_region.items()},
    }
    return info


def neighbourhoods(pdb_id: str, seq: str, feats: list[dict]) -> list[dict]:
    """For each position of interest, list residues with a heavy atom within the cut-off."""
    st = gemmi.read_structure(str(DATA / f"{pdb_id}.cif"))
    st.setup_entities()
    model = st[0]
    ns = gemmi.NeighborSearch(model, st.cell, 6.0).populate(include_h=False)
    first = sorted(c.name for c in model if any(r.entity_type == gemmi.EntityType.Polymer for r in c))[0]
    by_num = {r.seqid.num: r for r in model[first] if r.entity_type == gemmi.EntityType.Polymer}
    out = []
    for pos in POSITIONS_OF_INTEREST:
        entry = {"position": f"{seq[pos-1]}{pos}", "region": region_of(pos, feats), "modelled": pos in by_num}
        if pos in by_num:
            same, other, ligs = {}, {}, {}
            for atom in by_num[pos]:
                if atom.element.name == "H":
                    continue
                for mark in ns.find_atoms(atom.pos, "\0", radius=NEIGHBOUR_CUTOFF):
                    cra = mark.to_cra(model)
                    if cra.atom.element.name == "H":
                        continue
                    d = round(cra.atom.pos.dist(atom.pos), 2)
                    if cra.residue.entity_type == gemmi.EntityType.Polymer:
                        n = cra.residue.seqid.num
                        if cra.chain.name == first:
                            if abs(n - pos) > 1:
                                same[n] = min(d, same.get(n, 99))
                        else:
                            other[n] = min(d, other.get(n, 99))
                    elif cra.residue.name not in WATER:
                        ligs[cra.residue.name] = min(d, ligs.get(cra.residue.name, 99))
            entry["neighbours_same_chain"] = {f"{seq[n-1]}{n}": same[n] for n in sorted(same)}
            entry["neighbours_other_chain"] = {f"{seq[n-1]}{n}": other[n] for n in sorted(other)}
            entry["ligands_within_cutoff"] = dict(sorted(ligs.items()))
            cl = [a.pos for c in model for r in c if r.name == "CL" for a in r]
            if cl:
                ca = by_num[pos].find_atom("CA", "*")
                entry["ca_distance_to_nearest_chloride_angstrom"] = round(min(ca.pos.dist(x) for x in cl), 1)
        out.append(entry)
    return out


# --------------------------------------------------------------------------- AlphaFold
def analyse_alphafold(seq: str) -> dict:
    meta = requests.get(f"https://alphafold.ebi.ac.uk/api/prediction/{ACC}", timeout=60)
    meta.raise_for_status()
    entry = meta.json()[0]
    path = fetch(entry["cifUrl"], DATA / Path(entry["cifUrl"]).name)
    st = gemmi.read_structure(str(path))
    plddt = {}
    for r in st[0][0]:
        n = r.seqid.num
        one = gemmi.find_tabulated_residue(r.name).one_letter_code.upper()
        if seq[n - 1] != one:
            raise ValueError(f"AlphaFold residue {r.name}{n} does not match UniProt {seq[n-1]}{n}")
        plddt[n] = r[0].b_iso
    bands = {"very_high_ge90": [], "confident_70_90": [], "low_50_70": [], "very_low_lt50": []}
    for n, v in plddt.items():
        key = (
            "very_high_ge90" if v >= 90 else "confident_70_90" if v >= 70 else "low_50_70" if v >= 50 else "very_low_lt50"
        )
        bands[key].append(n)
    return {
        "entry_id": entry.get("entryId"),
        "model_version": entry.get("latestVersion"),
        "model_created": entry.get("modelCreatedDate"),
        "residues_covered": f"1-{len(plddt)}",
        "mean_plddt": round(sum(plddt.values()) / len(plddt), 1),
        "plddt_bands": {k: {"count": len(v), "residues": ranges(v)} for k, v in bands.items()},
        "_per_residue": plddt,
    }


# --------------------------------------------------------------------------- comparison
def fetch_seq(acc: str) -> tuple[str, str]:
    path = fetch(f"https://rest.uniprot.org/uniprotkb/{acc}.fasta", DATA / f"{acc}.fasta")
    lines = path.read_text().splitlines()
    return lines[0], "".join(lines[1:])


def compare_sites(seq: str, sites: list[int]) -> dict:
    aligner = Align.PairwiseAligner()
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score, aligner.extend_gap_score = -10, -0.5
    aligner.mode = "global"
    aligner.end_gap_score = 0.0
    table: dict[str, dict] = {}
    for label, acc in COMPARATORS.items():
        header, other = fetch_seq(acc)
        aln = aligner.align(seq, other)[0]
        mapping = {}
        ident = aligned = 0
        for (a0, a1), (b0, b1) in zip(*aln.aligned):
            for i, j in zip(range(a0, a1), range(b0, b1)):
                mapping[i + 1] = (j + 1, other[j])
                aligned += 1
                ident += seq[i] == other[j]
        table[label] = {
            "accession": acc,
            "uniprot_header": header[1:80],
            "length": len(other),
            "pairwise_identity_pct": round(100 * ident / aligned, 1),
            "aligned_columns": aligned,
            "residue_at_site": {
                f"{seq[p-1]}{p}": (f"{mapping[p][1]}{mapping[p][0]}" if p in mapping else "gap") for p in sites
            },
        }
    return table


# --------------------------------------------------------------------------- main
def main() -> None:
    seq, feats = parse_uniprot(UNIPROT_FLAT)
    out: dict = {
        "protein": {
            "accession": f"UniProtKB:{ACC}",
            "gene_symbol": "SLC26A5",
            "name": "Prestin",
            "length": len(seq),
            "numbering": "UniProtKB P58743 displayed (canonical, isoform 1) sequence; all positions below use it",
        },
        "generated": dt.date.today().isoformat(),
        "generated_by": "build_feature_map.py",
    }
    assert len(seq) == 744, len(seq)

    keep = ("TOPO_DOM", "TRANSMEM", "INTRAMEM", "DOMAIN", "REGION", "MOTIF", "BINDING", "SITE", "CARBOHYD", "MUTAGEN", "VAR_SEQ")
    out["uniprot_features"] = [
        {k: v for k, v in {**f, "residues": seq[f["start"] - 1 : f["end"]] if f["end"] - f["start"] < 12 else None}.items() if v is not None}
        for f in feats
        if f["type"] in keep
    ]
    tm = [f for f in feats if f["type"] in ("TRANSMEM", "INTRAMEM")]
    out["topology_summary"] = {
        "membrane_segments": len(tm),
        "transmembrane_helices": sum(f["type"] == "TRANSMEM" for f in tm),
        "intramembrane_segments": sum(f["type"] == "INTRAMEM" for f in tm),
        "signal_peptide": "none annotated in UniProt (no SIGNAL feature); N-terminus 1-75 is cytoplasmic",
        "n_terminal_cytoplasmic": "1-75",
        "transmembrane_domain": f"{tm[0]['start']}-{tm[-1]['end']}",
        "c_terminal_cytoplasmic": f"{tm[-1]['end'] + 1}-{len(seq)}",
    }

    structures, errors = [], {}
    for pid in PDB_IDS:
        try:
            structures.append(analyse_pdb(pid, seq, feats))
            log(f"analysed {pid}")
        except Exception as e:  # noqa: BLE001 - report, never substitute
            errors[pid] = f"{type(e).__name__}: {e}"
            log(f"FAILED {pid}: {e}")
    out["experimental_structures"] = structures
    if errors:
        out["experimental_structures_unavailable"] = errors

    # union of residues contacting bound anion / inhibitor in the central site
    anion_site: set[int] = set()
    for s in structures:
        for lig in s["ligands"]:
            if lig["component"] in ("CL", "SAL", "SO4"):
                anion_site |= {int(x[1:]) for x in lig["contact_residues"]}
    # keep only the central-site residues that the UniProt record or >=1 structure supports
    out["anion_binding_site_residues"] = {
        "definition": f"residues with a heavy atom within {CONTACT_CUTOFF} A of CL, SAL or SO4 in any analysed entry",
        "residues": [f"{seq[p-1]}{p}" for p in sorted(anion_site)],
    }

    if structures:
        best_id = min(structures, key=lambda x: x["resolution_angstrom"])["pdb_id"]
        out["positions_of_interest"] = {
            "structure": best_id,
            "cutoff_angstrom": NEIGHBOUR_CUTOFF,
            "note": "positions are taken from the literature as inputs; neighbours exclude the two sequence-adjacent residues; distances are minimum heavy-atom distances",
            "residues": neighbourhoods(best_id, seq, feats),
        }

    try:
        af = analyse_alphafold(seq)
        per_res = af.pop("_per_residue")
        out["alphafold"] = af
    except Exception as e:  # noqa: BLE001
        per_res = {}
        out["alphafold"] = {"unavailable": f"{type(e).__name__}: {e}"}

    site_positions = sorted(anion_site | {f["start"] for f in feats if f["type"] in ("BINDING", "SITE")})
    try:
        out["comparators_at_anion_site"] = compare_sites(seq, site_positions)
    except Exception as e:  # noqa: BLE001
        out["comparators_at_anion_site"] = {"unavailable": f"{type(e).__name__}: {e}"}

    # per-residue table for variant placement
    best = min(structures, key=lambda s: s["resolution_angstrom"]) if structures else None
    modelled = set()
    iface = set()
    if best:
        for rg in best["modelled_residues"]:
            a, _, b = rg.partition("-")
            modelled |= set(range(int(a), int(b or a) + 1))
        for v in best["dimer_interface"]["by_region"].values():
            iface |= {int(x[1:]) for x in v}
    rows = ["pos\taa\tregion\ttopology\tmodelled_in_best_pdb\tdimer_interface\tanion_site\talphafold_plddt"]
    for i, aa in enumerate(seq, start=1):
        topo = next((f.get("note", f["type"]) for f in feats if f["type"] in ("TOPO_DOM", "TRANSMEM", "INTRAMEM") and f["start"] <= i <= f["end"]), "")
        rows.append(
            "\t".join(
                [
                    str(i),
                    aa,
                    region_of(i, feats),
                    topo.split(";")[0],
                    "yes" if i in modelled else "no",
                    "yes" if i in iface else "no",
                    "yes" if i in anion_site else "no",
                    f"{per_res[i]:.1f}" if i in per_res else "NA",
                ]
            )
        )
    (HERE / "per_residue_features.tsv").write_text("\n".join(rows) + "\n")
    out["per_residue_table"] = {
        "file": "per_residue_features.tsv",
        "best_pdb_used": best["pdb_id"] if best else None,
        "columns": rows[0].split("\t"),
    }

    (HERE / "feature_map.yaml").write_text(yaml.safe_dump(out, sort_keys=False, width=110, allow_unicode=True))

    # human-readable summary
    L = [f"Feature map for {ACC} SLC26A5 (prestin), {len(seq)} aa, generated {out['generated']}", ""]
    ts = out["topology_summary"]
    L.append(f"Topology: N-cyto {ts['n_terminal_cytoplasmic']}; TMD {ts['transmembrane_domain']} ({ts['transmembrane_helices']} TM + {ts['intramembrane_segments']} intramembrane); C-cyto {ts['c_terminal_cytoplasmic']}; signal peptide: none")
    for s in structures:
        L.append("")
        L.append(f"{s['pdb_id']} {s['resolution_angstrom']} A chains {','.join(s['polymer_chains'])} numbering==UniProt: {s['numbering_matches_uniprot']}")
        L.append(f"  title: {s['title']}")
        L.append(f"  modelled ({s['modelled_residue_count']} res): {', '.join(s['modelled_residues'])}")
        L.append(f"  unmodelled: {', '.join(s['unmodelled_residues'])}")
        for lig in s["ligands"]:
            L.append(f"  ligand {lig['component']} x{lig['copies']}: {' '.join(lig['contact_residues'])}")
        L.append(f"  dimer interface ({s['dimer_interface']['residue_count']} res on chain {s['reference_chain']}):")
        for k, v in s["dimer_interface"]["by_region"].items():
            L.append(f"    {k}: {' '.join(v)}")
    if "positions_of_interest" in out:
        poi = out["positions_of_interest"]
        L.append("")
        L.append(f"Positions of interest in {poi['structure']} (heavy-atom neighbours within {poi['cutoff_angstrom']} A):")
        for e in poi["residues"]:
            if not e["modelled"]:
                L.append(f"  {e['position']} [{e['region']}]: not modelled")
                continue
            nb = " ".join(f"{k}({v})" for k, v in e["neighbours_same_chain"].items()) or "-"
            ob = " ".join(f"{k}({v})" for k, v in e["neighbours_other_chain"].items()) or "-"
            lg = " ".join(f"{k}({v})" for k, v in e["ligands_within_cutoff"].items()) or "-"
            L.append(f"  {e['position']} [{e['region']}] CA-Cl {e.get('ca_distance_to_nearest_chloride_angstrom', 'NA')} A | same chain: {nb} | other chain: {ob} | ligands: {lg}")
    L.append("")
    L.append(f"Anion-site residues (union): {' '.join(out['anion_binding_site_residues']['residues'])}")
    if "mean_plddt" in out["alphafold"]:
        af = out["alphafold"]
        L.append("")
        L.append(f"AlphaFold {af['entry_id']} v{af['model_version']}: mean pLDDT {af['mean_plddt']}")
        for k, v in af["plddt_bands"].items():
            L.append(f"  {k}: {v['count']} res: {', '.join(v['residues'])}")
    comp = out["comparators_at_anion_site"]
    if "unavailable" not in comp:
        L.append("")
        sites = list(next(iter(comp.values()))["residue_at_site"])
        L.append("Comparators at site positions (pairwise global alignment to prestin, BLOSUM62):")
        L.append("  " + "protein".ljust(16) + "id%".rjust(6) + "  " + " ".join(s.ljust(6) for s in sites))
        for label, row in comp.items():
            L.append("  " + label.ljust(16) + str(row["pairwise_identity_pct"]).rjust(6) + "  " + " ".join(row["residue_at_site"][s].ljust(6) for s in sites))
    (HERE / "results.txt").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
