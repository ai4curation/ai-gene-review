#!/usr/bin/env python3
"""Feature map of human LTBP4 (UniProtKB Q8N2S1) on the canonical sequence.

What this script does, and from what:

* Reads the committed UniProt flat file (``../LTBP4-uniprot.txt``) for the
  canonical sequence and its features (signal peptide, EGF and TB domains,
  disulfides, glycosylation sites, disordered regions, natural variants,
  alternative-sequence features).
* Rebuilds every isoform from the ``VAR_SEQ`` features and derives a residue
  map between the canonical numbering and each isoform. With network access the
  rebuilt isoforms are checked against the isoform sequences UniProt serves.
* Scans the sequence for PROSITE-style patterns (calcium-binding EGF, Asx
  hydroxylation, N-glycosylation sequons, RGD) and for hydrophobic windows that
  could be transmembrane segments.
* Aligns the third TB (8-Cys) domain with that of LTBP1 (Q14766), whose
  disulfide exchange with the TGF-beta propeptide is experimentally
  characterised, and lists the differences.
* Asks AlphaFold DB for the model of Q8N2S1 and summarises per-residue pLDDT
  for every feature; asks PDBe whether any experimental structure maps to the
  entry.
* Converts the literature-mapped regions and residues in
  ``literature_regions.yaml`` to canonical numbering and checks each stated
  residue against the sequence.

Nothing is hardcoded: every number in ``feature_map.yaml`` is computed here. A
source that cannot be reached is recorded as ``not_retrieved`` with the error,
never filled in.

Usage::

    uv run python feature_map.py build [--offline]
    uv run python feature_map.py residue {canonical|mane|legacy} POSITION
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
UNIPROT_FILE = HERE.parent / "LTBP4-uniprot.txt"
LIT_FILE = HERE / "literature_regions.yaml"
OUT_FILE = HERE / "feature_map.yaml"

ACCESSION = "Q8N2S1"
LTBP1_ACCESSION = "Q14766"
# Which UniProt isoform each numbering scheme in the literature corresponds to.
# The RefSeq identities are checked by `check_refseq` when online.
SCHEMES = {
    "canonical": {"isoform": "Q8N2S1-1", "refseq_protein": "NP_001036009.1", "refseq_mrna": "NM_001042544"},
    "mane": {"isoform": "Q8N2S1-2", "refseq_protein": "NP_001036010.1", "refseq_mrna": "NM_001042545"},
    "legacy": {"isoform": "Q8N2S1-3", "refseq_protein": "NP_003564.2", "refseq_mrna": "NM_003573"},
}

KD = {  # Kyte-Doolittle hydropathy
    "A": 1.8, "R": -4.5, "N": -3.5, "D": -3.5, "C": 2.5, "Q": -3.5, "E": -3.5,
    "G": -0.4, "H": -3.2, "I": 4.5, "L": 3.8, "K": -3.9, "M": 1.9, "F": 2.8,
    "P": -1.6, "S": -0.8, "T": -0.7, "W": -0.9, "Y": -1.3, "V": 4.2,
}


# ----------------------------------------------------------------------------
# UniProt flat file
# ----------------------------------------------------------------------------
def parse_flat_file(text: str) -> dict:
    """Return sequence, features and PDB cross-references of a UniProt entry."""
    seq_lines = text.split("\nSQ ")[1].split("\n")[1:]
    sequence = "".join(re.sub(r"[^A-Z]", "", line) for line in seq_lines if not line.startswith("//"))
    features: list[dict] = []
    current = None
    for line in text.splitlines():
        if not line.startswith("FT   "):
            continue
        head = re.match(r"FT   (\S+)\s+(\S+)$", line)
        if head and not line.startswith("FT    "):
            ftype, loc = head.groups()
            loc = loc.split(":")[-1]
            m = re.match(r"[<>?]?(\d+)(?:\.\.[<>?]?(\d+))?$", loc)
            if not m:
                current = None
                continue
            start = int(m.group(1))
            end = int(m.group(2) or m.group(1))
            current = {"type": ftype, "start": start, "end": end, "_raw": ""}
            features.append(current)
        elif current is not None:
            current["_raw"] += (" " + line[21:]) if len(line) > 21 else ""
    for f in features:
        raw = f.pop("_raw")
        for key in ("note", "evidence", "id"):
            m = re.search(rf'/{key}="([^"]*)"', raw)
            if m:
                value = m.group(1)
                # sequence text in VAR_SEQ notes is wrapped without spaces
                f[key] = value
    pdb = re.findall(r"^DR   PDB; (\w+);", text, flags=re.M)
    entry_version = re.search(r"^DT   .*entry version (\d+)", text, flags=re.M)
    seq_version = re.search(r"^DT   .*sequence version (\d+)", text, flags=re.M)
    return {
        "sequence": sequence,
        "features": features,
        "pdb_xrefs": pdb,
        "entry_version": int(entry_version.group(1)) if entry_version else None,
        "sequence_version": int(seq_version.group(1)) if seq_version else None,
    }


def isoform_names(text: str) -> dict[str, dict]:
    """Isoform id -> {name, synonyms, vsp ids} from the ALTERNATIVE PRODUCTS block."""
    block = re.search(r"CC   -!- ALTERNATIVE PRODUCTS:(.*?)CC   -!-", text, flags=re.S)
    out: dict[str, dict] = {}
    if not block:
        return out
    flat = " ".join(line[5:].strip() for line in block.group(1).splitlines())
    for m in re.finditer(r"Name=(\S+?);(?: Synonyms=([^;]+);)? IsoId=(\S+?); Sequence=([^;]+);", flat):
        name, syn, iso, seqdesc = m.groups()
        vsps = re.findall(r"VSP_\d+", seqdesc)
        out[iso] = {"name": name, "synonyms": syn, "vsp_ids": vsps, "displayed": "Displayed" in seqdesc}
    return out


def build_isoform(canonical: str, vsp_features: list[dict]) -> tuple[str, list[int | None]]:
    """Apply VAR_SEQ features; return isoform sequence and, per isoform residue,
    the canonical position it comes from (None for isoform-specific residues)."""
    seq: list[str] = []
    origin: list[int | None] = []
    pos = 1
    for f in sorted(vsp_features, key=lambda x: x["start"]):
        while pos < f["start"]:
            seq.append(canonical[pos - 1])
            origin.append(pos)
            pos += 1
        note = f.get("note", "")
        if not note.startswith("Missing"):
            m = re.match(r"([A-Z ]+?)\s*->\s*([A-Z ]+?)\s*\(in", note)
            if not m:
                raise ValueError(f"Cannot parse VAR_SEQ note: {note!r}")
            original = m.group(1).replace(" ", "")
            replacement = m.group(2).replace(" ", "")
            observed = canonical[f["start"] - 1 : f["end"]]
            if original != observed:
                raise ValueError(f"VAR_SEQ {f.get('id')} original text does not match the sequence")
            seq.extend(replacement)
            origin.extend([None] * len(replacement))
        pos = f["end"] + 1
    while pos <= len(canonical):
        seq.append(canonical[pos - 1])
        origin.append(pos)
        pos += 1
    return "".join(seq), origin


# ----------------------------------------------------------------------------
# Network helpers (each returns (payload, error))
# ----------------------------------------------------------------------------
def fetch(url: str, timeout: int = 60, attempts: int = 4) -> tuple[bytes | None, str | None]:
    """GET with a few retries on rate limits and gateway errors."""
    error = None
    for attempt in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "feature-map-script"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read(), None
        except urllib.error.HTTPError as exc:
            error = f"HTTP {exc.code}"
            if exc.code not in (429, 500, 502, 503, 504):
                return None, error
        except Exception as exc:  # noqa: BLE001 - report any transport failure verbatim
            error = f"{type(exc).__name__}: {exc}"
        time.sleep(3 * (attempt + 1))
    return None, error


def parse_fasta(text: str) -> dict[str, str]:
    seqs: dict[str, str] = {}
    key = None
    for line in text.splitlines():
        if line.startswith(">"):
            parts = line[1:].split("|")
            key = parts[1] if len(parts) > 1 else line[1:].split()[0]
            seqs[key] = ""
        elif key:
            seqs[key] += line.strip()
    return seqs


# ----------------------------------------------------------------------------
# Sequence scans
# ----------------------------------------------------------------------------
# PROSITE PS01187 (EGF_CA): [DEQN]-x-[DEQN](2)-C-x(3,14)-C-x(3,7)-C-x-[DN]-x(4)-[FY]-x-C
EGF_CA = re.compile(r"(?=([DEQN].[DEQN]{2}C.{3,14}?C.{3,7}?C.([DN]).{4}[FY].C))")
# PROSITE PS00010 (ASX_HYDROXYL): C-x-[DN]-x(4)-[FY]-x-C-x-C
ASX_HYDROXYL = re.compile(r"(?=(C.([DN]).{4}[FY].C.C))")
SEQUON = re.compile(r"(?=(N[^P][ST]))")


def scan_egf_ca(seq: str) -> list[dict]:
    hits = []
    for m in EGF_CA.finditer(seq):
        start = m.start() + 1
        text = m.group(1)
        hits.append(
            {
                "start": start,
                "end": start + len(text) - 1,
                "calcium_ligand_consensus": [
                    f"{seq[start - 1]}{start}",
                    f"{seq[start + 1]}{start + 2}",
                    f"{seq[start + 2]}{start + 3}",
                ],
                "asx_hydroxylation_candidate": f"{m.group(2)}{m.start(2) + 1}",
            }
        )
    return hits


def hydrophobic_windows(seq: str, window: int = 19, threshold: float = 1.6) -> list[dict]:
    """Kyte-Doolittle windows at or above the classical TM threshold, merged."""
    hits: list[dict] = []
    for i in range(len(seq) - window + 1):
        score = sum(KD[a] for a in seq[i : i + window]) / window
        if score >= threshold:
            if hits and i + 1 <= hits[-1]["end"]:
                hits[-1]["end"] = i + window
                hits[-1]["max_mean_hydropathy"] = round(max(hits[-1]["max_mean_hydropathy"], score), 2)
            else:
                hits.append({"start": i + 1, "end": i + window, "max_mean_hydropathy": round(score, 2)})
    return hits


def needleman_wunsch(a: str, b: str, match: int = 2, mismatch: int = -1, gap: int = -2) -> tuple[str, str]:
    """Global alignment with a +3 bonus for aligned cysteines (TB domains are
    defined by their cysteine framework)."""
    n, m = len(a), len(b)
    score = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        score[i][0] = i * gap
    for j in range(1, m + 1):
        score[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if a[i - 1] == b[j - 1]:
                s = match + (3 if a[i - 1] == "C" else 0)
            else:
                s = mismatch - (3 if "C" in (a[i - 1], b[j - 1]) else 0)
            score[i][j] = max(score[i - 1][j - 1] + s, score[i - 1][j] + gap, score[i][j - 1] + gap)
    i, j = n, m
    out_a: list[str] = []
    out_b: list[str] = []
    while i > 0 or j > 0:
        if i > 0 and j > 0:
            if a[i - 1] == b[j - 1]:
                s = match + (3 if a[i - 1] == "C" else 0)
            else:
                s = mismatch - (3 if "C" in (a[i - 1], b[j - 1]) else 0)
            if score[i][j] == score[i - 1][j - 1] + s:
                out_a.append(a[i - 1])
                out_b.append(b[j - 1])
                i -= 1
                j -= 1
                continue
        if i > 0 and score[i][j] == score[i - 1][j] + gap:
            out_a.append(a[i - 1])
            out_b.append("-")
            i -= 1
        else:
            out_a.append("-")
            out_b.append(b[j - 1])
            j -= 1
    return "".join(reversed(out_a)), "".join(reversed(out_b))


def tb3_comparison(ltbp4: dict, ltbp1: dict) -> dict:
    def tb3(entry: dict) -> dict:
        doms = [f for f in entry["features"] if f["type"] == "DOMAIN" and f.get("note", "").startswith("TB 3")]
        if not doms:
            raise ValueError("No 'TB 3' domain feature")
        return doms[0]

    d4, d1 = tb3(ltbp4), tb3(ltbp1)
    s4 = ltbp4["sequence"][d4["start"] - 1 : d4["end"]]
    s1 = ltbp1["sequence"][d1["start"] - 1 : d1["end"]]
    a4, a1 = needleman_wunsch(s4, s1)
    p4, p1 = d4["start"] - 1, d1["start"] - 1
    columns = []
    for c4, c1 in zip(a4, a1):
        if c4 != "-":
            p4 += 1
        if c1 != "-":
            p1 += 1
        columns.append((c4, p4 if c4 != "-" else None, c1, p1 if c1 != "-" else None))
    interchain1 = sorted(
        f["start"]
        for f in ltbp1["features"]
        if f["type"] == "DISULFID" and "Interchain" in f.get("note", "") and d1["start"] <= f["start"] <= d1["end"]
    )
    interchain4 = sorted(
        f["start"]
        for f in ltbp4["features"]
        if f["type"] == "DISULFID" and "Interchain" in f.get("note", "") and d4["start"] <= f["start"] <= d4["end"]
    )
    aligned_partners = {p1_: p4_ for c4, p4_, c1, p1_ in columns if p1_ in interchain1}
    acidic_lost = [
        {"ltbp1": f"{c1}{p1_}", "ltbp4": f"{c4}{p4_}" if p4_ else "gap"}
        for c4, p4_, c1, p1_ in columns
        if c1 in "DE" and c4 not in "DE"
    ]
    acidic_kept = [
        {"ltbp1": f"{c1}{p1_}", "ltbp4": f"{c4}{p4_}"}
        for c4, p4_, c1, p1_ in columns
        if c1 in "DE" and c4 in "DE"
    ]
    qq = [m.start() + d4["start"] for m in re.finditer("QQ", s4)]
    fp = [m.start() + d1["start"] for m in re.finditer("FP", s1)]
    return {
        "ltbp4_tb3": {"start": d4["start"], "end": d4["end"], "sequence": s4},
        "ltbp1_tb3": {"accession": LTBP1_ACCESSION, "start": d1["start"], "end": d1["end"], "sequence": s1},
        "alignment": {"ltbp4": a4, "ltbp1": a1},
        "ltbp1_interchain_cysteines_with_tgfb1_lap": interchain1,
        "ltbp4_interchain_cysteines_annotated_by_similarity": interchain4,
        "ltbp4_residues_aligned_to_ltbp1_interchain_cysteines": {
            str(k): (f"{ltbp4['sequence'][v - 1]}{v}" if v else "gap") for k, v in aligned_partners.items()
        },
        "ltbp1_acidic_residues_not_acidic_in_ltbp4": acidic_lost,
        "ltbp1_acidic_residues_conserved_in_ltbp4": acidic_kept,
        "ltbp4_QQ_dipeptides_in_tb3": [f"Q{p}-Q{p + 1}" for p in qq],
        "ltbp1_FP_dipeptides_in_tb3": [f"F{p}-P{p + 1}" for p in fp],
    }


# ----------------------------------------------------------------------------
# AlphaFold / PDBe
# ----------------------------------------------------------------------------
def alphafold_plddt(accession: str, sequence: str) -> dict:
    payload, err = fetch(f"https://alphafold.ebi.ac.uk/api/prediction/{accession}")
    if err:
        return {"status": "not_retrieved", "error": err}
    models = json.loads(payload)
    if not models:
        return {"status": "no_model"}
    model = models[0]
    pdb, err = fetch(model["pdbUrl"], timeout=120)
    if err:
        return {"status": "not_retrieved", "error": f"model file: {err}"}
    plddt: dict[int, float] = {}
    residues: dict[int, str] = {}
    three = {
        "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q", "GLU": "E", "GLY": "G",
        "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P", "SER": "S",
        "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V",
    }
    for line in pdb.decode().splitlines():
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            num = int(line[22:26])
            plddt[num] = float(line[60:66])
            residues[num] = three.get(line[17:20], "X")
    model_seq = "".join(residues[i] for i in sorted(residues))
    return {
        "status": "retrieved",
        "model_id": model.get("modelEntityId"),
        "model_version": model.get("latestVersion"),
        "model_created": model.get("modelCreatedDate"),
        "model_url": model.get("pdbUrl"),
        "residues_modelled": len(plddt),
        "model_sequence_matches_canonical": model_seq == sequence,
        "plddt": plddt,
    }


def plddt_summary(plddt: dict[int, float], start: int, end: int) -> dict | None:
    values = [plddt[i] for i in range(start, end + 1) if i in plddt]
    if not values:
        return None
    return {
        "mean_plddt": round(sum(values) / len(values), 1),
        "fraction_plddt_ge_70": round(sum(v >= 70 for v in values) / len(values), 2),
    }


def pdbe_structures(accession: str) -> dict:
    payload, err = fetch(f"https://www.ebi.ac.uk/pdbe/api/mappings/best_structures/{accession}")
    if err == "HTTP 404":
        return {"status": "retrieved", "experimental_structures": []}
    if err:
        return {"status": "not_retrieved", "error": err}
    data = json.loads(payload).get(accession, [])
    return {
        "status": "retrieved",
        "experimental_structures": [
            {
                "pdb_id": e["pdb_id"],
                "chain": e["chain_id"],
                "method": e["experimental_method"],
                "resolution": e.get("resolution"),
                "unp_start": e["unp_start"],
                "unp_end": e["unp_end"],
            }
            for e in data
        ],
    }


# ----------------------------------------------------------------------------
# Numbering conversion
# ----------------------------------------------------------------------------
class Numbering:
    def __init__(self, canonical: str, isoforms: dict[str, dict]):
        self.canonical = canonical
        self.isoforms = isoforms  # iso id -> {sequence, origin}

    def to_canonical(self, scheme: str, pos: int) -> int | None:
        if scheme == "canonical":
            return pos if 1 <= pos <= len(self.canonical) else None
        iso = self.isoforms[SCHEMES[scheme]["isoform"]]
        if not 1 <= pos <= len(iso["origin"]):
            raise ValueError(f"{pos} is outside the {scheme} sequence (1-{len(iso['origin'])})")
        return iso["origin"][pos - 1]

    def from_canonical(self, scheme: str, pos: int) -> int | None:
        if scheme == "canonical":
            return pos
        iso = self.isoforms[SCHEMES[scheme]["isoform"]]
        try:
            return iso["origin"].index(pos) + 1
        except ValueError:
            return None

    def residue(self, scheme: str, pos: int) -> str:
        if scheme == "canonical":
            return self.canonical[pos - 1]
        return self.isoforms[SCHEMES[scheme]["isoform"]]["sequence"][pos - 1]

    def all_schemes(self, scheme: str, pos: int) -> dict:
        canon = self.to_canonical(scheme, pos)
        out = {"query": {"scheme": scheme, "position": pos, "residue": self.residue(scheme, pos)}}
        for name in SCHEMES:
            if canon is None:
                out[name] = pos if name == scheme else None
            else:
                out[name] = self.from_canonical(name, canon)
        return out


def load_numbering(entry: dict, text: str) -> tuple[Numbering, dict]:
    names = isoform_names(text)
    vsp = {f["id"]: f for f in entry["features"] if f["type"] == "VAR_SEQ"}
    isoforms: dict[str, dict] = {}
    for iso, info in names.items():
        seq, origin = build_isoform(entry["sequence"], [vsp[v] for v in info["vsp_ids"]])
        isoforms[iso] = {"sequence": seq, "origin": origin, **info}
    return Numbering(entry["sequence"], isoforms), names


def features_at(entry: dict, pos: int) -> list[str]:
    out = []
    for f in entry["features"]:
        if f["type"] in {"CHAIN", "VAR_SEQ", "CONFLICT"}:
            continue
        if f["type"] == "DISULFID":
            if pos in (f["start"], f["end"]):
                partner = f["end"] if pos == f["start"] else f["start"]
                label = f.get("note") or f"intrachain with C{partner}"
                out.append(f"DISULFID {f['start']}..{f['end']} ({label})")
        elif f["start"] <= pos <= f["end"]:
            out.append(f"{f['type']} {f['start']}..{f['end']} {f.get('note', '')}".strip())
    return out


# ----------------------------------------------------------------------------
# Commands
# ----------------------------------------------------------------------------
def build(offline: bool) -> None:
    text = UNIPROT_FILE.read_text()
    entry = parse_flat_file(text)
    seq = entry["sequence"]
    numbering, names = load_numbering(entry, text)

    # --- isoforms and numbering -------------------------------------------
    iso_check: dict = {"status": "not_run_offline"}
    refseq_check: dict = {"status": "not_run_offline"}
    mane_check: dict = {"status": "not_run_offline"}
    if not offline:
        payload, err = fetch(
            f"https://rest.uniprot.org/uniprotkb/search?query=accession:{ACCESSION}&format=fasta&includeIsoform=true"
        )
        if err:
            iso_check = {"status": "not_retrieved", "error": err}
        else:
            served = parse_fasta(payload.decode())
            iso_check = {"status": "retrieved", "rebuilt_isoform_equals_uniprot_sequence": {}}
            for iso, info in numbering.isoforms.items():
                key = ACCESSION if info["displayed"] else iso
                iso_check["rebuilt_isoform_equals_uniprot_sequence"][iso] = served.get(key) == info["sequence"]
        ids = ",".join(s["refseq_protein"] for s in SCHEMES.values())
        payload, err = fetch(
            f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=protein&id={ids}&rettype=fasta"
        )
        if err:
            refseq_check = {"status": "not_retrieved", "error": err}
        else:
            refseq = {k.split()[0]: v for k, v in parse_fasta(payload.decode()).items()}
            refseq_check = {"status": "retrieved", "schemes": {}}
            for name, s in SCHEMES.items():
                rs = refseq.get(s["refseq_protein"], "")
                iso_seq = numbering.isoforms[s["isoform"]]["sequence"]
                diffs = (
                    [f"{a}{i + 1}{b}" for i, (a, b) in enumerate(zip(iso_seq, rs)) if a != b]
                    if len(rs) == len(iso_seq)
                    else None
                )
                refseq_check["schemes"][name] = {
                    "refseq_protein": s["refseq_protein"],
                    "refseq_length": len(rs),
                    "uniprot_isoform_length": len(iso_seq),
                    "identical": rs == iso_seq,
                    "substitutions_uniprot_to_refseq": diffs,
                }
        payload, err = fetch(
            "https://rest.ensembl.org/lookup/symbol/homo_sapiens/LTBP4?content-type=application/json;expand=1;mane=1"
        )
        if err:
            mane_check = {"status": "not_retrieved", "error": err}
        else:
            mane_check = {"status": "retrieved", "mane_select": None}
            for t in json.loads(payload).get("Transcript", []):
                for mane in t.get("MANE", []):
                    if mane.get("type") == "MANE_Select":
                        mane_check["mane_select"] = {
                            "ensembl_transcript": t["id"],
                            "refseq_match": mane.get("refseq_match"),
                            "protein_length": t.get("Translation", {}).get("length"),
                        }

    isoform_table = {}
    for iso, info in numbering.isoforms.items():
        origin = info["origin"]
        shared = [(i + 1, c) for i, c in enumerate(origin) if c is not None]
        offsets = sorted({c - i for i, c in shared})
        blocks = []
        for i, c in shared:
            if blocks and blocks[-1]["offset_to_canonical"] == c - i and blocks[-1]["isoform_end"] == i - 1:
                blocks[-1]["isoform_end"] = i
                blocks[-1]["canonical_end"] = c
            else:
                blocks.append(
                    {
                        "isoform_start": i,
                        "isoform_end": i,
                        "canonical_start": c,
                        "canonical_end": c,
                        "offset_to_canonical": c - i,
                    }
                )
        isoform_table[iso] = {
            "name": info["name"],
            "synonyms": info["synonyms"],
            "length": len(info["sequence"]),
            "isoform_specific_residues": sum(c is None for c in origin),
            "offsets_to_canonical": offsets,
            "shared_blocks": blocks,
            "rgd_motifs": [m.start() + 1 for m in re.finditer("RGD", info["sequence"])],
            "n_glycosylation_sequons": [m.start() + 1 for m in SEQUON.finditer(info["sequence"])],
        }

    # --- structure ------------------------------------------------------------
    af: dict = {"status": "not_run_offline"}
    pdbe: dict = {"status": "not_run_offline"}
    plddt: dict[int, float] = {}
    if not offline:
        af = alphafold_plddt(ACCESSION, seq)
        plddt = af.pop("plddt", {})
        if plddt:
            values = list(plddt.values())
            af["mean_plddt"] = round(sum(values) / len(values), 1)
            af["fraction_plddt_ge_70"] = round(sum(v >= 70 for v in values) / len(values), 2)
            af["fraction_plddt_lt_50"] = round(sum(v < 50 for v in values) / len(values), 2)
        pdbe = pdbe_structures(ACCESSION)

    # --- features -------------------------------------------------------------
    egf_ca = scan_egf_ca(seq)
    asx = [
        {"start": m.start() + 1, "end": m.start() + len(m.group(1)), "asx": f"{m.group(2)}{m.start(2) + 1}"}
        for m in ASX_HYDROXYL.finditer(seq)
    ]
    feature_rows = []
    for f in entry["features"]:
        if f["type"] not in {"SIGNAL", "CHAIN", "DOMAIN", "REGION", "TRANSMEM", "PROPEP", "PEPTIDE", "MOTIF"}:
            continue
        row = {
            "type": f["type"],
            "start": f["start"],
            "end": f["end"],
            "note": f.get("note"),
            "evidence": f.get("evidence"),
            "mane_numbering": [numbering.from_canonical("mane", f["start"]), numbering.from_canonical("mane", f["end"])],
            "legacy_numbering": [
                numbering.from_canonical("legacy", f["start"]),
                numbering.from_canonical("legacy", f["end"]),
            ],
        }
        if f["type"] == "DOMAIN":
            inside = [h for h in egf_ca if f["start"] - 6 <= h["start"] and h["end"] <= f["end"] + 1]
            if "EGF" in (f.get("note") or ""):
                row["egf_ca_pattern"] = inside[0] if inside else None
            row["cysteines"] = [i + 1 for i in range(f["start"] - 1, f["end"]) if seq[i] == "C"]
            row["disulfides"] = [
                [d["start"], d["end"]]
                for d in entry["features"]
                if d["type"] == "DISULFID" and d["start"] != d["end"] and f["start"] <= d["start"] <= f["end"]
            ]
        summary = plddt_summary(plddt, f["start"], f["end"])
        if summary:
            row["alphafold"] = summary
        feature_rows.append(row)

    point_features = {
        "n_glycosylation_sites_uniprot": [
            {"position": f["start"], "evidence": f.get("evidence")}
            for f in entry["features"]
            if f["type"] == "CARBOHYD"
        ],
        "n_glycosylation_sequons_scan": [m.start() + 1 for m in SEQUON.finditer(seq)],
        "interchain_disulfide_cysteines": [
            {"position": f["start"], "note": f.get("note"), "evidence": f.get("evidence")}
            for f in entry["features"]
            if f["type"] == "DISULFID" and "Interchain" in f.get("note", "")
        ],
        "natural_variants_uniprot": [
            {
                "position": f["start"],
                "note": f.get("note"),
                "id": f.get("id"),
                "mane_numbering": numbering.from_canonical("mane", f["start"]),
                "legacy_numbering": numbering.from_canonical("legacy", f["start"]),
                "features": features_at(entry, f["start"]),
            }
            for f in entry["features"]
            if f["type"] == "VARIANT"
        ],
        "active_site_or_binding_site_features_uniprot": [
            {"type": f["type"], "start": f["start"], "end": f["end"], "note": f.get("note")}
            for f in entry["features"]
            if f["type"] in {"ACT_SITE", "BINDING", "SITE"}
        ],
        "rgd_motifs_canonical": [m.start() + 1 for m in re.finditer("RGD", seq)],
        "asx_hydroxylation_pattern_hits": asx,
        "egf_ca_pattern_hits": len(egf_ca),
    }

    # --- topology ---------------------------------------------------------------
    signal = [f for f in entry["features"] if f["type"] == "SIGNAL"]
    signal_end = signal[0]["end"] if signal else 0
    hydrophobic = hydrophobic_windows(seq)
    topology = {
        "signal_peptide_uniprot": [{"start": f["start"], "end": f["end"], "evidence": f.get("evidence")} for f in signal],
        "transmembrane_features_uniprot": [
            {"start": f["start"], "end": f["end"]} for f in entry["features"] if f["type"] == "TRANSMEM"
        ],
        "kyte_doolittle_windows_ge_1.6": hydrophobic,
        "kyte_doolittle_windows_outside_signal_peptide": [h for h in hydrophobic if h["start"] > signal_end],
        "method": "19-residue Kyte-Doolittle mean hydropathy, threshold 1.6; a screen, not a topology predictor",
    }

    # --- TB3 vs LTBP1 -----------------------------------------------------------
    tb3: dict = {"status": "not_run_offline"}
    if not offline:
        payload, err = fetch(f"https://rest.uniprot.org/uniprotkb/{LTBP1_ACCESSION}.txt")
        if err:
            tb3 = {"status": "not_retrieved", "error": err}
        else:
            ltbp1 = parse_flat_file(payload.decode())
            tb3 = {"status": "computed", "ltbp1_entry_version": ltbp1["entry_version"], **tb3_comparison(entry, ltbp1)}

    # --- literature regions --------------------------------------------------------
    lit = yaml.safe_load(LIT_FILE.read_text())
    lit_regions = []
    for r in lit["regions"]:
        positions = [numbering.to_canonical(r["scheme"], p) for p in range(r["start"], r["end"] + 1)]
        shared = [p for p in positions if p is not None]
        row = {
            "id": r["id"],
            "label": r["label"],
            "source": r["source"],
            "as_reported": {"scheme": r["scheme"], "start": r["start"], "end": r["end"]},
            "canonical": {"start": min(shared), "end": max(shared)} if shared else None,
            "isoform_specific_residues_in_region": len(positions) - len(shared),
            "binds": r.get("binds", []),
            "does_not_bind": r.get("does_not_bind", []),
            "numbering_note": r.get("numbering_note"),
        }
        if shared:
            row["domains_covered"] = [
                f.get("note")
                for f in entry["features"]
                if f["type"] == "DOMAIN" and f["start"] >= min(shared) and f["end"] <= max(shared)
            ]
            summary = plddt_summary(plddt, min(shared), max(shared))
            if summary:
                row["alphafold"] = summary
        lit_regions.append(row)
    lit_residues = []
    for r in lit["residues"]:
        observed = numbering.residue(r["scheme"], r["position"])
        canon = numbering.to_canonical(r["scheme"], r["position"])
        row = {
            "id": r["id"],
            "label": r["label"],
            "source": r["source"],
            "as_reported": {"scheme": r["scheme"], "position": r["position"], "residue": observed},
            "matches_expected_residue": observed == r["expected_residue"],
            "canonical_position": canon,
            "mane_position": numbering.from_canonical("mane", canon) if canon else None,
            "legacy_position": numbering.from_canonical("legacy", canon) if canon else None,
            "features_at_canonical_position": features_at(entry, canon) if canon else [],
        }
        if canon and canon in plddt:
            row["alphafold_plddt"] = plddt[canon]
        lit_residues.append(row)

    out = {
        "generated": dt.date.today().isoformat(),
        "generated_by": "feature_map.py build" + (" --offline" if offline else ""),
        "protein": {
            "accession": ACCESSION,
            "uniprot_entry_version": entry["entry_version"],
            "uniprot_sequence_version": entry["sequence_version"],
            "canonical_length": len(seq),
            "numbering": "All positions are canonical UniProt Q8N2S1-1 numbering unless a field name says otherwise.",
        },
        "numbering_schemes": {
            name: {**s, "length": len(numbering.isoforms[s["isoform"]]["sequence"])} for name, s in SCHEMES.items()
        },
        "isoforms": isoform_table,
        "checks": {
            "uniprot_isoform_sequences": iso_check,
            "refseq_identity": refseq_check,
            "mane_select": mane_check,
        },
        "topology": topology,
        "features": feature_rows,
        "point_features": point_features,
        "tb3_lap_binding_domain_vs_ltbp1": tb3,
        "structure": {
            "experimental_pdb_cross_references_in_uniprot_file": entry["pdb_xrefs"],
            "pdbe_best_structures": pdbe,
            "alphafold": af,
        },
        "literature_regions": lit_regions,
        "literature_residues": lit_residues,
    }
    OUT_FILE.write_text(yaml.safe_dump(out, sort_keys=False, width=110, allow_unicode=True))
    print(f"wrote {OUT_FILE.relative_to(HERE)}")
    bad = [r["id"] for r in lit_residues if not r["matches_expected_residue"]]
    if bad:
        print(f"WARNING: residue identity mismatch for {bad}", file=sys.stderr)


def residue(scheme: str, pos: int) -> None:
    text = UNIPROT_FILE.read_text()
    entry = parse_flat_file(text)
    numbering, _ = load_numbering(entry, text)
    result = numbering.all_schemes(scheme, pos)
    canon = result["canonical"]
    result["features_at_canonical_position"] = features_at(entry, canon) if canon else []
    print(yaml.safe_dump(result, sort_keys=False, width=110))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("--offline", action="store_true")
    r = sub.add_parser("residue")
    r.add_argument("scheme", choices=sorted(SCHEMES))
    r.add_argument("position", type=int)
    args = parser.parse_args()
    if args.command == "build":
        build(args.offline)
    else:
        residue(args.scheme, args.position)


if __name__ == "__main__":
    main()
