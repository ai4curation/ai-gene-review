"""Compare a versioned ENA CDS translation with a frozen UniProt protein."""
import argparse
from io import StringIO
from pathlib import Path
from urllib.request import urlopen

from Bio import Align, SeqIO


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clone", help="ENA nucleotide accession including version")
    parser.add_argument("protein_id", help="Versioned CDS protein identifier in the ENA record")
    parser.add_argument("uniprot", type=Path, help="Local UniProtKB text record")
    parser.add_argument("--embl", type=Path, help="Use a local ENA flat file for the same accession")
    args = parser.parse_args()

    if args.embl:
        text = args.embl.read_text()
    else:
        with urlopen(f"https://www.ebi.ac.uk/ena/browser/api/embl/{args.clone}", timeout=30) as response:
            text = response.read().decode()
    record = SeqIO.read(StringIO(text), "embl")
    if record.id != args.clone:
        parser.error(f"expected {args.clone}, received {record.id}")
    features = [
        f for f in record.features
        if f.type == "CDS" and args.protein_id in f.qualifiers.get("protein_id", [])
    ]
    if len(features) != 1:
        parser.error(f"expected one CDS for {args.protein_id}, found {len(features)}")
    clone = features[0].qualifiers["translation"][0]
    target = SeqIO.read(args.uniprot, "swiss")
    aligner = Align.PairwiseAligner(
        mode="global", match_score=2, mismatch_score=-1, open_gap_score=-10, extend_gap_score=-0.5
    )
    alignment = aligner.align(clone, target.seq)[0]
    counts = alignment.counts()
    print(f"Clone {args.protein_id}: {len(clone)} aa")
    print(f"UniProt {target.id}: {len(target)} aa")
    print(f"Aligned residue pairs: {counts.identities + counts.mismatches}")
    print(f"Identities: {counts.identities}")
    print(f"Substitutions: {counts.mismatches}")
    # Coordinates are ungapped, zero-based boundaries in the clone and target.
    for (c0, t0), (c1, t1) in zip(alignment.coordinates.T, alignment.coordinates.T[1:]):
        if c0 == c1:
            print(f"UniProt-only residues: {t0 + 1}..{t1} ({t1 - t0} aa)")
        elif t0 == t1:
            print(f"Clone-only residues: {c0 + 1}..{c1} ({c1 - c0} aa)")


if __name__ == "__main__":
    main()
