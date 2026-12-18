#!/usr/bin/env python3
"""Translate the asserted HP_1507 CDS and diff it against the RefSeq protein.

The review asserts a CONFIRMED gene-model truncation with a specific corrected CDS,
AE000511.1:1580280-1581479. A review comment noted that this decisive datum rested
entirely on an un-re-derived run report, and that the ASPOR/Q2U1U6 precedent backs its
own CONFIRMED with a committed script. This is that script: it walks and translates the
asserted CDS and compares the product with the RefSeq protein and with the UniProt
entry committed in this gene folder, so the claim is checkable rather than asserted.

Python standard library only. Inputs are the files `just fetch` downloads into data/;
nothing is fetched here, so the analysis is reproducible from committed inputs.

Note on the start codon: the asserted CDS begins TTG, a normal bacterial initiator that
translates as Met. The script reports the literal first codon and the translated first
residue separately rather than hiding the substitution.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

CODON_TABLE = {
    "TTT": "F",
    "TTC": "F",
    "TTA": "L",
    "TTG": "L",
    "CTT": "L",
    "CTC": "L",
    "CTA": "L",
    "CTG": "L",
    "ATT": "I",
    "ATC": "I",
    "ATA": "I",
    "ATG": "M",
    "GTT": "V",
    "GTC": "V",
    "GTA": "V",
    "GTG": "V",
    "TCT": "S",
    "TCC": "S",
    "TCA": "S",
    "TCG": "S",
    "CCT": "P",
    "CCC": "P",
    "CCA": "P",
    "CCG": "P",
    "ACT": "T",
    "ACC": "T",
    "ACA": "T",
    "ACG": "T",
    "GCT": "A",
    "GCC": "A",
    "GCA": "A",
    "GCG": "A",
    "TAT": "Y",
    "TAC": "Y",
    "TAA": "*",
    "TAG": "*",
    "CAT": "H",
    "CAC": "H",
    "CAA": "Q",
    "CAG": "Q",
    "AAT": "N",
    "AAC": "N",
    "AAA": "K",
    "AAG": "K",
    "GAT": "D",
    "GAC": "D",
    "GAA": "E",
    "GAG": "E",
    "TGT": "C",
    "TGC": "C",
    "TGA": "*",
    "TGG": "W",
    "CGT": "R",
    "CGC": "R",
    "CGA": "R",
    "CGG": "R",
    "AGT": "S",
    "AGC": "S",
    "AGA": "R",
    "AGG": "R",
    "GGT": "G",
    "GGC": "G",
    "GGA": "G",
    "GGG": "G",
}
#: Codons that initiate translation in bacteria and are read as Met at position 1.
ALT_STARTS = {"TTG", "GTG", "ATT", "CTG"}


def read_fasta(path: Path) -> tuple[str, str]:
    """Return (header, sequence) from a single-record FASTA."""
    header = ""
    seq: list[str] = []
    for line in path.read_text().splitlines():
        if line.startswith(">"):
            if header:
                break
            header = line[1:].strip()
        elif line.strip():
            seq.append(line.strip())
    return header, "".join(seq).upper()


def read_uniprot_sequence(path: Path) -> str:
    """Pull the sequence out of a UniProt flat file."""
    text = path.read_text()
    idx = text.index("\nSQ ")
    out = []
    for line in text[idx:].splitlines()[1:]:
        if line.startswith("//"):
            break
        if line.startswith("     "):
            out.append(line.strip().replace(" ", ""))
    return "".join(out).upper()


def translate(dna: str) -> tuple[str, dict]:
    """Translate in frame 1, stopping at the first stop codon."""
    notes: dict = {}
    if len(dna) % 3:
        notes["length_not_multiple_of_three"] = len(dna) % 3
    protein: list[str] = []
    internal_stop_at = None
    for i in range(0, len(dna) - 2, 3):
        codon = dna[i : i + 3]
        aa = CODON_TABLE.get(codon, "X")
        if aa == "*":
            if i + 3 < len(dna):
                internal_stop_at = i // 3 + 1
            notes["stop_codon"] = codon
            notes["stop_codon_position_nt"] = i + 1
            break
        protein.append(aa)
    if internal_stop_at:
        notes["internal_stop_codon_at_residue"] = internal_stop_at
    if protein:
        notes["first_codon"] = dna[:3]
        notes["first_codon_translates_as"] = protein[0]
        if dna[:3] in ALT_STARTS:
            notes["alternative_start_codon"] = True
            protein[0] = "M"
            notes["first_residue_reported_as"] = "M"
    return "".join(protein), notes


def diff(a: str, b: str) -> dict:
    """Describe how two protein sequences differ."""
    out: dict = {"len_a": len(a), "len_b": len(b), "identical": a == b}
    if a == b:
        return out
    n = min(len(a), len(b))
    mism = [{"position": i + 1, "a": a[i], "b": b[i]} for i in range(n) if a[i] != b[i]]
    out["mismatches"] = mism[:50]
    out["mismatch_count"] = len(mism)
    out["length_difference"] = len(a) - len(b)
    out["shared_prefix_length"] = next((i for i in range(n) if a[i] != b[i]), n)
    return out


def find_offset(full: str, short: str) -> dict:
    """Test whether `short` is `full` shifted N residues in, i.e. a later start codon.

    A plain residue-by-residue diff of two sequences that differ only by where
    translation started reports almost every position as a mismatch, which looks like
    two unrelated proteins. This asks the question that is actually at issue: is the
    shorter sequence the same reading frame begun further in? Position 1 is allowed to
    differ, because an alternative initiator codon (GTG, TTG) is reported as Met.
    """
    out: dict = {"is_n_terminally_truncated_form": False}
    if not short or len(short) >= len(full):
        return out
    for off in range(1, len(full) - len(short) + 1):
        tail = full[off:]
        if len(tail) != len(short):
            continue
        if tail[1:] == short[1:]:
            out.update(
                {
                    "is_n_terminally_truncated_form": True,
                    "offset_residues": off,
                    "residues_missing_from_short_form": off,
                    "short_form_position_1": short[0],
                    "corresponding_residue_in_full_form": tail[0],
                    "first_residue_substituted": tail[0] != short[0],
                    "remainder_identical": True,
                }
            )
            return out
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--cds", type=Path, required=True, help="FASTA of the asserted CDS")
    ap.add_argument(
        "--refseq", type=Path, required=True, help="FASTA of the RefSeq protein"
    )
    ap.add_argument(
        "--uniprot", type=Path, required=True, help="UniProt flat file for this entry"
    )
    ap.add_argument("--output", type=Path, required=True)
    args = ap.parse_args()

    cds_header, cds = read_fasta(args.cds)
    ref_header, refseq = read_fasta(args.refseq)
    entry = read_uniprot_sequence(args.uniprot)

    protein, notes = translate(cds)
    result = {
        "inputs": {
            "cds_header": cds_header,
            "cds_length_nt": len(cds),
            "refseq_header": ref_header,
            "refseq_length_aa": len(refseq),
            "uniprot_entry_length_aa": len(entry),
        },
        "translation": {"length_aa": len(protein), **notes},
        "translated_vs_refseq": diff(protein, refseq),
        "translated_vs_uniprot_entry": diff(protein, entry),
        "refseq_vs_uniprot_entry": diff(refseq, entry),
        "uniprot_entry_as_truncation_of_refseq": find_offset(refseq, entry),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
