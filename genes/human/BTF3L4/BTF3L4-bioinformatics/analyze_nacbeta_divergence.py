#!/usr/bin/env python3
"""Test whether the NAC-beta clade containing human BTF3L4 is "rapidly diverged".

PAINT places an IRD (Inferred from Rapid Divergence) at PANTHER node
PTN002570413 of PTHR10351, which blocks GO:0005854 (nascent polypeptide-associated
complex) and GO:0005829 (cytosol) from descending from the family root to the
BTF3L4 clade (PTHR10351:SF29).  Human BTF3L4 (Q96K17) is a leaf below that node,
which is why its GOA file carries no IBA row at all.

This script asks what the sequences say about that premise:

1. global pairwise identity of each NAC-beta protein against human BTF3, over the
   whole protein and restricted to the UniProt NAC-A/B domain;
2. whether each protein retains the N-terminal basic cluster that anchors NAC on
   the ribosome (Wegrzyn 2006; Panasenko 2009), reported as the residues that
   align to the human BTF3 cluster rather than as a hand-written motif call;
3. how many tryptic peptides BTF3L4 shares with BTF3, which bounds how well
   mass-spectrometry protein inference can tell the two paralogs apart in the
   AP-MS, co-fractionation and XL-MS datasets that support the NACA-BTF3L4
   association. What inference actually turns on is whether a peptide sequence
   occurs ANYWHERE in the other protein, not whether it appears in the other
   protein's own fully-cleaved peptide list: a peptide of one protein can sit
   inside a longer missed-cleavage peptide of the other. The two tests agree for
   this pair, and the script asserts that rather than assuming it.

Inputs are the repository's own UniProt flat files; nothing is hardcoded.
Run:  uv run python analyze_nacbeta_divergence.py  (from this directory)
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from Bio import Align
from Bio.Align import substitution_matrices

REPO = Path(__file__).resolve().parents[4]

ENTRIES = {
    "BTF3_HUMAN": "genes/human/BTF3/BTF3-uniprot.txt",
    "BTF3L4_HUMAN": "genes/human/BTF3L4/BTF3L4-uniprot.txt",
    "EGD1_YEAST": "genes/yeast/EGD1/EGD1-uniprot.txt",
    "BTT1_YEAST": "genes/yeast/BTT1/BTT1-uniprot.txt",
}

REFERENCE = "BTF3_HUMAN"


def parse_uniprot(path: Path) -> dict:
    """Return accession, sequence and the NAC-A/B domain bounds from a flat file."""
    text = path.read_text()
    accession = re.search(r"^AC   (\S+?);", text, re.M).group(1)
    seq_block = text.split("\nSQ   ", 1)[1].split("\n", 1)[1]
    sequence = re.sub(r"[^A-Z]", "", seq_block.split("//")[0])
    domain = None
    for match in re.finditer(r"^FT   DOMAIN          (\d+)\.\.(\d+)\nFT                   /note=\"([^\"]+)\"", text, re.M):
        if match.group(3) == "NAC-A/B":
            domain = (int(match.group(1)), int(match.group(2)))
    return {"accession": accession, "sequence": sequence, "nac_ab_domain": domain}


def aligner() -> Align.PairwiseAligner:
    al = Align.PairwiseAligner()
    al.substitution_matrix = substitution_matrices.load("BLOSUM62")
    al.open_gap_score = -11
    al.extend_gap_score = -1
    al.mode = "global"
    return al


def column_pairs(alignment) -> list[tuple[int | None, int | None]]:
    """Alignment columns as (ref_index, query_index) 0-based, None for a gap."""
    pairs: list[tuple[int | None, int | None]] = []
    ref_blocks, query_blocks = alignment.aligned
    ref_pos = query_pos = 0
    for (r_start, r_end), (q_start, q_end) in zip(ref_blocks, query_blocks):
        while ref_pos < r_start:
            pairs.append((ref_pos, None))
            ref_pos += 1
        while query_pos < q_start:
            pairs.append((None, query_pos))
            query_pos += 1
        for offset in range(r_end - r_start):
            pairs.append((r_start + offset, q_start + offset))
        ref_pos, query_pos = r_end, q_end
    while ref_pos < len(alignment.target):
        pairs.append((ref_pos, None))
        ref_pos += 1
    while query_pos < len(alignment.query):
        pairs.append((None, query_pos))
        query_pos += 1
    return pairs


def basic_cluster(sequence: str) -> dict | None:
    """Longest run of >=4 consecutive basic residues (K/R) and where it starts."""
    best = None
    for match in re.finditer(r"[KR]{4,}", sequence):
        if best is None or len(match.group(0)) > len(best.group(0)):
            best = match
    if best is None:
        return None
    return {"residues": best.group(0), "start": best.start() + 1, "end": best.end()}


def tryptic_peptides(sequence: str, min_length: int = 6) -> set[str]:
    """Fully-cleaved tryptic peptides of at least *min_length* residues.

    Cleaves after K or R except before P, the standard rule. Missed cleavages are
    not enumerated: the question here is whether any peptide at all distinguishes
    the two paralogs, and adding missed cleavages can only add distinguishing
    peptides, so the fully-cleaved set is the conservative case.
    """
    sites = [0]
    for i, residue in enumerate(sequence):
        if residue in "KR" and not (i + 1 < len(sequence) and sequence[i + 1] == "P"):
            sites.append(i + 1)
    sites.append(len(sequence))
    peptides = {sequence[a:b] for a, b in zip(sites, sites[1:]) if b - a >= min_length}
    return peptides


def main() -> None:
    records = {name: parse_uniprot(REPO / rel) for name, rel in ENTRIES.items()}
    ref = records[REFERENCE]
    ref_cluster = basic_cluster(ref["sequence"])
    assert ref_cluster is not None, "no basic cluster found in the reference"
    # Pad the reference cluster by three residues either side so the aligned
    # window shows its sequence context in every protein.
    win_start = max(1, ref_cluster["start"] - 3)
    win_end = min(len(ref["sequence"]), ref_cluster["end"] + 3)

    al = aligner()
    results = {
        "reference": {
            "name": REFERENCE,
            "accession": ref["accession"],
            "length": len(ref["sequence"]),
            "nac_ab_domain": ref["nac_ab_domain"],
            "basic_cluster": ref_cluster,
            "cluster_window": [win_start, win_end],
        },
        "comparisons": [],
        "basic_cluster_per_protein": {},
    }

    for name, rec in records.items():
        results["basic_cluster_per_protein"][name] = basic_cluster(rec["sequence"])
        if name == REFERENCE:
            continue
        alignment = al.align(ref["sequence"], rec["sequence"])[0]
        pairs = column_pairs(alignment)
        identical = aligned = 0
        dom_identical = dom_aligned = 0
        window_ref: list[str] = []
        window_query: list[str] = []
        d_start, d_end = ref["nac_ab_domain"]
        for r_idx, q_idx in pairs:
            if r_idx is not None and q_idx is not None:
                aligned += 1
                same = ref["sequence"][r_idx] == rec["sequence"][q_idx]
                identical += same
                if d_start <= r_idx + 1 <= d_end:
                    dom_aligned += 1
                    dom_identical += same
            if r_idx is not None and win_start <= r_idx + 1 <= win_end:
                window_ref.append(ref["sequence"][r_idx])
                window_query.append(rec["sequence"][q_idx] if q_idx is not None else "-")
        results["comparisons"].append(
            {
                "query": name,
                "accession": rec["accession"],
                "length": len(rec["sequence"]),
                "nac_ab_domain": rec["nac_ab_domain"],
                "aligned_columns": aligned,
                "identities": identical,
                "percent_identity": round(100 * identical / aligned, 1) if aligned else None,
                "nac_ab_aligned_columns": dom_aligned,
                "nac_ab_identities": dom_identical,
                "nac_ab_percent_identity": round(100 * dom_identical / dom_aligned, 1) if dom_aligned else None,
                "reference_cluster_window": "".join(window_ref),
                "query_cluster_window": "".join(window_query),
            }
        )

    ref_peptides = tryptic_peptides(ref["sequence"])
    results["tryptic_peptide_sharing"] = {
        "rule": "cleave after K or R except before P; fully cleaved; peptides of 6 or more residues",
        "reference_peptides": len(ref_peptides),
    }
    for name, rec in records.items():
        if name == REFERENCE:
            continue
        peptides = tryptic_peptides(rec["sequence"])
        shared = sorted(peptides & ref_peptides)
        not_in_list = peptides - ref_peptides
        # The inference-relevant test: a peptide only identifies this protein if its
        # sequence occurs nowhere in the reference, including inside a longer
        # missed-cleavage peptide. Set difference over peptide lists is the weaker test
        # and can call such a peptide unique.
        absent_as_substring = {p for p in peptides if p not in ref["sequence"]}
        also_in_reference_sequence = sorted(not_in_list - absent_as_substring)
        if also_in_reference_sequence:
            raise AssertionError(
                f"{name}: peptide(s) absent from the reference peptide list but present in "
                f"the reference sequence: {also_in_reference_sequence}. Report "
                "absent_as_substring, not unique_to_query, for this pair."
            )
        results["tryptic_peptide_sharing"][name] = {
            "peptides": len(peptides),
            "shared_with_reference": len(shared),
            "unique_to_query": len(not_in_list),
            "absent_from_reference_sequence": len(absent_as_substring),
            "shared_peptides": shared,
            "longest_unique_peptide": max(sorted(absent_as_substring), key=len, default=None),
        }

    out = Path(__file__).with_name("results.json")
    out.write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
