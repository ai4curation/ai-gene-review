"""Test the PP_3810 S3Ae assignment alongside a reviewed archaeal eS1 control."""

import argparse
from pathlib import Path

from Bio import SeqIO
from pyhmmer import easel, hmmer, plan7


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("profile", type=Path, help="Decompressed PF01015 HMM")
    parser.add_argument("control", type=Path, help="Q9UXD4 UniProt text record")
    args = parser.parse_args()
    target = Path(__file__).resolve().parents[1] / "PP_3810-uniprot.txt"
    records = [SeqIO.read(path, "swiss") for path in (target, args.control)]
    if [record.id for record in records] != ["Q88GB4", "Q9UXD4"]:
        parser.error("Expected Q88GB4 as the target and Q9UXD4 as the control")

    alphabet = easel.Alphabet.amino()
    proteins = [
        easel.TextSequence(name=record.id.encode(), sequence=str(record.seq)).digitize(alphabet)
        for record in records
    ]
    with plan7.HMMFile(args.profile) as stream:
        profile = stream.read()
    if profile is None or profile.accession.split(".")[0] != "PF01015":
        parser.error("Expected Pfam's Ribosomal_S3Ae profile, PF01015")

    hits, = hmmer.hmmsearch(profile, proteins, bit_cutoffs="gathering", cpus=1)
    included = {hit.name: hit.domains.included for hit in hits if hit.included}
    for record in records:
        matches = [
            f"{domain.alignment.target_from}-{domain.alignment.target_to} ({domain.score:.1f} bits)"
            for domain in included.get(record.id, [])
        ]
        print(record.id, profile.accession, ", ".join(matches) or "no domain passes GA")


if __name__ == "__main__":
    main()
