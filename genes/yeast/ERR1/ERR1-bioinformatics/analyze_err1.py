#!/usr/bin/env python3
"""Reproducible sequence evidence for the yeast ERR1 (P0CX10) GO annotation review.

The ERR1 review turns on two sequence claims that cannot be read off the
UniProt flat file alone:

A. ``paralog_identity`` -- how similar the ERR1 protein is to its ERR paralogs
   and to the characterized glycolytic enolases ENO1/ENO2.  This decides
   whether protein-level evidence can ever be ERR1-specific (ERR1 and ERR2 are
   separate loci) and how far the ISA transfers from ENO1/ENO2 have to reach.

B. ``active_site_conservation`` -- whether every catalytic, Mg(2+)- and
   substrate-binding residue UniProt annotates on P0CX10 is present in the
   aligned position of ENO1/ENO2 and the ERR paralogs.  This decides whether
   the enolase MF annotations describe an intact enzyme or a degenerate
   pseudoenzyme.

Both are computed here, never hardcoded.  Sequences come from the UniProt REST
API; the ERR1 sequence is additionally cross-checked against the local
``ERR1-uniprot.txt`` flat file, and the residue positions are parsed from that
same file rather than typed in by hand, so a UniProt refetch that moves a
feature changes the result instead of silently invalidating it.

Run with:

```bash
uv run python analyze_err1.py              # full run (needs network)
uv run python analyze_err1.py --self-test  # break-test the guards (no network)
```

The script fails loudly rather than emitting a partial section.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

import requests
from Bio import Align
from Bio.Align import substitution_matrices

HERE = Path(__file__).resolve().parent
GENE_DIR = HERE.parent
FLATFILE = GENE_DIR / "ERR1-uniprot.txt"
RESULTS_JSON = HERE / "results.json"
RESULTS_MD = HERE / "RESULTS.md"

# The reviewed entry, then every sequence the review compares it against.
QUERY = ("P0CX10", "ERR1 (and ERR2 locus; identical protein)")
TARGETS = [
    ("P0CX11", "ERR2"),
    ("P42222", "ERR3"),
    ("P00924", "ENO1"),
    ("P00925", "ENO2"),
]

UNIPROT_FASTA = "https://rest.uniprot.org/uniprotkb/{acc}.fasta"


class AnalysisError(RuntimeError):
    """Raised when an input is missing or a guard fails."""


# --------------------------------------------------------------------------
# inputs
# --------------------------------------------------------------------------
def fetch_sequence(accession: str) -> str:
    """Return the bare amino-acid sequence for ``accession`` from UniProt."""
    url = UNIPROT_FASTA.format(acc=accession)
    response = requests.get(url, timeout=60)
    if response.status_code != 200:
        raise AnalysisError(f"UniProt returned {response.status_code} for {url}")
    lines = [line for line in response.text.splitlines() if line.strip()]
    if not lines or not lines[0].startswith(">"):
        raise AnalysisError(f"{url} did not return FASTA")
    sequence = "".join(lines[1:]).upper()
    if not sequence or not set(sequence) <= set("ACDEFGHIKLMNPQRSTVWYBXZUO"):
        raise AnalysisError(f"{accession}: fetched sequence is not protein")
    return sequence


def flatfile_sequence(text: str) -> str:
    """Return the sequence from the ``SQ``/``//`` block of a UniProt flat file."""
    block: list[str] = []
    in_block = False
    for line in text.splitlines():
        if line.startswith("SQ   "):
            in_block = True
            continue
        if in_block:
            if line.startswith("//"):
                break
            block.append(line.replace(" ", ""))
    sequence = "".join(block).upper()
    if not sequence:
        raise AnalysisError(f"{FLATFILE}: no SQ block found")
    return sequence


FT_START = re.compile(r"^FT   (ACT_SITE|BINDING)\s+(\d+)(?:\.\.(\d+))?\s*$")
FT_QUALIFIER = re.compile(r'^FT                   /(note|ligand)="([^"]*)"')


