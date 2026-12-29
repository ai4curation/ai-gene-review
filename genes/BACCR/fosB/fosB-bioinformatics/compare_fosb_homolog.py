"""Compare B. cereus ATCC 14579 FosB (Q81EF2) with the crystallized ATCC 10987 FosB (Q739M9).

Fetches both sequences from UniProt REST, checks they are the same length (the
two 138-residue proteins align without gaps), reports identity and the
residues at positions named in PMID:24004181 (metal ligands His7, His66,
Glu115; Tyr39 near the thiol; Asn50 in the active site).

Usage: python compare_fosb_homolog.py
"""

import urllib.request

TARGET = "Q81EF2"
HOMOLOG = "Q739M9"
SITES = {7: "metal ligand", 39: "thiol-proximal Tyr", 50: "active-site Asn", 66: "metal ligand", 115: "metal ligand"}


def fetch_seq(acc: str) -> str:
    url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
    with urllib.request.urlopen(url) as fh:
        lines = fh.read().decode().splitlines()
    return "".join(line.strip() for line in lines if not line.startswith(">"))


def main() -> None:
    a = fetch_seq(TARGET)
    b = fetch_seq(HOMOLOG)
    print(f"{TARGET} length {len(a)}; {HOMOLOG} length {len(b)}")
    if len(a) != len(b):
        print("Lengths differ: ungapped comparison not valid; align with a proper tool.")
        return
    diffs = [(i + 1, x, y) for i, (x, y) in enumerate(zip(a, b)) if x != y]
    ident = len(a) - len(diffs)
    print(f"Ungapped identity: {ident}/{len(a)} = {100 * ident / len(a):.1f}%")
    print("Differences (position, " + TARGET + ", " + HOMOLOG + "): " + ", ".join(f"{p}{x}>{y}" for p, x, y in diffs))
    for pos, role in SITES.items():
        print(f"Position {pos} ({role}): {TARGET}={a[pos - 1]} {HOMOLOG}={b[pos - 1]}")


if __name__ == "__main__":
    main()
