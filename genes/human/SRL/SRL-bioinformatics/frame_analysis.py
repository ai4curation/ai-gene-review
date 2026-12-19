#!/usr/bin/env python3
"""Test whether the GRCh38 reference allele of rs58255304 holds the SRL
long-form cassette exon in frame.

Builds the SRL long-form coding sequence from cached GRCh38 exon sequence under
four splice/allele combinations, translates each, and compares the products with
the UniProt Q86TD4 isoform sequences. Nothing is asserted that is not computed
from ``data/`` (populated by ``fetch_data.py``).

Run:  python3 -I frame_analysis.py [--json out.json]
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import dataclass, field
from pathlib import Path

DATA = Path(__file__).parent / "data"

# rs58255304 (GRCh38): chr16:4,206,755-4,206,759 is a C homopolymer on the plus
# strand; dbSNP REF = CCCCC, ALT alleles CCCC (-1 bp) and CCC (-2 bp).
HOMOPOLYMER_PLUS_START = 4206755
HOMOPOLYMER_PLUS_END = 4206759

CODON_TABLE = {
    "TTT": "F", "TTC": "F", "TTA": "L", "TTG": "L", "CTT": "L", "CTC": "L",
    "CTA": "L", "CTG": "L", "ATT": "I", "ATC": "I", "ATA": "I", "ATG": "M",
    "GTT": "V", "GTC": "V", "GTA": "V", "GTG": "V", "TCT": "S", "TCC": "S",
    "TCA": "S", "TCG": "S", "CCT": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACT": "T", "ACC": "T", "ACA": "T", "ACG": "T", "GCT": "A", "GCC": "A",
    "GCA": "A", "GCG": "A", "TAT": "Y", "TAC": "Y", "TAA": "*", "TAG": "*",
    "CAT": "H", "CAC": "H", "CAA": "Q", "CAG": "Q", "AAT": "N", "AAC": "N",
    "AAA": "K", "AAG": "K", "GAT": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "TGT": "C", "TGC": "C", "TGA": "*", "TGG": "W", "CGT": "R", "CGC": "R",
    "CGA": "R", "CGG": "R", "AGT": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GGT": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}


def read_fasta(path: Path) -> str:
    """Return the concatenated, upper-cased sequence of a single-record FASTA."""
    return "".join(
        line.strip() for line in path.read_text().splitlines() if not line.startswith(">")
    ).upper()


def translate(nt: str) -> tuple[str, bool]:
    """Translate ``nt`` from base 0 until a stop codon.

    Returns ``(peptide, hit_stop)``. ``hit_stop`` is False when the sequence runs
    out before a stop codon is reached.

    >>> translate("ATGGCTTAA")
    ('MA', True)
    >>> translate("ATGGCT")
    ('MA', False)
    """
    peptide: list[str] = []
    for i in range(0, len(nt) - len(nt) % 3, 3):
        aa = CODON_TABLE[nt[i : i + 3]]
        if aa == "*":
            return "".join(peptide), True
        peptide.append(aa)
    return "".join(peptide), False


def minus_strand_index(plus_pos: int, exon_start: int, exon_end: int) -> int:
    """0-based index of plus-strand ``plus_pos`` within a minus-strand exon.

    >>> minus_strand_index(4208104, 4206727, 4208104)
    0
    >>> minus_strand_index(4206727, 4206727, 4208104)
    1377
    """
    if not exon_start <= plus_pos <= exon_end:
        raise ValueError(f"{plus_pos} outside {exon_start}-{exon_end}")
    return exon_end - plus_pos


def exon_seq(start: int, end: int) -> str:
    return read_fasta(DATA / f"exon_16_{start}_{end}_minus.fa")


@dataclass
class Model:
    """One splice/allele combination of the SRL long form."""

    name: str
    cassette: tuple[int, int] | None
    delete_one_c: bool
    notes: list[str] = field(default_factory=list)


# Exons shared by every model, in transcript order (SRL is on the minus strand,
# so transcript order is descending genomic coordinate).
FIRST_EXON = (4242007, 4242080)
DOWNSTREAM_EXONS = [
    (4204533, 4204634),
    (4203166, 4203261),
    (4197799, 4197915),
    (4195553, 4195786),
    (4189374, 4192964),
]

MODELS = [
    Model("short_form_exon2_skipped", None, False,
          ["MANE Select ENST00000399609 / CCDS42113.1; cassette exon absent"]),
    Model("long_form_distal_donor_REF", (4206727, 4208104), False,
          ["full cassette exon, GRCh38 reference allele of rs58255304",
           "spliced in ENST00000572111 / ENST00001030358 (Ensembl biotype NMD)"]),
    Model("long_form_distal_donor_DEL", (4206727, 4208104), True,
          ["full cassette exon, 1 bp deleted from the rs58255304 homopolymer",
           "no RefSeq or Ensembl transcript carries this allele"]),
    Model("long_form_proximal_donor_4206953", (4206953, 4208104), False,
          ["alternative 5' donor; excludes the rs58255304 homopolymer",
           "spliced in ENST00000990818 / ENST00000967600 / ENST00001030351"]),
    Model("long_form_proximal_donor_4206989", (4206989, 4208104), False,
          ["alternative 5' donor; excludes the rs58255304 homopolymer",
           "spliced in ENST00001030349"]),
]


def build_cds(model: Model, atg_offset: int) -> tuple[str, dict[str, object]]:
    """Concatenate the exons of ``model`` from ``atg_offset`` in exon 1."""
    detail: dict[str, object] = {}
    parts = [exon_seq(*FIRST_EXON)[atg_offset:]]
    if model.cassette is not None:
        cassette = exon_seq(*model.cassette)
        detail["cassette_genomic_length"] = len(cassette)
        idx = minus_strand_index(HOMOPOLYMER_PLUS_END, *model.cassette) \
            if model.cassette[0] <= HOMOPOLYMER_PLUS_START else None
        if model.delete_one_c:
            if idx is None:
                raise ValueError("cannot delete from a cassette that excludes the homopolymer")
            run = cassette[idx : idx + (HOMOPOLYMER_PLUS_END - HOMOPOLYMER_PLUS_START + 1)]
            # minus strand: the plus-strand C run reads as a G run
            if set(run) != {"G"}:
                raise ValueError(f"expected a G homopolymer on the minus strand, found {run!r}")
            detail["homopolymer_minus_strand"] = run
            cassette = cassette[:idx] + cassette[idx + 1 :]
            detail["cassette_used_length"] = len(cassette)
        else:
            detail["cassette_used_length"] = len(cassette)
            if idx is not None:
                detail["homopolymer_minus_strand"] = cassette[
                    idx : idx + (HOMOPOLYMER_PLUS_END - HOMOPOLYMER_PLUS_START + 1)
                ]
        detail["cassette_length_mod_3"] = len(cassette) % 3
        parts.append(cassette)
    for start, end in DOWNSTREAM_EXONS:
        parts.append(exon_seq(start, end))
    return "".join(parts), detail


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", type=Path, help="also write the results as JSON")
    args = ap.parse_args()

    isoforms = {name: read_fasta(DATA / f"{name}.fasta") for name in
                ("Q86TD4-1", "Q86TD4-2", "Q86TD4-3", "P13666")}
    short = isoforms["Q86TD4-2"]
    long_ = isoforms["Q86TD4-1"]

    # Locate the initiator ATG in exon 1 from the known N-terminus, rather than
    # assuming a UTR length.
    first = exon_seq(*FIRST_EXON)
    atg_offset = -1
    for off in range(len(first) - 2):
        if first[off : off + 3] != "ATG":
            continue
        pep, _ = translate(first[off:])
        if short.startswith(pep) and len(pep) >= 5:
            atg_offset = off
            break
    if atg_offset < 0:
        raise RuntimeError("no ATG in exon 1 translates into the Q86TD4-2 N-terminus")

    results = []
    print(f"SRL (Q86TD4), GRCh38 chr16 minus strand")
    print(f"exon 1 {FIRST_EXON[0]}-{FIRST_EXON[1]}: {len(first)} bp, "
          f"5' UTR {atg_offset} bp, initiator ATG at offset {atg_offset}")
    print(f"UniProt lengths: Q86TD4-2 (displayed, 'isoform 1') {len(short)} aa; "
          f"Q86TD4-1 ('isoform 2') {len(long_)} aa; "
          f"Q86TD4-3 {len(isoforms['Q86TD4-3'])} aa; rabbit P13666 {len(isoforms['P13666'])} aa")
    print()

    for model in MODELS:
        cds, detail = build_cds(model, atg_offset)
        pep, hit_stop = translate(cds)
        matches = [name for name, seq in isoforms.items() if seq == pep]
        row = {
            "model": model.name,
            "cassette": list(model.cassette) if model.cassette else None,
            "cds_length_nt": len(cds),
            "protein_length_aa": len(pep),
            "terminated_by_stop_codon": hit_stop,
            "exact_uniprot_match": matches,
            "shares_short_form_C_terminus": pep.endswith(short[20:]),
            "notes": model.notes,
            **detail,
        }
        results.append(row)
        print(f"[{model.name}]")
        for key in ("cassette_genomic_length", "cassette_used_length",
                    "cassette_length_mod_3", "homopolymer_minus_strand"):
            if key in detail:
                print(f"  {key}: {detail[key]}")
        print(f"  CDS {len(cds)} nt -> protein {len(pep)} aa "
              f"(stop codon reached: {hit_stop})")
        print(f"  exact match to UniProt: {matches or 'none'}")
        print(f"  retains the 453-aa C-terminal (53-kDa glycoprotein) domain: "
              f"{row['shares_short_form_C_terminus']}")
        for note in model.notes:
            print(f"  note: {note}")
        print()

    # Where the reference-allele long form diverges from the deletion-allele one.
    ref = next(r for r in results if r["model"] == "long_form_distal_donor_REF")
    dele = next(r for r in results if r["model"] == "long_form_distal_donor_DEL")
    ref_pep, _ = translate(build_cds(MODELS[1], atg_offset)[0])
    del_pep, _ = translate(build_cds(MODELS[2], atg_offset)[0])
    shared = 0
    for a, b in zip(ref_pep, del_pep):
        if a != b:
            break
        shared += 1
    print(f"reference- and deletion-allele long forms agree for the first {shared} aa, "
          f"then diverge (reference product {len(ref_pep)} aa, deletion product {len(del_pep)} aa)")
    print(f"frameshifted tail in the reference product: {ref_pep[shared:]!r}")

    summary = {
        "atg_offset_in_exon1": atg_offset,
        "uniprot_lengths": {k: len(v) for k, v in isoforms.items()},
        "models": results,
        "ref_vs_del_shared_prefix_aa": shared,
        "ref_frameshifted_tail": ref_pep[shared:],
    }
    if args.json:
        args.json.write_text(json.dumps(summary, indent=2) + "\n")
        print(f"\nwrote {args.json}", file=sys.stderr)


if __name__ == "__main__":
    main()
