#!/usr/bin/env python3
"""Fetch the PTHR32303 SF4 reference set used to test QuiA's substrate assignment.

Writes ``sequences.fasta``. Run from this directory:

    uv run python fetch_sequences.py
"""

from __future__ import annotations

import urllib.request

# accession -> (short label, what is known about its substrate)
ACCESSIONS: dict[str, tuple[str, str]] = {
    "Q88GZ6": ("PSEPK_quiA", "subject: P. putida KT2440 PP_3569, substrate unassayed"),
    "Q88MX4": ("PSEPK_gcd", "P. putida KT2440 PP_1444, glucose DH activity measured in strain"),
    "Q59086": ("ACIAD_quiA", "A. baylyi ADP1 QuiA, reviewed, EC 1.1.5.8 quinate/shikimate DH"),
    "Q9XD78": ("XANAJ_qumA", "Xanthomonas QumA, reviewed, probable quinate DH (quinone)"),
    "P15877": ("ECOLI_gcd", "E. coli K-12 Gcd, reviewed, EC 1.1.5.2 quinoprotein glucose DH"),
    "P16027": ("METEA_mxaF", "M. extorquens MxaF, reviewed, EC 1.1.2.7 Ca-methanol DH (outgroup)"),
}

URL = "https://rest.uniprot.org/uniprotkb/{acc}.fasta"


def main() -> None:
    with open("sequences.fasta", "w", encoding="utf-8") as out:
        for acc, (label, note) in ACCESSIONS.items():
            with urllib.request.urlopen(URL.format(acc=acc), timeout=60) as fh:
                raw = fh.read().decode("utf-8")
            seq = "".join(raw.split("\n")[1:])
            out.write(f">{label}|{acc} {note}\n")
            for i in range(0, len(seq), 60):
                out.write(seq[i : i + 60] + "\n")
            print(f"{label:12s} {acc} {len(seq)} aa")


if __name__ == "__main__":
    main()
