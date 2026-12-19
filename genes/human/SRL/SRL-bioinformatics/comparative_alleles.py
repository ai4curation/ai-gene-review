#!/usr/bin/env python3
"""Compare the GRCh38 reference alleles at the three SRL long-form sites with
other primates, using the Ensembl Compara EPO primate alignment.

The three sites are those at which the GRCh38 reference sequence and UniProt's
long-form isoform Q86TD4-1 disagree (see ``frame_analysis.py``):

* rs58255304  chr16:4,206,755-4,206,759  C homopolymer; sets the cassette exon's
  reading frame
* rs9922726   chr16:4,207,280            A>C, Ser296Ala in the long form
* rs9924822   chr16:4,207,285            T>C, Asn294Ser in the long form

For each site the script reports the aligned base (or homopolymer length) in
every species and internal (reconstructed ancestral) node of the alignment, and
states whether the human reference base is the majority state. It computes this
from the fetched alignment; no states are hardcoded.

Run:  python3 -I comparative_alleles.py [--refresh] [--json out.json]
"""

from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

DATA = Path(__file__).parent / "data"
ENSEMBL = "https://rest.ensembl.org"

# (label, window start, window end, site position(s) of interest)
WINDOWS = [
    ("homopolymer", 4206735, 4206790, None),
    ("missense_sites", 4207265, 4207300, (4207280, 4207285)),
]


def fetch_alignment(start: int, end: int, refresh: bool) -> list[dict]:
    dest = DATA / f"epo_primates_16_{start}_{end}.json"
    if dest.exists() and not refresh:
        return json.loads(dest.read_text())
    url = (f"{ENSEMBL}/alignment/region/human/16:{start}..{end}"
           f"?method=EPO&species_set_group=primates")
    req = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": "ai-gene-review/SRL"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=180) as fh:
                payload = json.loads(fh.read().decode())
            break
        except (urllib.error.URLError, TimeoutError) as exc:  # external service
            if attempt == 3:
                raise RuntimeError(f"failed to fetch {url}: {exc}") from exc
            time.sleep(5 * (attempt + 1))
    dest.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"  wrote {dest.name}", file=sys.stderr)
    return payload


def ungapped_index(seq: str, offset: int) -> int:
    """Alignment-column index of the ``offset``-th ungapped base of ``seq``.

    >>> ungapped_index("AC-GT", 2)
    3
    >>> ungapped_index("ACGT", 0)
    0
    """
    seen = 0
    for col, base in enumerate(seq):
        if base == "-":
            continue
        if seen == offset:
            return col
        seen += 1
    raise ValueError("offset beyond the ungapped length")


def homopolymer_run(seq: str, col: int) -> str:
    """The maximal run of one base (ignoring gaps) containing column ``col``.

    >>> homopolymer_run("ATCCCCCTG", 4)
    'CCCCC'
    >>> homopolymer_run("ATCC-CCTG", 3)
    'CCCC'
    """
    base = seq[col]
    if base == "-":
        raise ValueError("column is a gap in this sequence")
    lo = col
    while lo - 1 >= 0 and seq[lo - 1] in (base, "-"):
        lo -= 1
    hi = col
    while hi + 1 < len(seq) and seq[hi + 1] in (base, "-"):
        hi += 1
    return seq[lo : hi + 1].replace("-", "")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refresh", action="store_true")
    ap.add_argument("--json", type=Path)
    args = ap.parse_args()

    out: dict[str, object] = {}

    for label, start, end, sites in WINDOWS:
        blocks = fetch_alignment(start, end, args.refresh)
        rows = [a for block in blocks for a in block.get("alignments", [])]
        human = next(a for a in rows if a["species"] == "homo_sapiens")
        hseq = human["seq"]

        if sites is None:
            col = ungapped_index(hseq, HOMOPOLYMER_START - start)
            print(f"\n=== {label}: chr16:{start}-{end}, "
                  f"rs58255304 C homopolymer at chr16:{HOMOPOLYMER_START} ===")
            lengths: dict[str, int] = {}
            for a in rows:
                seq = a["seq"]
                if col >= len(seq) or seq[col] == "-":
                    # the human extra base is a gap here; measure the run anyway
                    nearby = [c for c in range(max(0, col - 6), min(len(seq), col + 7))
                              if seq[c] == "C"]
                    run = homopolymer_run(seq, nearby[0]) if nearby else ""
                else:
                    run = homopolymer_run(seq, col)
                lengths[a["species"]] = len(run)
                kind = "ancestral node" if "-" in a["species"] and "_" not in a["species"] else "species"
                print(f"  {a['species']:<55s} {len(run)}C   ({kind})")
            human_len = lengths["homo_sapiens"]
            others = [v for k, v in lengths.items() if k != "homo_sapiens"]
            print(f"\n  human GRCh38 reference run: {human_len} C")
            print(f"  every other row in the alignment: "
                  f"{sorted(set(others))} C "
                  f"(n={len(others)}, all equal: {len(set(others)) == 1})")
            print(f"  human reference matches the consensus of the other rows: "
                  f"{len(set(others)) == 1 and others[0] == human_len}")
            out[label] = {"run_lengths": lengths}
        else:
            print(f"\n=== {label}: chr16:{start}-{end} ===")
            site_states: dict[int, dict[str, str]] = {}
            for pos in sites:
                col = ungapped_index(hseq, pos - start)
                states = {a["species"]: (a["seq"][col] if col < len(a["seq"]) else "?")
                          for a in rows}
                site_states[pos] = states
            header = "  " + "species".ljust(55) + "  ".join(str(p) for p in sites)
            print(header)
            for a in rows:
                sp = a["species"]
                print(f"  {sp:<55s} " + "       ".join(site_states[p][sp] for p in sites))
            for pos in sites:
                states = site_states[pos]
                h = states["homo_sapiens"]
                others = [v for k, v in states.items() if k != "homo_sapiens" and v != "-"]
                majority = max(set(others), key=others.count) if others else "?"
                print(f"\n  chr16:{pos}: human GRCh38 = {h}; "
                      f"majority of other rows = {majority} "
                      f"({others.count(majority)}/{len(others)}); "
                      f"human reference is the majority state: {h == majority}")
            out[label] = {str(p): site_states[p] for p in sites}

    if args.json:
        args.json.write_text(json.dumps(out, indent=2) + "\n")
        print(f"\nwrote {args.json}", file=sys.stderr)


HOMOPOLYMER_START = 4206755

if __name__ == "__main__":
    main()
