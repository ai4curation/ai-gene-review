"""Score the CASP signature and report the PANTHER tree placement of CASP and CASP-like proteins.

Roppolo et al. 2014 (PMID:24920445) name a family member CASP when its first extracellular
loop carries the Arabidopsis CASP signature with at most two substitutions. The signature is
nine residues, [EQ]TLPFFTQF, which every Arabidopsis CASP matches exactly. (The article text
once prints it with a third proline, "E/QTLPPFFTQF"; it also calls it a nine-amino acid
signature, and no Arabidopsis CASP has the extra residue.)

For each accession the script reads the current UniProt record, slides the signature along
the stretch between the first two predicted transmembrane helices, and reports the best
window and its number of substitutions. Tree placement comes from the PANTHER 19.0 release
database written by `just fetch-panther-release`; UniProt's own PANTHER cross-reference is
shown beside it.

Run from the repository root:
    uv run python interpro/panther/PTHR36488/casp_signature_check.py \
        > interpro/panther/PTHR36488/casp-signature-check.txt
"""

import re
import sqlite3
import urllib.request

SIGNATURE = [set("EQ"), *({c} for c in "TLPFFTQF")]
PANTHER_DB = ".cache/panther_release/PANTHER19.0.sqlite"
ACCESSIONS = """
Q9SIH4 Q9CAX3 Q9ZQI2 Q9FFZ7 Q9LXF3
Q7XPU9 Q6Z1Y7 Q67X40 Q6Z2U5 Q7XUV7 Q6EP58
C5YAP3 C5YLC9 C5Z7E3 C5Y9U6 B6T959 B6U045
B9HBX2 B9IIR5 B9IIR4 B9HQ42 B9HI87 B9I534
Q9XI72 Q9FI10 Q9SUP0 Q9FE29 Q9SQU2 Q84UT5 Q0ILZ7 B6TUH4 B6U361
B9I0U9 B9GIE4 B9N2D0 B9H2V1 B9HMP5 B9HMP6 B9GFG6
B4FBQ7 Q2QNE3 B9I0G0 B9IH36 B9HTL5 Q9M2U0
""".split()


def best_window(sequence: str, start: int, end: int) -> tuple[int, int, str]:
    """Return (substitutions, 1-based position, window) for the best window starting in a range."""
    size = len(SIGNATURE)
    windows = (
        (sum(res not in ok for res, ok in zip(sequence[i : i + size], SIGNATURE)), i + 1, sequence[i : i + size])
        for i in range(start - 1, min(end, len(sequence) - size + 1))
    )
    return min(windows)


def main() -> None:
    db = sqlite3.connect(PANTHER_DB)
    print("entry | accession | best loop window | position | substitutions | PANTHER 19.0 tree | UniProt cross-reference")
    for accession in ACCESSIONS:
        with urllib.request.urlopen(f"https://rest.uniprot.org/uniprotkb/{accession}.txt", timeout=60) as handle:
            record = handle.read().decode()
        entry = record.split()[1]
        sequence = re.sub(r"\s", "", record.split("\nSQ ")[1].split("\n", 1)[1].split("//")[0])
        helices = [(int(a), int(b)) for a, b in re.findall(r"^FT   TRANSMEM +(\d+)\.\.(\d+)", record, re.M)]
        count, position, window = best_window(sequence, helices[0][1] + 1, helices[1][0] - 1)
        xref = ",".join(re.findall(r"^DR   PANTHER; (PTHR\d+:SF\d+)", record, re.M))
        placed = db.execute(
            "select n.subfamily from leaf l join node n on n.family = l.family and n.an = l.an where l.accession = ?",
            (accession,),
        ).fetchall()
        tree = ",".join(row[0] for row in placed) or "not in a tree"
        print(f"{entry} | {accession} | {window} | {position} | {count} | {tree} | {xref}")


if __name__ == "__main__":
    main()