@dataclass
class Site:
    """One residue position UniProt annotates as functional on the query."""

    position: int
    feature: str
    descriptions: list[str] = field(default_factory=list)

    @property
    def description(self) -> str:
        return "; ".join(dict.fromkeys(self.descriptions))


def parse_sites(text: str) -> list[Site]:
    """Parse ACT_SITE / BINDING positions (ranges expanded) from a flat file."""
    sites: dict[int, Site] = {}
    current: list[int] = []
    current_feature = ""
    for line in text.splitlines():
        start = FT_START.match(line)
        if start:
            feature, first, last = start.group(1), int(start.group(2)), start.group(3)
            current = list(range(first, int(last) + 1)) if last else [first]
            current_feature = feature
            for pos in current:
                sites.setdefault(pos, Site(position=pos, feature=feature))
            continue
        qualifier = FT_QUALIFIER.match(line)
        if qualifier is None and line.startswith("FT   "):
            # A different feature type; stop attaching qualifiers to the last one.
            current = []
            current_feature = ""
            continue
        if qualifier and current:
            label = qualifier.group(2)
            for pos in current:
                site = sites[pos]
                if current_feature == "ACT_SITE":
                    label_text = f"active site ({label})"
                else:
                    label_text = f"binds {label}"
                site.descriptions.append(label_text)
    if not sites:
        raise AnalysisError(f"{FLATFILE}: no ACT_SITE/BINDING features found")
    return [sites[pos] for pos in sorted(sites)]


# --------------------------------------------------------------------------
# alignment
# --------------------------------------------------------------------------
def make_aligner() -> Align.PairwiseAligner:
    aligner = Align.PairwiseAligner()
    aligner.mode = "global"
    aligner.substitution_matrix = substitution_matrices.load("BLOSUM62")
    aligner.open_gap_score = -11
    aligner.extend_gap_score = -1
    aligner.end_gap_score = 0.0
    return aligner


def align(query: str, target: str, aligner: Align.PairwiseAligner) -> dict:
    """Align two sequences and report identity plus a query->target position map."""
    alignment = aligner.align(query, target)[0]
    q_aln, t_aln = alignment[0], alignment[1]
    if len(q_aln) != len(t_aln):
        raise AnalysisError("aligned rows differ in length")

    identical = 0
    aligned_columns = 0  # columns where neither side is a gap
    gap_columns = 0
    mapping: dict[int, int | None] = {}
    q_pos = t_pos = 0
    for q_char, t_char in zip(q_aln, t_aln):
        if q_char != "-":
            q_pos += 1
        if t_char != "-":
            t_pos += 1
        if q_char == "-" or t_char == "-":
            gap_columns += 1
            if q_char != "-":
                mapping[q_pos] = None
            continue
        aligned_columns += 1
        mapping[q_pos] = t_pos
        if q_char == t_char:
            identical += 1

    if aligned_columns == 0:
        raise AnalysisError("alignment has no ungapped columns")

    return {
        "alignment_length": len(q_aln),
        "aligned_columns": aligned_columns,
        "gap_columns": gap_columns,
        "identical_positions": identical,
        "identity_over_alignment_pct": round(100.0 * identical / len(q_aln), 1),
        "identity_over_aligned_columns_pct": round(
            100.0 * identical / aligned_columns, 1
        ),
        "mapping": mapping,
    }


