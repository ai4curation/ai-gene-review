"""Find ComplexPortal (CP) annotations whose GO term GO's own taxon rules exclude from the species.

Downloads every GO annotation assigned by ComplexPortal for one taxon from QuickGO, reads the taxon
constraints of each distinct term, and compares them with the taxon's lineage from UniProt. It
lists the conflicts. It does not say whose error a conflict is: the constraint can be wrong as well
as the annotation, so each one has to be read (see case 2 on the project page).

Usage (from repo root; give one NCBI taxon id as it appears in GOA, e.g. 83333 for E. coli K-12):
  uv run python projects/COMPLEXPORTAL/scripts/cp_taxon_check.py 83333 \
      projects/COMPLEXPORTAL/data/cp_taxon_conflicts_83333.yaml

The output is a snapshot of live services and records the date and the GO release it was made with.
"""
import csv
import datetime
import json
import sys
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import yaml

QUICKGO = "https://www.ebi.ac.uk/QuickGO/services"
UNIPROT_TAXONOMY = "https://rest.uniprot.org/taxonomy"
BATCH = 25


def fetch(url, accept="application/json"):
    """Return the body at *url*, retrying, and raise if every attempt fails."""
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"Accept": accept})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read().decode()
        except OSError:
            if attempt == 4:
                raise
            time.sleep(2**attempt)


def lineage(taxon):
    """The taxon and all its ancestors, as a set of NCBI taxon ids, with the taxon's name."""
    d = json.loads(fetch(f"{UNIPROT_TAXONOMY}/{taxon}.json"))
    return {taxon, 1} | {x["taxonId"] for x in d["lineage"]}, d["scientificName"]


def cp_rows(taxon):
    """All CP-assigned annotation rows for exactly this taxon."""
    query = {"assignedBy": "ComplexPortal", "taxonId": taxon, "taxonUsage": "exact"}
    text = fetch(f"{QUICKGO}/annotation/downloadSearch?" + urllib.parse.urlencode(
        {**query, "downloadLimit": 2000000}), accept="text/tsv")
    rows = list(csv.DictReader(text.splitlines(), delimiter="\t"))
    if not rows:
        raise SystemExit(f"no ComplexPortal rows for taxon {taxon}; GOA may use a strain-level id")
    expected = json.loads(fetch(f"{QUICKGO}/annotation/search?" + urllib.parse.urlencode(
        {**query, "limit": 1})))["numberOfHits"]
    if len(rows) != expected:
        raise SystemExit(f"downloaded {len(rows)} rows but QuickGO reports {expected}")
    return rows


def term_records(ids):
    url = f"{QUICKGO}/ontology/go/terms/{urllib.parse.quote(','.join(ids))}/complete"
    return json.loads(fetch(url))["results"]


def conflicts_with(constraint, ancestors):
    """True when *constraint* excludes a taxon with these *ancestors*.

    A constraint on a taxon union carries several ids in one string ("2, 2157").
    """
    named = {int(x) for x in str(constraint["taxId"]).split(",")}
    if constraint["relationship"] == "only_in_taxon":
        return not named & ancestors
    if constraint["relationship"] == "never_in_taxon":
        return bool(named & ancestors)
    raise ValueError(f"unknown taxon relation {constraint['relationship']!r}")


def main(taxon, out_path):
    ancestors, name = lineage(taxon)
    rows = cp_rows(taxon)
    ids = sorted({r["GO TERM"] for r in rows})
    with ThreadPoolExecutor(4) as ex:
        records = [t for batch in ex.map(
            term_records, [ids[i:i + BATCH] for i in range(0, len(ids), BATCH)]) for t in batch]
    terms = {t["id"]: t for t in records}
    unresolved = sorted(set(ids) - set(terms))

    conflicts = []
    for go_id in ids:
        term = terms.get(go_id, {})
        broken = [c for c in term.get("taxonConstraints") or [] if conflicts_with(c, ancestors)]
        if broken:
            conflicts.append({
                "term": {"id": go_id, "label": term["name"]},
                "definition": term["definition"]["text"],
                "constraints": sorted({f"{c['relationship']} {c['taxName']} (NCBITaxon:{c['taxId']})"
                                       for c in broken}),
                "annotations": [{
                    "id": f"{r['GENE PRODUCT DB']}:{r['GENE PRODUCT ID']}",
                    "symbol": r["SYMBOL"],
                    "qualifier": r["QUALIFIER"],
                    "evidence": r["GO EVIDENCE CODE"],
                    "reference": r["REFERENCE"],
                } for r in sorted(rows, key=lambda r: (r["GENE PRODUCT DB"], r["GENE PRODUCT ID"]))
                    if r["GO TERM"] == go_id],
            })
    go = json.loads(fetch(f"{QUICKGO}/ontology/go/about"))["go"]
    yaml.safe_dump({
        "source": "QuickGO annotation and ontology services; lineage from UniProt taxonomy",
        "retrieved": datetime.date.today().isoformat(),
        "go_release": go["timestamp"],
        "taxon": {"id": f"NCBITaxon:{taxon}", "label": name},
        "annotations_checked": len(rows),
        "annotations_on_complexes": sum(r["GENE PRODUCT DB"] == "ComplexPortal" for r in rows),
        "terms_checked": len(terms),
        "terms_with_a_taxon_constraint": sum(bool(t.get("taxonConstraints")) for t in records),
        "terms_not_resolved": unresolved,
        "conflicts": conflicts,
    }, open(out_path, "w"), sort_keys=False, allow_unicode=True, width=100)
    print(f"{name}: {len(rows)} rows, {len(terms)} terms, {len(unresolved)} not resolved, "
          f"{len(conflicts)} terms in conflict")


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])
