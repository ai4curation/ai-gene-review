"""Feature map of the canonical human PKDCC sequence (UniProtKB:Q504Y2).

Reads the committed UniProt flat file for the sequence and curated features, then
fetches (network) the UniProt JSON record, the AlphaFold DB model and the PDBe
best-structures mapping. Nothing is hardcoded: motif positions are found by
searching the sequence, the active-site neighbourhood and cysteine pairs are
measured on the AlphaFold coordinates, and a missing remote resource is reported
as missing. Writes feature_map.yaml next to this script.

Run from the repository root:
    uv run python genes/human/PKDCC/PKDCC-bioinformatics/feature_map.py
"""

from __future__ import annotations

import math
import re
from pathlib import Path
from typing import Any

import requests
import yaml
from Bio import SwissProt

HERE = Path(__file__).resolve().parent
ACCESSION = "Q504Y2"
UNIPROT_TXT = HERE.parent / "PKDCC-uniprot.txt"
KD_SCALE = {
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5, "Q": -3.5, "E": -3.5, "G": -0.4,
    "H": -3.2, "I": 4.5, "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8, "P": -1.6, "S": -0.8,
    "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}  # Kyte & Doolittle 1982


def read_record() -> SwissProt.Record:
    """The committed UniProt record."""
    with UNIPROT_TXT.open() as handle:
        return SwissProt.read(handle)


def curated_features(record: SwissProt.Record) -> list[dict[str, Any]]:
    """UniProt FT lines as start/end (1-based, inclusive) with type, note and evidence."""
    out = []
    for feature in record.features:
        qualifiers = dict(feature.qualifiers)
        out.append(
            {
                "type": feature.type,
                "start": int(feature.location.start) + 1,
                "end": int(feature.location.end),
                "note": qualifiers.get("note", qualifiers.get("ligand", "")),
                "evidence": qualifiers.get("evidence", ""),
            }
        )
    return out


def hydrophobic_segments(seq: str, window: int = 19, threshold: float = 1.6) -> list[dict[str, Any]]:
    """Merged windows whose mean Kyte-Doolittle hydropathy reaches the TM threshold (1.6)."""
    hits = []
    for i in range(len(seq) - window + 1):
        mean = sum(KD_SCALE.get(c, 0.0) for c in seq[i : i + window]) / window  # X scores 0
        if mean >= threshold:
            hits.append((i + 1, i + window, mean))
    merged: list[dict[str, Any]] = []
    for start, end, mean in hits:
        if merged and start <= merged[-1]["end"]:
            merged[-1]["end"] = end
            merged[-1]["max_mean_hydropathy"] = round(max(merged[-1]["max_mean_hydropathy"], mean), 2)
        else:
            merged.append({"start": start, "end": end, "max_mean_hydropathy": round(mean, 2)})
    return merged


def sequons(seq: str) -> list[int]:
    """Positions of Asn in N-x-[ST] sequons (x not Pro)."""
    return [m.start() + 1 for m in re.finditer(r"(?=N[^P][ST])", seq)]


def composition(seq: str, start: int, end: int) -> dict[str, float]:
    """Pro and Gly fractions of a 1-based inclusive range."""
    part = seq[start - 1 : end]
    return {aa: round(part.count(aa) / len(part), 2) for aa in "PG"}


def fetch_json(url: str) -> Any | None:
    """GET a JSON document; None on 404."""
    response = requests.get(url, timeout=60)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()


def alphafold_atoms() -> tuple[dict[str, Any], list[dict[str, Any]]]:
    """AlphaFold DB entry metadata and its ATOM records."""
    meta = fetch_json(f"https://alphafold.ebi.ac.uk/api/prediction/{ACCESSION}")
    entry = meta[0]
    text = requests.get(entry["pdbUrl"], timeout=120).text
    atoms = []
    for line in text.splitlines():
        if line.startswith("ATOM"):
            atoms.append(
                {
                    "name": line[12:16].strip(),
                    "res": line[17:20],
                    "pos": int(line[22:26]),
                    "xyz": (float(line[30:38]), float(line[38:46]), float(line[46:54])),
                    "plddt": float(line[60:66]),
                }
            )
    return entry, atoms


def plddt_runs(plddt: dict[int, float], cutoff: float = 70.0) -> list[dict[str, Any]]:
    """Maximal runs of residues at/above or below the confidence cutoff."""
    runs: list[dict[str, Any]] = []
    for pos in sorted(plddt):
        confident = plddt[pos] >= cutoff
        if runs and runs[-1]["confident"] == confident:
            runs[-1]["end"] = pos
            runs[-1]["_sum"] += plddt[pos]
        else:
            runs.append({"start": pos, "end": pos, "confident": confident, "_sum": plddt[pos]})
    for run in runs:
        run["mean_plddt"] = round(run.pop("_sum") / (run["end"] - run["start"] + 1), 1)
    return runs


def atom(atoms: list[dict[str, Any]], pos: int, name: str) -> tuple[float, float, float]:
    """Coordinates of one named atom."""
    return next(a["xyz"] for a in atoms if a["pos"] == pos and a["name"] == name)


def main() -> None:
    record = read_record()
    seq = record.sequence
    features = curated_features(record)
    doc: dict[str, Any] = {
        "accession": f"UniProtKB:{ACCESSION}",
        "entry_name": record.entry_name,
        "length": len(seq),
        "sequence_version": record.sequence_update[1],
        "uniprot_features": features,
    }

    doc["hydrophobic_segments_kd19"] = hydrophobic_segments(seq)
    doc["n_glycosylation_sequons"] = sequons(seq)
    disordered = next(f for f in features if f["type"] == "REGION")
    doc["pro_gly_content"] = {
        f"{disordered['start']}-{disordered['end']}": composition(seq, disordered["start"], disordered["end"]),
        "whole_protein": composition(seq, 1, len(seq)),
    }

    remote = fetch_json(f"https://rest.uniprot.org/uniprotkb/{ACCESSION}.json")
    doc["uniprot_live"] = {
        "sequence_identical_to_committed_file": remote["sequence"]["value"] == seq,
        "pdb_cross_references": sorted(
            x["id"] for x in remote.get("uniProtKBCrossReferences", []) if x["database"] == "PDB"
        ),
    }
    best = fetch_json(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{ACCESSION}")
    doc["pdbe_best_structures"] = (
        "none (PDBe returns 404 for this accession)"
        if best is None
        else [
            {k: s[k] for k in ("pdb_id", "chain_id", "unp_start", "unp_end", "experimental_method", "resolution")}
            for s in best[ACCESSION]
        ]
    )

    entry, atoms = alphafold_atoms()
    plddt = {a["pos"]: a["plddt"] for a in atoms if a["name"] == "CA"}
    doc["alphafold"] = {
        "model": entry.get("modelEntityId") or entry.get("entryId"),
        "version": entry.get("latestVersion"),
        "model_sequence_identical": entry.get("sequence", entry.get("uniprotSequence")) == seq,
        "residues_modelled": f"{min(plddt)}-{max(plddt)}",
        "mean_plddt": round(sum(plddt.values()) / len(plddt), 1),
        "fraction_plddt_ge_70": round(sum(v >= 70 for v in plddt.values()) / len(plddt), 2),
        "runs_at_cutoff_70": [r for r in plddt_runs(plddt) if r["end"] - r["start"] >= 4],
    }

    lys = next(f["start"] for f in features if f["type"] == "BINDING" and f["start"] == f["end"])
    asp = next(f["start"] for f in features if f["type"] == "ACT_SITE")
    nz = atom(atoms, lys, "NZ")
    near = []
    for a in atoms:
        if (a["res"], a["name"]) in {("ASP", "CG"), ("GLU", "CD")}:
            distance = math.dist(nz, a["xyz"])
            if distance <= 10.0:
                near.append({"residue": f"{seq[a['pos'] - 1]}{a['pos']}", "distance_to_lys_nz": round(distance, 1), "plddt": plddt[a["pos"]]})
    doc["active_site_geometry_alphafold"] = {
        "atp_lysine": f"K{lys}",
        "catalytic_aspartate_uniprot": f"D{asp}",
        "lysine_NZ_to_catalytic_aspartate_CG": round(math.dist(nz, atom(atoms, asp, "CG")), 1),
        "acidic_side_chains_within_10A_of_lysine_NZ": sorted(near, key=lambda x: x["distance_to_lys_nz"]),
    }

    sg = [(a["pos"], a["xyz"]) for a in atoms if a["res"] == "CYS" and a["name"] == "SG"]
    pairs = []
    for i, (p1, x1) in enumerate(sg):
        for p2, x2 in sg[i + 1 :]:
            distance = math.dist(x1, x2)
            if distance <= 3.0:
                pairs.append({"pair": f"C{p1}-C{p2}", "sg_sg_distance": round(distance, 2), "min_plddt": min(plddt[p1], plddt[p2])})
    doc["cysteines"] = {
        "positions": [p for p, _ in sg],
        "predicted_disulfides_sg_sg_le_3A": pairs,
    }

    (HERE / "feature_map.yaml").write_text(yaml.safe_dump(doc, sort_keys=False, width=110))
    print(yaml.safe_dump({k: v for k, v in doc.items() if k != "uniprot_features"}, sort_keys=False, width=110))


if __name__ == "__main__":
    main()