# --------------------------------------------------------------------------
# analysis
# --------------------------------------------------------------------------
def run() -> dict:
    if not FLATFILE.exists():
        raise AnalysisError(f"missing input: {FLATFILE}")
    flat_text = FLATFILE.read_text()

    query_acc, query_label = QUERY
    query_seq = fetch_sequence(query_acc)
    local_seq = flatfile_sequence(flat_text)
    if query_seq != local_seq:
        raise AnalysisError(
            f"{query_acc}: fetched sequence ({len(query_seq)} aa) does not match "
            f"the local {FLATFILE.name} SQ block ({len(local_seq)} aa); "
            "refetch the gene before trusting these numbers"
        )

    sites = parse_sites(flat_text)
    for site in sites:
        if not 1 <= site.position <= len(query_seq):
            raise AnalysisError(
                f"annotated position {site.position} is outside the "
                f"{len(query_seq)} aa {query_acc} sequence"
            )

    aligner = make_aligner()
    comparisons = []
    for acc, label in TARGETS:
        target_seq = fetch_sequence(acc)
        result = align(query_seq, target_seq, aligner)
        mapping = result.pop("mapping")

        residues = []
        for site in sites:
            t_pos = mapping.get(site.position)
            query_residue = query_seq[site.position - 1]
            if t_pos is None:
                target_residue = None
                conserved = False
            else:
                target_residue = target_seq[t_pos - 1]
                conserved = target_residue == query_residue
            residues.append(
                {
                    "query_position": site.position,
                    "query_residue": query_residue,
                    "feature": site.feature,
                    "description": site.description,
                    "target_position": t_pos,
                    "target_residue": target_residue,
                    "conserved": conserved,
                }
            )

        comparisons.append(
            {
                "accession": acc,
                "label": label,
                "length": len(target_seq),
                **result,
                "functional_residues": residues,
                "functional_residues_total": len(residues),
                "functional_residues_conserved": sum(
                    1 for r in residues if r["conserved"]
                ),
            }
        )

    return {
        "query": {
            "accession": query_acc,
            "label": query_label,
            "length": len(query_seq),
            "annotated_functional_positions": [s.position for s in sites],
        },
        "method": {
            "sequences": "UniProt REST (rest.uniprot.org, .fasta)",
            "alignment": (
                "Biopython PairwiseAligner, global, BLOSUM62, "
                "open -11 / extend -1, free end gaps"
            ),
            "identity_definition": (
                "identical positions / alignment columns (also reported over "
                "ungapped columns only)"
            ),
            "functional_positions": (
                f"ACT_SITE and BINDING features parsed from {FLATFILE.name}"
            ),
        },
        "comparisons": comparisons,
    }


def write_results(data: dict) -> None:
    RESULTS_JSON.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")

    q = data["query"]
    lines: list[str] = []
    lines.append(f"# ERR1 ({q['accession']}) — computed sequence evidence")
    lines.append("")
    lines.append(
        "All numbers below are produced by `analyze_err1.py` and stored in "
        "`results.json`. Re-run with:"
    )
    lines.append("")
    lines.append("```bash")
    lines.append("uv run python analyze_err1.py              # full run (needs network)")
    lines.append("uv run python analyze_err1.py --self-test  # break-test the guards")
    lines.append("```")
    lines.append("")
    lines.append(
        f"Sequences: {data['method']['sequences']}. The fetched {q['accession']} "
        "sequence is compared against the `SQ` block of the local "
        "`ERR1-uniprot.txt` and the run aborts if they differ. Alignment: "
        f"{data['method']['alignment']}. Identity: "
        f"{data['method']['identity_definition']}. Functional positions: "
        f"{data['method']['functional_positions']}."
    )
    lines.append("")
    lines.append(
        f"Query: **{q['accession']}** ({q['label']}), {q['length']} aa, with "
        f"{len(q['annotated_functional_positions'])} annotated functional "
        "positions ("
        + ", ".join(str(p) for p in q["annotated_functional_positions"])
        + ")."
    )
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## A. Pairwise identity to the ERR paralogs and to ENO1/ENO2")
    lines.append("")
    lines.append(
        "| comparison | accession | length (aa) | identity over alignment | "
        "identity over ungapped columns | gap columns |"
    )
    lines.append("|---|---|---|---|---|---|")
    for c in data["comparisons"]:
        lines.append(
            f"| {q['accession']} vs {c['label']} | {c['accession']} | {c['length']} | "
            f"**{c['identity_over_alignment_pct']}%** "
            f"({c['identical_positions']}/{c['alignment_length']}) | "
            f"{c['identity_over_aligned_columns_pct']}% "
            f"({c['identical_positions']}/{c['aligned_columns']}) | "
            f"{c['gap_columns']} |"
        )
    lines.append("")
    lines.append("## B. Conservation of the annotated functional residues")
    lines.append("")
    lines.append(
        "Positions are UniProt `ACT_SITE`/`BINDING` features of "
        f"{q['accession']}, mapped through each pairwise alignment."
    )
    lines.append("")
    for c in data["comparisons"]:
        lines.append(
            f"### vs {c['label']} ({c['accession']}): "
            f"{c['functional_residues_conserved']}/"
            f"{c['functional_residues_total']} conserved"
        )
        lines.append("")
        lines.append(
            f"| {q['accession']} position | residue | annotation | "
            f"{c['label']} position | residue | identical |"
        )
        lines.append("|---|---|---|---|---|---|")
        for r in c["functional_residues"]:
            target_pos = r["target_position"] if r["target_position"] else "—"
            target_res = r["target_residue"] or "—"
            lines.append(
                f"| {r['query_position']} | {r['query_residue']} | "
                f"{r['description']} | {target_pos} | {target_res} | "
                f"{'yes' if r['conserved'] else 'NO'} |"
            )
        lines.append("")

    RESULTS_MD.write_text("\n".join(lines) + "\n")


