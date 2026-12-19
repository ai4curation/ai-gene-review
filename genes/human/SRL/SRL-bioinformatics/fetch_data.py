#!/usr/bin/env python3
"""Fetch the primary records needed to test the SRL long-form reading frame.

Downloads, into ``data/``:

* the GRCh38 genomic sequence of every SRL exon used by the analysis,
* the UniProt Q86TD4 isoform sequences,
* the Ensembl transcript/exon models for SRL.

Everything is cached; re-running is a no-op unless ``--refresh`` is given.
No results are computed here -- see ``frame_analysis.py``.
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
UNIPROT = "https://rest.uniprot.org"

# Transcripts that define the alternatives being compared.
TRANSCRIPTS = [
    "ENST00000399609",  # MANE Select; short form (exon 2 skipped)
    "ENST00000572111",  # full 1378 bp cassette exon; Ensembl biotype NMD
    "ENST00000990818",  # proximal donor 4206953 (1152 bp cassette)
    "ENST00001030349",  # proximal donor 4206989 (1116 bp cassette)
]

ISOFORMS = ["Q86TD4-1", "Q86TD4-2", "Q86TD4-3"]


def _get(url: str, dest: Path, accept: str, refresh: bool) -> str:
    """GET ``url`` into ``dest``, caching on disk. Returns the text."""
    if dest.exists() and not refresh:
        return dest.read_text()
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": "ai-gene-review/SRL"})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as fh:
                text = fh.read().decode()
            break
        except (urllib.error.URLError, TimeoutError) as exc:  # external service
            if attempt == 3:
                raise RuntimeError(f"failed to fetch {url}: {exc}") from exc
            time.sleep(5 * (attempt + 1))
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text)
    print(f"  wrote {dest.name} ({len(text)} chars)", file=sys.stderr)
    return text


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--refresh", action="store_true", help="re-download even if cached")
    args = ap.parse_args()

    print("Ensembl transcript models:", file=sys.stderr)
    exon_regions: set[tuple[int, int]] = set()
    for tid in TRANSCRIPTS:
        text = _get(
            f"{ENSEMBL}/lookup/id/{tid}?expand=1",
            DATA / f"{tid}.json",
            "application/json",
            args.refresh,
        )
        for exon in json.loads(text)["Exon"]:
            exon_regions.add((exon["start"], exon["end"]))

    print("Ensembl genomic sequence per exon (GRCh38, minus strand):", file=sys.stderr)
    for start, end in sorted(exon_regions):
        _get(
            f"{ENSEMBL}/sequence/region/human/16:{start}..{end}:-1?coord_system_version=GRCh38",
            DATA / f"exon_16_{start}_{end}_minus.fa",
            "text/x-fasta",
            args.refresh,
        )

    # Plus-strand window spanning the rs58255304 homopolymer, for the
    # repeat-length check and the cross-species comparison.
    _get(
        f"{ENSEMBL}/sequence/region/human/16:4206700..4206820:1?coord_system_version=GRCh38",
        DATA / "rs58255304_window_plus.fa",
        "text/x-fasta",
        args.refresh,
    )

    print("UniProt isoform sequences:", file=sys.stderr)
    for iso in ISOFORMS:
        _get(
            f"{UNIPROT}/uniprotkb/{iso}.fasta",
            DATA / f"{iso}.fasta",
            "text/plain",
            args.refresh,
        )
    # Rabbit sarcalumenin, the ortholog whose long form was cloned and
    # shown to carry an in-frame insert (Leberer 1989, PMID:2762314).
    _get(f"{UNIPROT}/uniprotkb/P13666.fasta", DATA / "P13666.fasta", "text/plain", args.refresh)

    print("done", file=sys.stderr)


if __name__ == "__main__":
    main()
