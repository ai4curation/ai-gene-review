"""Reproducible Europe PMC search for experimentally inactive enzyme homologs.

Runs every query in ``queries.yaml`` over each date window and writes

* ``search-results.tsv``: one row per paper (PMID or Europe PMC id), with the
  queries and windows that found it, its first publication date, whether
  Europe PMC holds or links open full text, and three abstract screens
  (see :func:`screens`). Abstracts are not committed; they are cached under
  ``.cache/pseudoenzyme-search/`` for triage.
* ``search-log.yaml``: the run date, the exact query strings and each query's
  hit count and number of records retrieved per window.

The screens only order papers for reading. Triage (``triage.yaml``) is done by
a curator reading the abstract or full text, never from the screens.

Usage::

    uv run python projects/PSEUDOENZYMES/literature_search/search.py
"""

from __future__ import annotations

import csv
import json
import re
from datetime import date
from pathlib import Path

import typer
import yaml

from ai_gene_review.litscan.europepmc import Publication, search
from ai_gene_review.litscan.polite import PoliteClient

HERE = Path(__file__).parent
CACHE = (
    HERE.parents[2] / ".cache" / "pseudoenzyme-search"
)  # repository root, wherever the script runs from

ABSENCE = re.compile(
    r"\b(no detectable|undetectable|not detectable|lack(s|ed|ing)? (any )?"
    r"(catalytic|enzymatic|kinase|phosphatase|protease|peptidase|hydrolase|"
    r"gtpase|atpase|nuclease|transferase|ligase|deubiquitinase|activity)|"
    r"devoid of|catalytically (inactive|dead|incompetent|inert)|"
    r"enzymatically (inactive|dead|inert)|did not (exhibit|show|display|detect)|"
    r"failed to (cleave|hydrolyse|hydrolyze|phosphorylate|dephosphorylate|"
    r"catalyse|catalyze)|no (catalytic|enzymatic|kinase|phosphatase|protease)"
    r" activity|inactive (paralog|paralogue|homolog|homologue))",
    re.I,
)
RESIDUES = re.compile(
    r"\b(catalytic (residue|triad|dyad|site|cysteine|serine|histidine|aspartate|"
    r"lysine|motif)s?|active[- ]site (residue|cysteine|serine|histidine)s?|"
    r"HRD|DFG|VAIK|CX5R|HExxH|HEXXH|P-loop|Walker [AB])\b",
    re.I,
)
PSEUDO = re.compile(r"\bpseudo-?[a-z]*(ase|enzyme|kinase)s?\b", re.I)


def screens(text: str) -> dict[str, bool]:
    """Flag phrasing that suggests a tested absence of activity.

    >>> screens("PSKH2 lacks kinase activity; the HRD motif is lost.")
    {'absence_phrase': True, 'residue_phrase': True, 'pseudo_word': False}
    >>> screens("A pseudokinase scaffold.")["pseudo_word"]
    True
    """
    return {
        "absence_phrase": bool(ABSENCE.search(text)),
        "residue_phrase": bool(RESIDUES.search(text)),
        "pseudo_word": bool(PSEUDO.search(text)),
    }


def window_query(query: str, common: str, start: str, end: str) -> str:
    """Combine a query with the common filter and a first-publication-date window.

    >>> window_query("(pseudokinase)", 'NOT PUB_TYPE:"review"', "2025-06-01", "2026-12-01")
    '(pseudokinase) NOT PUB_TYPE:"review" AND FIRST_PDATE:[2025-06-01 TO 2026-12-01]'
    """
    return f"{query} {common} AND FIRST_PDATE:[{start} TO {end}]"


def key(pub: Publication) -> str:
    """Stable paper key: PMID:n, else the Europe PMC source:id."""
    return pub.reference_id if pub.pmid else f"{pub.source}:{pub.record_id}"


def main(out_dir: Path = HERE, config: Path = HERE / "queries.yaml") -> None:
    """Run the search and write the results table and log."""
    spec = yaml.safe_load(config.read_text())
    client = PoliteClient(min_intervals={"www.ebi.ac.uk": 0.5})
    CACHE.mkdir(parents=True, exist_ok=True)
    papers: dict[str, dict] = {}
    log: dict = {
        "run_date": date.today().isoformat(),
        "source": "Europe PMC REST search",
        "runs": [],
    }
    for window in spec["windows"]:
        for q in spec["queries"]:
            full = window_query(
                " ".join(q["query"].split()),
                " ".join(spec["common_filter"].split()),
                window["start"],
                window["end"],
            )
            hits, pubs = search(full, max_records=window["max_records"], client=client)
            log["runs"].append(
                {
                    "query_id": q["id"],
                    "window": window["name"],
                    "query": full,
                    "hit_count": hits,
                    "retrieved": len(pubs),
                }
            )
            typer.echo(f"{window['name']:8} {q['id']:40} hits={hits:6} got={len(pubs)}")
            for pub in pubs:
                k = key(pub)
                row = papers.setdefault(
                    k,
                    {
                        "paper": k,
                        "doi": pub.doi,
                        "first_publication_date": pub.publication_date,
                        "window": window["name"],
                        "full_text_open": pub.full_text_available,
                        "journal": pub.journal,
                        "title": pub.title,
                        "queries": [],
                        **screens(f"{pub.title} {pub.abstract}"),
                    },
                )
                if q["id"] not in row["queries"]:
                    row["queries"].append(q["id"])
                cache_file = CACHE / f"{k.replace(':', '_').replace('/', '_')}.json"
                cache_file.write_text(json.dumps(pub.__dict__))
    rows = sorted(
        papers.values(),
        key=lambda r: (r["first_publication_date"], r["paper"]),
        reverse=True,
    )
    fields = [
        "paper",
        "doi",
        "first_publication_date",
        "window",
        "full_text_open",
        "absence_phrase",
        "residue_phrase",
        "pseudo_word",
        "queries",
        "journal",
        "title",
    ]
    with (out_dir / "search-results.tsv").open("w", newline="") as fh:
        writer = csv.DictWriter(
            fh, fieldnames=fields, delimiter="\t", lineterminator="\n"
        )
        writer.writeheader()
        for r in rows:
            writer.writerow({**r, "queries": ",".join(sorted(r["queries"]))})
    log["unique_papers"] = {
        w["name"]: sum(1 for r in rows if r["window"] == w["name"])
        for w in spec["windows"]
    }
    log["absence_phrase_papers"] = {
        w["name"]: sum(
            1 for r in rows if r["window"] == w["name"] and r["absence_phrase"]
        )
        for w in spec["windows"]
    }
    (out_dir / "search-log.yaml").write_text(
        yaml.safe_dump(log, sort_keys=False, width=100)
    )


if __name__ == "__main__":
    typer.run(main)
