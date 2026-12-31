#!/usr/bin/env python3
"""Re-derive the GO-annotation counts behind the PTHR18966 cnidarian review.

Question
--------
Does any molecular function that commits to which ion passes reach a cnidarian
member of PTHR18966? The family review answers no, and that answer rests
entirely on counts from QuickGO. A negative result is exactly the kind of claim
a malformed query reports confidently and silently, so this script re-derives
every figure the review quotes, and runs the positive controls that show the
queries can return a hit at all.

What it emits
-------------
For the cnidarian accessions in ``work/cnidarian.tsv`` (written by
``fetch_inputs.sh``):

* total annotation count and how many entries carry any annotation
* per-term counts, split by evidence code
* an explicit zero-check for each ion-committed or glutamate-committed term
* every IBA row, with the PANTHER node it descends from

and, separately, the taxon-level queries with their controls:

* ``GO:0004970`` and descendants across Cnidaria -- the load-bearing negative
* the same term query with no taxon filter -- control, must be non-zero
* every annotation in Cnidaria -- control, must be non-zero
* ``GO:0005216`` and descendants in Cnidaria -- control, must be non-zero

A control that comes back zero means the query shape is broken, not that the
finding is strong; the script says so and exits non-zero.

Usage
-----
    ./fetch_inputs.sh work
    python3 go_annotation_scan.py work
"""

from __future__ import annotations

import argparse
import collections
import json
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

import yaml

QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"

# The terms a wrong-branch propagation would have placed on cnidarian members,
# split by what each one actually commits to. Every label below was checked
# against cache/go/terms.csv and the live ontology service rather than written
# from memory, and the split follows each term's ancestry, not its name:
# GO:0005234 and GO:0004970 say "ion channel", not "cation channel", and neither
# is under GO:0005261, so they constrain the gating ligand and not the permeant
# ion. Only the ION_COMMITTED group is what a potassium-selective receptor would
# falsify.
ION_COMMITTED_TERMS = {
    "GO:0004971": "AMPA glutamate receptor activity",
    "GO:0004972": "NMDA glutamate receptor activity",
    "GO:0015277": "kainate selective glutamate receptor activity",
    "GO:0099094": "ligand-gated monoatomic cation channel activity",
    "GO:0005261": "monoatomic cation channel activity",
}
LIGAND_COMMITTED_TERMS = {
    "GO:0008066": "glutamate receptor activity",
    "GO:0004970": "glutamate-gated receptor activity",
    "GO:0005234": "extracellularly glutamate-gated ion channel activity",
}
COMMITTED_TERMS = {**ION_COMMITTED_TERMS, **LIGAND_COMMITTED_TERMS}

CNIDARIA = "6073"


