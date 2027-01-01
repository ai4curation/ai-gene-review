"""Check whether Xenopus laevis X29/Nudt16 (Q6TEC1) retains the residues that
human NUDT16 (Q96DE0) uses to recognise inosine nucleotides, and whether the
decapping-inactive paralog TIRR/Syndesmos (Q9BRJ7) does not.

Why: several Q6TEC1 GOA rows for (d)IDP/(d)ITP phosphatase activity are ISS
transfers from Q96DE0 and Q6P3D0. Tresaugues et al. 2015 (PMID:26121039)
identify His24, Arg50, Asp52, Phe57, Glu136, Ser166 and Gln170 of human NUDT16
as the determinants of substrate/product recognition and state that they are
conserved among NUDT16 orthologs. This script tests that claim for the frog
protein directly from the UniProt sequences, rather than assuming it.

Q9BRJ7 is the internal control. Taylor and Peculis 2008 (PMID:18820299) report
that Syndesmos "lacked the amino acids critical for catalysis" and is inactive
for decapping, so a correct alignment must show it losing Nudix-box residues
that the frog keeps. If the control came out conserved too, the mapping would
be meaningless.

Run from the repository root:
    uv run python genes/XENLA/nudt16/nudt16-bioinformatics/check_substrate_residues.py
Reads data/*.fasta (downloaded from rest.uniprot.org), writes residue-check.json.
Reports what it finds, including non-conservation; nothing is hardcoded.
"""

from __future__ import annotations

import json
from pathlib import Path

from Bio import Align, SeqIO

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"

# Two panels, each with its own numbering reference. The expected residue at
# each position is asserted against the downloaded sequence before anything is
# mapped: if UniProt's canonical numbering differed from the numbering in the
# source, the run stops rather than silently mapping the wrong columns.
#
# Panel 1 is the inosine-recognition set of Tresaugues et al., in human
# numbering, because that is the numbering the paper uses and Q96DE0 is the ISS
# donor whose transfer is under review.
#
# Panel 2 is the frog's own UniProt feature table, in frog numbering: the Mn2+
# ligands from the X29 crystal structures (PMID:16472752) and the positions
# whose mutation abolishes decapping (PMID:15053875, PMID:17567574). These are
# measured on the reviewed protein itself, so they test the reverse direction:
# whether the decapping-inactive control lacks what the frog has.
PANELS = {
    "inosine_recognition": {
        "reference": "Q96DE0",
        "source": "PMID:26121039, human NUDT16-IMP structure",
        "sites": {
            24: ("H", "pi-stacks with the purine ring of IMP"),
            50: ("R", "binds two phosphate oxygens; reported strictly conserved"),
            52: ("D", "positions Arg50 via waters; reported strictly conserved"),
            57: ("F", "H-bonds hypoxanthine O6, selecting inosine"),
            59: ("G", "main-chain carbonyl coordinates a catalytic Mg2+"),
            136: ("E", "water-mediated contact to an active-site Mg2+"),
            166: ("S", "water network to the substrate ribose"),
            170: ("Q", "H-bonds hypoxanthine N1, selecting inosine"),
        },
    },
    "x29_catalytic": {
        "reference": "Q6TEC1",
        "source": "Q6TEC1 feature table (PMID:16472752, PMID:15053875, PMID:17567574)",
        # Only positions whose residue identity the record itself states, i.e.
        # the MUTAGEN features, where the substitution names the wild-type
        # residue. The BINDING features name a ligand but not a residue, so
        # including them would mean guessing letters.
        "sites": {
            88: ("R", "R->L: loss of activity, RNA-binding unaffected"),
            89: ("E", "E->Q: loss of activity; also Mn(2+) ligands 2 and 3"),
            92: ("E", "E->Q: reduced activity"),
            93: ("E", "E->Q: strongly reduced activity; also Mn(2+) ligands 1, 3"),
            150: ("E", "E->Q: loss of activity; also Mn(2+) ligands 3 and 4"),
        },
    },
}

LABELS = {
    "Q6TEC1": "Xenopus laevis X29/Nudt16 (the reviewed protein)",
    "Q96DE0": "Homo sapiens NUDT16 (ISS donor)",
    "Q6P3D0": "Mus musculus Nudt16 (the other ISS donor)",
    "Q9BRJ7": "Homo sapiens TIRR/Syndesmos, NUDT16L1 (decapping-inactive control)",
}


