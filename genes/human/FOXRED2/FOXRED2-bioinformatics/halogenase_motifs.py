"""Test human FOXRED2/ERFAD for the sequence signatures of flavin-dependent halogenases.

Motivation
----------
FOXRED2/ERFAD sits in PANTHER family PTHR43539, whose name is
"FLAVIN-BINDING MONOOXYGENASE-LIKE PROTEIN" and whose other subfamilies are
flavin-containing monooxygenases (FMOs) and plant YUCCA indole-3-pyruvate
monooxygenases. Flavin-dependent halogenases (FDHs) are structurally close to
these flavin monooxygenases, so the question "is this family member a
halogenase rather than a monooxygenase?" is a real one and is decided by
specific sequence features rather than by overall fold.

Group-A FDHs of the PrnA/RebH/Thal/PyrH type carry a ``WxWxIP`` motif roughly 90
residues after the N-terminal FAD-binding Rossmann motif. The motif packs
against the isoalloxazine ring, occupies the site where monooxygenases bind
their substrate, and is the accepted diagnostic that separates the two families
(Dong et al. 2005, Science 309:2216-2219; Yeh et al. 2007, PNAS 104:3960-3965).
FMO/YUCCA-type monooxygenases instead carry a *second* dinucleotide-binding
Rossmann motif for NAD(P)H and lack ``WxWxIP``.

What this script does
---------------------
It reports, for FOXRED2 and for two experimentally characterised tryptophan
halogenases used as positive controls, how many canonical ``GxGxxG``
dinucleotide-binding motifs are present and whether ``WxWxIP`` is present. The
positive controls are not decoration: a motif scan that cannot return a hit
would produce a clean, confident and entirely false negative, so the controls
establish that the test works before its negative result is believed.

Limitations are stated in ``RESULTS.md``. In short, a missing ``WxWxIP`` shows
that FOXRED2 is not a group-A FDH; it does not exclude every conceivable
halogenating chemistry.

Usage
-----
Run from the repository root (no third-party dependencies; Python 3.9+)::

    python genes/human/FOXRED2/FOXRED2-bioinformatics/halogenase_motifs.py

FOXRED2's sequence is read from the gene's committed UniProt flat file. The two
control sequences are downloaded once from the UniProt REST API and cached in
``controls.fasta`` beside this script, so later runs need no network. The script
prints a report and writes ``motif_scan.json``.
"""

from __future__ import annotations

import json
import re
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UNIPROT = HERE.parent / "FOXRED2-uniprot.txt"
CONTROL_CACHE = HERE / "controls.fasta"

#: Experimentally characterised group-A flavin-dependent tryptophan halogenases.
#: Both are structurally characterised and both halogenate free L-tryptophan at C7.
CONTROLS = {
    "Q8KHZ8": "RebH, tryptophan 7-halogenase, Lentzea aerocolonigenes",
    "P95480": "PrnA, tryptophan 7-halogenase, Pseudomonas fluorescens",
}

#: Canonical dinucleotide-binding (Rossmann) fingerprint, shared by FDHs and FMOs.
ROSSMANN = re.compile(r"G.G..G")
#: The group-A halogenase-diagnostic motif. Written ``WxWxIP`` in the literature,
#: which is one variable residue between the second tryptophan and ``IP``: both
#: controls carry ``WTWKIP``. An extra wildcard here silently fails the controls,
#: which is why they are checked on every run.
WXWXIP = re.compile(r"W.W.IP")
#: A deliberately permissive relaxation, to show whether a strict miss is a near miss.
WXW = re.compile(r"W.W")


def read_uniprot_sequence(path: Path) -> str:
    """Return the amino-acid sequence from a UniProtKB flat file.

    >>> read_uniprot_sequence(UNIPROT)[:10]
    'MGLSAAAPLW'
    >>> len(read_uniprot_sequence(UNIPROT))
    684
    """
    block = path.read_text().split("SQ   ", 1)[1]
    return "".join(re.findall(r"^ {5}(.*)$", block, re.M)).replace(" ", "")


def parse_fasta(text: str) -> dict[str, str]:
    """Parse FASTA text into an ``{accession: sequence}`` mapping.

    >>> parse_fasta(">sp|P1|X test\\nMKV\\nAA\\n")
    {'P1': 'MKVAA'}
    """
    out: dict[str, str] = {}
    acc = None
    for line in text.splitlines():
        if line.startswith(">"):
            parts = line.split("|")
            acc = parts[1] if len(parts) > 1 else line[1:].split()[0]
            out[acc] = ""
        elif acc is not None:
            out[acc] += line.strip()
    return out


def fetch_controls() -> dict[str, str]:
    """Return the control sequences, downloading and caching them on first use."""
    if CONTROL_CACHE.exists():
        return parse_fasta(CONTROL_CACHE.read_text())
    chunks = []
    for acc in CONTROLS:
        url = f"https://rest.uniprot.org/uniprotkb/{acc}.fasta"
        with urllib.request.urlopen(url, timeout=60) as handle:
            chunks.append(handle.read().decode())
    CONTROL_CACHE.write_text("".join(chunks))
    return parse_fasta(CONTROL_CACHE.read_text())


def scan(seq: str) -> dict:
    """Report halogenase and monooxygenase sequence signatures in ``seq``.

    >>> scan("AAWTWKIPAA")["wxwxip"]
    [[3, 'WTWKIP']]
    >>> scan("AAAA")["wxwxip"]
    []
    """
    return {
        "length": len(seq),
        "rossmann": [[m.start() + 1, m.group()] for m in ROSSMANN.finditer(seq)],
        "wxwxip": [[m.start() + 1, m.group()] for m in WXWXIP.finditer(seq)],
        "wxw": [[m.start() + 1, m.group()] for m in WXW.finditer(seq)],
        "tryptophans": [i + 1 for i, c in enumerate(seq) if c == "W"],
    }


def main() -> None:
    sequences = {"Q8IWF2": read_uniprot_sequence(UNIPROT)}
    labels = {"Q8IWF2": "FOXRED2/ERFAD, human (test subject)"}
    sequences.update(fetch_controls())
    labels.update(CONTROLS)

    results = {acc: scan(seq) for acc, seq in sequences.items()}
    for acc, res in results.items():
        print(f"{acc}  {labels[acc]}")
        print(f"  length                   : {res['length']} aa")
        print(f"  GxGxxG motifs            : {len(res['rossmann'])} at {[p for p, _ in res['rossmann']]}")
        print(f"  WxWxIP (FDH-diagnostic)  : {res['wxwxip'] or 'ABSENT'}")
        print(f"  WxW (relaxed)            : {res['wxw'] or 'ABSENT'}")
        print()

    controls_positive = all(results[acc]["wxwxip"] for acc in CONTROLS)
    print(f"positive controls detected WxWxIP: {controls_positive}")
    if not controls_positive:
        print("  WARNING: the scan failed on a known halogenase, so a negative result means nothing.")

    (HERE / "motif_scan.json").write_text(
        json.dumps({"labels": labels, "results": results, "controls_positive": controls_positive}, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
