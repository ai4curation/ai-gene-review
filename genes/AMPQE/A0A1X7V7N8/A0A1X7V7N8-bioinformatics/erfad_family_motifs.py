#!/usr/bin/env python3
"""Compare sequence features across the ERFAD / PTHR43539:SF23 family.

Question
--------
Amphimedon queenslandica A0A1X7V7N8 carries four GO annotations, all IEA from a
single TreeGrafter propagation: monooxygenase activity, FAD binding, ERAD and ER
lumen. This script asks which of those claims the sequence itself can bear, by
comparing the sponge protein with:

  * human FOXRED2/ERFAD (Q8IWF2), the only experimentally characterised member;
  * OroF (GenBank YHI42577.1), a demonstrated FAD-dependent pyrrole dibrominase
    from the Axinella corrugata oro cluster (GenBank PX316405);
  * g31552 (GenBank YHI42576.1), the second ERFAD-like paralog in that cluster.

Three features are scanned:

  * canonical GxGxxG dinucleotide-binding (Rossmann) motifs;
  * the C-terminal ER-retention signal, PROSITE PS00014 (ER_TARGET),
    pattern [KRHQSA]-[DENQ]-E-L at the extreme C-terminus. Residence in the ER
    lumen requires retention; a signal peptide alone gives only transit;
  * WxWxIP, the group-A flavin-dependent halogenase (PrnA/RebH) discriminator.

Positive controls
-----------------
RebH (Q8KHZ8) and PrnA (P95480), two characterised tryptophan 7-halogenases, are
scanned for WxWxIP on every run and the result is asserted. An earlier version of
the sibling FOXRED2 scan used the regex `W.W..IP` and returned a clean false
negative for the controls as well as the query; the assertion below exists so
that failure cannot recur silently. A negative WxWxIP result is only meaningful
if the scan can return a positive.

Run:
    python genes/AMPQE/A0A1X7V7N8/A0A1X7V7N8-bioinformatics/erfad_family_motifs.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent

ROSSMANN = re.compile(r"(?=(G.G..G))")
# PROSITE PS00014 ER_TARGET, anchored at the extreme C-terminus.
ER_RETENTION = re.compile(r"[KRHQSA][DENQ]EL$")
FDH_GROUP_A = re.compile(r"(?=(W.W.IP))")
WXW = re.compile(r"(?=(W.W))")


def read_uniprot_sequence(path: Path) -> str:
    """Extract the sequence from a UniProt flat file (text after the SQ line)."""
    lines = path.read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("SQ   "))
    out = []
    for line in lines[start + 1 :]:
        if line.startswith("//"):
            break
        out.append(line.replace(" ", ""))
    return "".join(out)


def read_fasta(path: Path) -> dict[str, str]:
    seqs: dict[str, str] = {}
    name = None
    for line in path.read_text().splitlines():
        line = line.strip()
        if line.startswith(">"):
            name = line[1:].split()[0]
            seqs[name] = ""
        elif name:
            seqs[name] += line
    return seqs


def scan(name: str, seq: str, note: str) -> dict:
    hits = [(m.start() + 1, m.group(1)) for m in ROSSMANN.finditer(seq)]
    fdh = [(m.start() + 1, m.group(1)) for m in FDH_GROUP_A.finditer(seq)]
    wxw = [(m.start() + 1, m.group(1)) for m in WXW.finditer(seq)]
    er = ER_RETENTION.search(seq)
    return {
        "name": name,
        "note": note,
        "length": len(seq),
        "c_terminal_10": seq[-10:],
        "rossmann_GxGxxG": hits,
        "rossmann_count": len(hits),
        "er_retention_PS00014": er.group(0) if er else None,
        "fdh_group_a_WxWxIP": fdh,
        "wxw_relaxed": wxw,
        "tryptophan_count": seq.count("W"),
    }


def main() -> None:
    axinella = read_fasta(HERE / "axinella_oro_erfad.fasta")
    # Controls live with the sibling FOXRED2 analysis; read-only reuse.
    controls = read_fasta(
        REPO / "genes/human/FOXRED2/FOXRED2-bioinformatics/controls.fasta"
    )

    records = [
        scan(
            "A0A1X7V7N8 (Amphimedon queenslandica)",
            read_uniprot_sequence(
                REPO / "genes/AMPQE/A0A1X7V7N8/A0A1X7V7N8-uniprot.txt"
            ),
            "the reviewed gene; 4 IEA TreeGrafter annotations, no experimental data",
        ),
        scan(
            "Q8IWF2 FOXRED2/ERFAD (human)",
            read_uniprot_sequence(REPO / "genes/human/FOXRED2/FOXRED2-uniprot.txt"),
            "only experimentally characterised member; ER-luminal, binds FAD",
        ),
    ]
    for acc, note in (
        ("YHI42577.1", "OroF: demonstrated FAD-dependent pyrrole dibrominase"),
        ("YHI42576.1", "g31552: second ERFAD-like paralog in the oro cluster"),
    ):
        records.append(scan(f"{acc} (Axinella corrugata)", axinella[acc], note))

    control_records = [
        scan(acc.split("|")[1] if "|" in acc else acc, seq, "group-A FDH positive control")
        for acc, seq in controls.items()
    ]

    detected = [bool(r["fdh_group_a_WxWxIP"]) for r in control_records]
    print(f"{'protein':<42} {'len':>5} {'Rossmann':>22} {'PS00014':>9} {'WxWxIP':>8}")
    print("-" * 92)
    for r in records + control_records:
        pos = ",".join(str(p) for p, _ in r["rossmann_GxGxxG"]) or "-"
        print(
            f"{r['name'][:42]:<42} {r['length']:>5} {pos:>22} "
            f"{r['er_retention_PS00014'] or '-':>9} "
            f"{('yes @' + str(r['fdh_group_a_WxWxIP'][0][0])) if r['fdh_group_a_WxWxIP'] else 'absent':>8}"
        )
    print()
    for r in records + control_records:
        print(f"  {r['name']}: C-term ...{r['c_terminal_10']}, {r['tryptophan_count']} Trp, "
              f"WxW {'present' if r['wxw_relaxed'] else 'absent'}  # {r['note']}")
    print(f"\npositive controls detected WxWxIP: {all(detected)} ({len(control_records)} controls)")

    out = {"queries": records, "controls": control_records,
           "controls_detected_wxwxip": all(detected)}
    (HERE / "motif_scan.json").write_text(json.dumps(out, indent=2) + "\n")

    assert all(detected), (
        "Group-A FDH positive controls did not return WxWxIP; the scan is broken "
        "and any negative result for the query proteins is meaningless."
    )


if __name__ == "__main__":
    main()