def load(accession: str) -> str:
    record = next(SeqIO.parse(DATA / f"{accession}.fasta", "fasta"))
    return str(record.seq)


def aligner() -> Align.PairwiseAligner:
    al = Align.PairwiseAligner(scoring="blastp")
    al.mode = "global"
    al.open_gap_score = -11
    al.extend_gap_score = -1
    al.target_end_gap_score = 0.0
    al.query_end_gap_score = 0.0
    return al


def map_positions(ref: str, query: str) -> tuple[dict[int, int | None], float, int]:
    """Align query to ref; return ref position -> query position (1-based)."""
    alignment = aligner().align(ref, query)[0]
    mapping: dict[int, int | None] = {}
    identities = 0
    columns = 0
    ref_i = query_i = 0
    for ref_chunk, query_chunk in zip(*alignment.aligned):
        # Positions between the previous block and this one are unaligned.
        for gap_pos in range(ref_i, ref_chunk[0]):
            mapping[gap_pos + 1] = None
        ref_i, query_i = int(ref_chunk[0]), int(query_chunk[0])
        for offset in range(int(ref_chunk[1]) - int(ref_chunk[0])):
            mapping[ref_i + offset + 1] = query_i + offset + 1
            columns += 1
            if ref[ref_i + offset] == query[query_i + offset]:
                identities += 1
        ref_i, query_i = int(ref_chunk[1]), int(query_chunk[1])
    for gap_pos in range(ref_i, len(ref)):
        mapping[gap_pos + 1] = None
    return mapping, (identities / columns if columns else 0.0), columns


def run_panel(name: str, panel: dict) -> dict:
    reference = panel["reference"]
    ref = load(reference)
    for position, (expected, _) in panel["sites"].items():
        observed = ref[position - 1]
        if observed != expected:
            raise SystemExit(
                f"{reference} position {position} is {observed}, not the expected "
                f"{expected}: the numbering in {panel['source']} does not match "
                "this sequence, so the mapping would be meaningless."
            )

    result: dict[str, object] = {
        "reference": reference,
        "reference_length": len(ref),
        "source": panel["source"],
        "proteins": {},
    }
    for accession, label in LABELS.items():
        if accession == reference:
            continue
        query = load(accession)
        mapping, identity, columns = map_positions(ref, query)
        sites = {}
        for position, (expected, role) in panel["sites"].items():
            mapped = mapping[position]
            sites[f"{expected}{position}"] = {
                "role": role,
                "aligned_position": mapped,
                "residue": query[mapped - 1] if mapped else None,
                "conserved": bool(mapped) and query[mapped - 1] == expected,
            }
        result["proteins"][accession] = {
            "label": label,
            "length": len(query),
            "percent_identity_to_reference": round(100 * identity, 1),
            "aligned_columns": columns,
            "sites": sites,
            "sites_conserved": sum(1 for s in sites.values() if s["conserved"]),
            "sites_total": len(sites),
        }
    return result


def main() -> None:
    report: dict[str, object] = {
        "method": (
            "Biopython PairwiseAligner, global, BLASTP scoring (BLOSUM62, "
            "gap open -11, extend -1, free end gaps). Sequences from "
            "rest.uniprot.org, in data/."
        ),
        "panels": {name: run_panel(name, panel) for name, panel in PANELS.items()},
    }

    out = HERE / "residue-check.json"
    out.write_text(json.dumps(report, indent=2) + "\n")

    for name, panel in report["panels"].items():
        print(
            f"=== {name}: reference {panel['reference']} "
            f"({panel['reference_length']} aa), from {panel['source']}\n"
        )
        for accession, data in panel["proteins"].items():
            print(
                f"{accession}  {data['label']}\n"
                f"  {data['length']} aa, {data['percent_identity_to_reference']}% "
                f"identity over {data['aligned_columns']} aligned columns\n"
                f"  sites retained: {data['sites_conserved']}/{data['sites_total']}"
            )
            for site, info in data["sites"].items():
                flag = "=" if info["conserved"] else "!"
                print(
                    f"    {flag} {panel['reference']} {site} -> {accession} "
                    f"{info['residue'] or '-'}{info['aligned_position'] or ''}"
                )
            print()
    print(f"Wrote {out.relative_to(HERE.parents[3])}")


if __name__ == "__main__":
    main()
