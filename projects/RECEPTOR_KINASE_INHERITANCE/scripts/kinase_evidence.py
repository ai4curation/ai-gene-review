"""Bucket the human receptor kinases by the best evidence behind their kinase rows.

Usage: python scripts/kinase_evidence.py data/human_receptor_kinases.yaml data/ligand_named_terms.txt

Fetches, from QuickGO, each protein's rows to the 26 ligand-named terms and to the
generic kinase terms (exact term, not closure), then reports per protein:

- the best evidence of a direct GO:0004714 row;
- the best evidence of any row to a generic kinase term (GO:0004714, GO:0004713,
  GO:0004672, GO:0016301, GO:0019199);
- which of the two kinds of term it receives by IBA, and from which PAINT node.

"Best evidence" ranks experimental > other curated (TAS, NAS, IC, ISS, ...) > IBA >
IEA, so each protein is counted once, in its highest bucket. NOT rows are ignored.
"""
import collections
import json
import sys
import time
import urllib.parse
import urllib.request

import yaml

KINASE = ["GO:0004714", "GO:0004713", "GO:0004672", "GO:0016301", "GO:0019199"]
EXPERIMENTAL = {"EXP", "IDA", "IPI", "IMP", "IGI", "IEP", "HTP", "HDA", "HMP", "HGI", "HEP"}
URL = "https://www.ebi.ac.uk/QuickGO/services/annotation/search?"


def fetch(params):
    """Return QuickGO annotation results for one query, failing loudly."""
    req = urllib.request.Request(URL + urllib.parse.urlencode(params), headers={"Accept": "application/json"})
    for attempt in range(4):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=60))
            break
        except Exception:
            time.sleep(2 ** attempt)
    else:
        sys.exit(f"failed: {params}")
    if d["pageInfo"]["total"] > 1:
        sys.exit(f"more than one page: {params}")
    return d["results"]


def best(rows):
    """Highest evidence bucket among rows."""
    codes = {r["goEvidence"] for r in rows}
    if codes & EXPERIMENTAL:
        return "experimental"
    if codes - {"IBA", "IEA"}:
        return "other curated"
    if "IBA" in codes:
        return "IBA"
    if "IEA" in codes:
        return "IEA"
    return "none"


cfg = yaml.safe_load(open(sys.argv[1]))
ligand = [line.split(" ! ")[0] for line in open(sys.argv[2]) if line.strip()]
counts = collections.defaultdict(collections.Counter)
for sym, acc in cfg["accessions"].items():
    rows = fetch({"geneProductId": "UniProtKB:" + acc, "goId": ",".join(ligand + KINASE), "goUsage": "exact", "limit": 200})
    rows = [r for r in rows if not (r["qualifier"] or "").startswith("NOT")]
    b4714 = best([r for r in rows if r["goId"] == "GO:0004714"])
    bkin = best([r for r in rows if r["goId"] in KINASE])
    iba = sorted({r["goId"] for r in rows if r["goEvidence"] == "IBA"})
    nodes = sorted({x["id"] for r in rows if r["goEvidence"] == "IBA" for w in r["withFrom"] or [] for x in w["connectedXrefs"] if x["db"] == "PANTHER"})
    kind = ("ligand-named and kinase" if set(iba) & set(KINASE) and set(iba) & set(ligand)
            else "kinase only" if set(iba) & set(KINASE) else "ligand-named only" if set(iba) & set(ligand) else "none")
    group = "pseudokinase" if sym in cfg["pseudokinases"] else "kinase"
    print(f"{sym}\t{group}\tGO:0004714={b4714}\tany kinase term={bkin}\tIBA={kind} {iba} {nodes}")
    counts[group, "GO:0004714"][b4714] += 1
    counts[group, "any kinase term"][bkin] += 1
    counts[group, "IBA"][kind] += 1
for key, c in sorted(counts.items()):
    print(key, dict(c), file=sys.stderr)