def get(params: dict, attempts: int = 4) -> dict:
    url = f"{QUICKGO}?{urllib.parse.urlencode(params)}"
    last: Exception | None = None
    for attempt in range(1, attempts + 1):
        req = urllib.request.Request(url, headers={"Accept": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=120) as fh:
                return json.load(fh)
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
            last = exc
            if attempt == attempts:
                break
            time.sleep(2 * attempt)
    raise RuntimeError(f"QuickGO request failed after {attempts} attempts: {url}") from last


def count_only(params: dict) -> int:
    """Hit count for a query, without pulling the rows."""
    return get({**params, "limit": 1})["numberOfHits"]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("work", nargs="?", default="work", help="work directory from fetch_inputs.sh")
    ap.add_argument("--out", default="go_annotation_scan.yaml")
    args = ap.parse_args()
    work = pathlib.Path(args.work)

    lines = (work / "cnidarian.tsv").read_text().splitlines()[1:]
    accessions = [ln.split("\t")[0] for ln in lines if ln.strip()]
    if not accessions:
        print("ERROR: no accessions in cnidarian.tsv; run ./fetch_inputs.sh first", file=sys.stderr)
        return 1

    # --- per-accession annotations -------------------------------------
    # QuickGO caps a page at 200 rows, and a batch of 40 accessions routinely
    # exceeds that. Paginate every batch to exhaustion and verify the row count
    # against the reported hit count: a silently truncated read here would turn
    # a real annotation into a zero, which is the error this script exists to
    # rule out.
    rows: list[dict] = []
    for i in range(0, len(accessions), 40):
        batch = ",".join(accessions[i : i + 40])
        page_no, hits, got = 1, None, 0
        while True:
            page = get({"geneProductId": batch, "limit": 200, "page": page_no})
            if hits is None:
                hits = page["numberOfHits"]
            rows += page["results"]
            got += len(page["results"])
            if got >= hits or not page["results"]:
                break
            page_no += 1
            time.sleep(0.2)
        if got != hits:
            print(
                f"ERROR: batch at {i} reported {hits} hits but {got} rows were read",
                file=sys.stderr,
            )
            return 1
        time.sleep(0.2)

    per_term = collections.Counter(r["goId"] for r in rows)
    per_term_evidence = collections.Counter((r["goId"], r["goEvidence"]) for r in rows)
    annotated = {r["geneProductId"] for r in rows}

    iba_rows = []
    for r in rows:
        if r["goEvidence"] != "IBA":
            continue
        nodes = [
            x["id"]
            for w in r.get("withFrom") or []
            for x in w.get("connectedXrefs", [])
            if x["db"] == "PANTHER"
        ]
        iba_rows.append(
            {
                "gene_product": r["geneProductId"],
                "term": r["goId"],
                "reference": r["reference"],
                "panther_nodes": nodes,
            }
        )

    committed = {
        term: {
            "label": label,
            "commits_to": "permeant ion" if term in ION_COMMITTED_TERMS else "gating ligand",
            "annotations_on_these_accessions": per_term.get(term, 0),
        }
        for term, label in COMMITTED_TERMS.items()
    }

    # Matching exact ids leaves a hole: a descendant of an ion-committed term
    # would not be caught. Re-ask QuickGO for each one with descendants, scoped
    # to these accessions, so the negative covers the subtree and not just the
    # id. The full term counter below closes the other half of the hole -- the
    # top-N view names only part of the corpus.
    for term, entry in committed.items():
        entry["with_descendants_on_these_accessions"] = sum(
            count_only(
                {
                    "geneProductId": ",".join(accessions[i : i + 40]),
                    "goId": term,
                    "goUsage": "descendants",
                    "goUsageRelationships": "is_a,part_of",
                }
            )
            for i in range(0, len(accessions), 40)
        )
        time.sleep(0.2)

    # --- taxon-level queries, each with its control --------------------
    descendants = {"goUsage": "descendants", "goUsageRelationships": "is_a,part_of"}
    finding = count_only(
        {"goId": "GO:0004970", **descendants, "taxonId": CNIDARIA, "taxonUsage": "descendants"}
    )
    controls = {
        "same_term_query_no_taxon_filter": count_only({"goId": "GO:0004970", **descendants}),
        "all_annotations_in_cnidaria": count_only(
            {"taxonId": CNIDARIA, "taxonUsage": "descendants"}
        ),
        "ion_channel_activity_in_cnidaria": count_only(
            {"goId": "GO:0005216", **descendants, "taxonId": CNIDARIA, "taxonUsage": "descendants"}
        ),
    }
    dead_controls = [name for name, n in controls.items() if n == 0]

    out = {
        "source": "QuickGO annotation search",
        "accessions_queried": len(accessions),
        "per_accession": {
            "total_annotations": len(rows),
            "entries_with_any_annotation": len(annotated),
            "entries_with_no_annotation": len(accessions) - len(annotated),
            "all_terms": [
                {
                    "term": t,
                    "count": n,
                    "by_evidence": {
                        ev: c for (tt, ev), c in per_term_evidence.items() if tt == t
                    },
                }
                for t, n in per_term.most_common()
            ],
            "committed_terms": committed,
            "iba_rows": iba_rows,
        },
        "taxon_level": {
            "finding": {
                "query": "GO:0004970 + descendants, taxon 6073 (Cnidaria) + descendants",
                "hits": finding,
            },
            "controls": controls,
            "controls_all_non_zero": not dead_controls,
        },
    }
    pathlib.Path(args.out).write_text(
        yaml.safe_dump(out, sort_keys=False, default_flow_style=False, width=100)
    )

    print(f"accessions queried          {len(accessions)}")
    print(f"annotations                 {len(rows)} over {len(annotated)} entries")
    print(f"IBA rows                    {len(iba_rows)}")
    total_committed = sum(v["annotations_on_these_accessions"] for v in committed.values())
    ion_exact = sum(
        committed[t]["annotations_on_these_accessions"] for t in ION_COMMITTED_TERMS
    )
    ion_desc = sum(
        committed[t]["with_descendants_on_these_accessions"] for t in ION_COMMITTED_TERMS
    )
    print(f"distinct terms              {len(per_term)} (all listed in the output)")
    print(f"ion-committed               {ion_exact} exact / {ion_desc} with descendants")
    print(f"ligand-committed            {total_committed - ion_exact} exact")
    print(f"GO:0004970+desc in Cnidaria {finding}")
    for name, n in controls.items():
        print(f"  control {name:34s} {n}")
    print(f"wrote {args.out}")

    if dead_controls:
        print(
            "ERROR: control query returned zero, so the negative above proves nothing: "
            + ", ".join(dead_controls),
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