# --------------------------------------------------------------------------
# self-test: break the guards without touching the network
# --------------------------------------------------------------------------
def self_test() -> int:
    failures = []

    # flatfile_sequence must refuse a file with no SQ block
    try:
        flatfile_sequence("ID   X\n//\n")
        failures.append("flatfile_sequence accepted a file with no SQ block")
    except AnalysisError:
        pass

    # parse_sites must refuse a file with no features
    try:
        parse_sites("ID   X\nFT   CHAIN           1..10\n")
        failures.append("parse_sites accepted a file with no ACT_SITE/BINDING")
    except AnalysisError:
        pass

    # a range feature must expand to one position per residue
    sites = parse_sites(
        "FT   BINDING         5..7\n"
        'FT                   /ligand="substrate"\n'
        "FT   ACT_SITE        9\n"
        'FT                   /note="Proton donor"\n'
    )
    if [s.position for s in sites] != [5, 6, 7, 9]:
        failures.append(f"range feature expanded wrongly: {[s.position for s in sites]}")

    # identity of a sequence with itself must be 100%
    aligner = make_aligner()
    seq = "MAVSKVYARSVYDSRGNPTVEVELTTEKGVFRSIVPSGASTGVHEALEMRD"
    same = align(seq, seq, aligner)
    if same["identity_over_alignment_pct"] != 100.0:
        failures.append(f"self-identity is {same['identity_over_alignment_pct']}%")

    # a single substitution must be detected, and the position map must hold
    mutant = seq[:10] + ("A" if seq[10] != "A" else "G") + seq[11:]
    one_off = align(seq, mutant, aligner)
    if one_off["identical_positions"] != len(seq) - 1:
        failures.append(
            f"single substitution gave {one_off['identical_positions']} identities "
            f"of {len(seq)}"
        )
    if one_off["mapping"][11] != 11:
        failures.append("position map broke on an ungapped alignment")

    # a deletion must be reported as a gap, not silently absorbed
    deleted = seq[:20] + seq[23:]
    gapped = align(seq, deleted, aligner)
    if gapped["gap_columns"] != 3:
        failures.append(f"3-residue deletion gave {gapped['gap_columns']} gap columns")

    for failure in failures:
        print(f"FAIL: {failure}", file=sys.stderr)
    if failures:
        return 1
    print("self-test: all guards hold")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="break-test the guards without network access",
    )
    args = parser.parse_args()

    if args.self_test:
        return self_test()

    try:
        data = run()
    except AnalysisError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    write_results(data)
    print(f"wrote {RESULTS_JSON.name} and {RESULTS_MD.name}")
    for c in data["comparisons"]:
        print(
            f"  {data['query']['accession']} vs {c['label']} ({c['accession']}): "
            f"{c['identity_over_alignment_pct']}% identity, "
            f"{c['functional_residues_conserved']}/"
            f"{c['functional_residues_total']} functional residues conserved"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
