#!/usr/bin/env python3
"""Read the dynamin-type G-domain motif positions out of the gene folder's UniProt flat file
for Q86TD4 and print the residues actually present at those positions.

The point is to check whether the G motifs that the InterPro2GO GTP-binding
mapping rests on are intact in sarcalumenin, and to record the topology features
(signal peptide, N-glycosylation sequons) that bear on whether a luminal protein
could use them. Positions and residues are read from the record and the
sequence; none are hardcoded.

Run:  python3 -I gdomain_motifs.py
"""

from __future__ import annotations

import re
from pathlib import Path

RECORD = Path(__file__).parent.parent / "SRL-uniprot.txt"

SEQUON = re.compile(r"N[^P][ST]")


def parse_record(path: Path) -> tuple[str, list[tuple[str, int, int, str]]]:
    """Return (sequence, features) from a UniProt flat file.

    Features are (key, start, end, note) for SIGNAL, DOMAIN, REGION and CARBOHYD.
    """
    lines = path.read_text().splitlines()
    seq_lines: list[str] = []
    in_seq = False
    features: list[tuple[str, int, int, str]] = []
    pending: list[str] | None = None
    for line in lines:
        if line.startswith("SQ   "):
            in_seq = True
            continue
        if in_seq:
            if line.startswith("//"):
                in_seq = False
                continue
            seq_lines.append(line.replace(" ", ""))
            continue
        if line.startswith("FT   ") and line[5] != " ":
            key, _, span = line[5:].strip().partition(" ")
            span = span.strip()
            if key in {"SIGNAL", "DOMAIN", "REGION", "CARBOHYD"}:
                if ".." in span:
                    start, end = (int(x) for x in span.split(".."))
                else:
                    start = end = int(span)
                pending = [key, start, end, ""]
                features.append(tuple(pending))  # type: ignore[arg-type]
                pending = None
        elif line.startswith("FT                   /note="):
            note = line.split("/note=", 1)[1].strip().strip('"')
            if features:
                key, start, end, _ = features[-1]
                features[-1] = (key, start, end, note)
    return "".join(seq_lines), features


def main() -> None:
    seq, features = parse_record(RECORD)
    print(f"UniProt Q86TD4 displayed sequence (isoform Q86TD4-2): {len(seq)} aa\n")

    print("Topology features (these decide which side of the SR membrane the protein is on):")
    for key, start, end, note in features:
        if key in {"SIGNAL", "CARBOHYD"}:
            residues = seq[start - 1 : end]
            extra = ""
            if key == "CARBOHYD":
                context = seq[start - 1 : start + 2]
                extra = f"  sequon {context} -> matches N-X-S/T: {bool(SEQUON.fullmatch(context))}"
            print(f"  {key:<10} {start}-{end}  {residues}{extra}")
    print()

    print("Dynamin-type G domain and its G motifs, with the residues present:")
    for key, start, end, note in features:
        if key == "DOMAIN" or (key == "REGION" and "motif" in note):
            residues = seq[start - 1 : end]
            span = f"{start}-{end}" if start != end else str(start)
            print(f"  {note:<16} {span:<10} {residues}")
    print()

    # The canonical P-loop / Walker A consensus for this superfamily.
    g1 = next((f for f in features if f[0] == "REGION" and f[3].startswith("G1")), None)
    if g1 is not None:
        residues = seq[g1[1] - 1 : g1[2]]
        print(f"G1 (P-loop) residues {residues}: matches GxxxxGK[ST] consensus: "
              f"{bool(re.fullmatch(r'G....GK[ST]', residues))}")
    g3 = next((f for f in features if f[0] == "REGION" and f[3].startswith("G3")), None)
    if g3 is not None:
        residues = seq[g3[1] - 1 : g3[2]]
        print(f"G3 (switch II) residues {residues}: matches DxxG consensus: "
              f"{bool(re.fullmatch(r'D..G', residues))}")
    g4 = next((f for f in features if f[0] == "REGION" and f[3].startswith("G4")), None)
    if g4 is not None:
        residues = seq[g4[1] - 1 : g4[2]]
        print(f"G4 (guanine specificity) residues {residues}: matches N[KQ]xD consensus: "
              f"{bool(re.fullmatch(r'N[KQ].D', residues))}")


if __name__ == "__main__":
    main()
