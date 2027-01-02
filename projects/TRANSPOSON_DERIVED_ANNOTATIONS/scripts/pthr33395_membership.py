"""Check whether fly Pericardin belongs with the reverse-transcriptase ORFs of PANTHER PTHR33395.

PAINT places Pericardin's heart and extracellular-matrix annotations (IBD, seed
FB:FBgn0028573) at node PTN008655974, so every leaf below it receives them as IBA. This
script collects what is needed to judge that placement:

1. the Pfam domains of every leaf of the PANTHER 19.0 family tree, by subfamily and species
   (UniProt REST);
2. the tree path from the PAINT node down to the Pericardin leaf, with the size of each
   clade on the way and Pericardin's sister clade;
3. pairwise identity in the PANTHER family alignment: Pericardin against each clade, and,
   as a baseline, transposon ORFs against the same clades;
4. the IBA rows that QuickGO serves from the node today, with a positive control
   (Pericardin's own IBA rows must be among them, or the query is malformed).

Nothing is hard-coded but the identifiers. Needs the PANTHER release cache
(`just fetch-panther-release`) and network access. Run from the repository root:

    uv run python projects/TRANSPOSON_DERIVED_ANNOTATIONS/scripts/pthr33395_membership.py \
        -o projects/TRANSPOSON_DERIVED_ANNOTATIONS/data/pthr33395_membership.yaml
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime
import io
import json
import sqlite3
import statistics
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

import yaml

from ai_gene_review.etl.panther_release import (
    DEFAULT_DB,
    PantherRelease,
    pairwise_alignment_stats,
)

FAMILY = "PTHR33395"
PAINT_NODE = "PTN008655974"
PERICARDIN = "Q9VTR6"
# Pfam domains of non-LTR retrotransposon ORF2 proteins: reverse transcriptase, the
# endonuclease/exonuclease/phosphatase (EEP) domain and the RT-associated EEP-like domain.
TE_PFAM = {"PF00078", "PF03372", "PF14529"}
UNIPROT = "https://rest.uniprot.org/uniprotkb/search"
QUICKGO = "https://www.ebi.ac.uk/QuickGO/services/annotation/search"


def _get(url: str, attempts: int = 5) -> bytes:
    for i in range(attempts):
        try:
            with urllib.request.urlopen(url, timeout=180) as resp:
                return resp.read()
        except Exception:  # noqa: BLE001 - network retries
            if i == attempts - 1:
                raise
            time.sleep(2**i)
    raise RuntimeError("unreachable")


def uniprot_pfam(accessions: list[str]) -> dict[str, dict]:
    """Accession -> {pfam: [...], species, name} from UniProt."""
    out: dict[str, dict] = {}
    for i in range(0, len(accessions), 100):
        query = " OR ".join(f"accession:{a}" for a in accessions[i : i + 100])
        url = (f"{UNIPROT}?format=tsv&size=500&fields=accession,protein_name,organism_name,xref_pfam"
               f"&query={urllib.parse.quote(query)}")
        text = _get(url).decode()
        for row in csv.DictReader(io.StringIO(text), delimiter="\t"):
            out[row["Entry"]] = {
                "pfam": sorted(p for p in row["Pfam"].split(";") if p),
                "species": row["Organism"].split(" (")[0],
                "name": row["Protein names"],
            }
    return out


def node_iba_rows(node: str) -> list[dict]:
    """IBA rows whose WITH/FROM names the PAINT node."""
    rows, page = [], 1
    while True:
        # QuickGO ignores goEvidence as a filter; filter by the IBA ECO code, and check again.
        url = (f"{QUICKGO}?withFrom=PANTHER:{node}&evidenceCode=ECO:0000318"
               f"&evidenceCodeUsage=exact&limit=200&page={page}")
        data = json.loads(_get(url))
        rows.extend(r for r in data.get("results", []) if r.get("goEvidence") == "IBA")
        total_pages = (data.get("pageInfo") or {}).get("total") or 1
        if page >= total_pages or not data.get("results"):
            break
        page += 1
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--db", type=Path, default=DEFAULT_DB)
    args = ap.parse_args(argv)

    release = PantherRelease(args.db)
    tree = release.tree(FAMILY)
    if tree is None:
        raise SystemExit(f"{FAMILY} not in {args.db}")
    con = sqlite3.connect(f"file:{args.db}?mode=ro", uri=True)
    an_ptn = {an: ptn for ptn, an in con.execute("select ptn, an from node where family=?", (FAMILY,))}
    an_sub = dict(con.execute("select an, subfamily from node where family=?", (FAMILY,)))
    ptn_an = {ptn: an for an, ptn in an_ptn.items()}

    leaves = tree.leaves_below(tree.lineage(ptn_an[PAINT_NODE])[0])  # lineage() runs root first
    acc_of = {an: tree.leaf(an).accession for an in leaves}
    info = uniprot_pfam(sorted(acc_of.values()))

    # 1. Domain architecture by subfamily and species.
    architectures = {}
    for sub in sorted({an_sub.get(an, "") for an in leaves}):
        counts = collections.Counter(
            (info.get(acc_of[an], {}).get("species", "?"),
             ",".join(info.get(acc_of[an], {}).get("pfam", [])) or "none")
            for an in leaves if an_sub.get(an, "") == sub)
        architectures[sub] = [{"species": s, "pfam": p, "leaves": n} for (s, p), n in counts.most_common()]

    # 2. Path from the PAINT node to Pericardin.
    node_an = ptn_an[PAINT_NODE]
    below = tree.leaves_below(node_an)

    def domain_class(an: str) -> str:
        pfam = set(info.get(acc_of[an], {}).get("pfam", []))
        if pfam & TE_PFAM:
            return "transposon domain (" + ", ".join(sorted(TE_PFAM)) + ")"
        if "PF07054" in pfam:
            return "Pericardin repeat (PF07054)"
        return "no Pfam domain" if not pfam else "other Pfam only: " + ",".join(sorted(pfam))

    leaves_below_node = dict(collections.Counter(domain_class(an) for an in below).most_common())
    prc_an = tree.find_leaf(f"UniProtKB:{PERICARDIN}")
    path = []
    for an in tree.path(node_an, prc_an):
        n = tree.nodes[an]
        path.append({
            "node": f"PANTHER:{an_ptn.get(an, an)}",
            "event": n.event,
            "taxon": n.taxon or None,
            "leaves": len(tree.leaves_below(an)),
            "subfamily": an_sub.get(an),
        })
    parent = tree.nodes[prc_an].parent
    sister = [k for k in tree.nodes[parent].children if k != prc_an]
    sister_leaves = [leaf for k in sister for leaf in tree.leaves_below(k)]
    sister_desc = {
        "node": f"PANTHER:{an_ptn.get(sister[0], sister[0])}" if len(sister) == 1 else None,
        "leaves": len(sister_leaves),
        "species": sorted({info.get(acc_of[leaf], {}).get("species", "?") for leaf in sister_leaves}),
        "pfam_domains": sorted({p for leaf in sister_leaves for p in info.get(acc_of[leaf], {}).get("pfam", [])}),
    }

    # 3. Alignment identity: Pericardin, and transposon ORFs as baseline, against clades.
    aln = release.alignment(FAMILY)

    def clade_identity(row_an: str, clade_root: str) -> dict:
        stats = [pairwise_alignment_stats(aln[row_an], aln[leaf])
                 for leaf in tree.leaves_below(clade_root) if leaf in aln and leaf != row_an]
        return {"pairs": len(stats),
                "median_identity": round(statistics.median(s.identity for s in stats), 3),
                "median_coverage_of_query": round(statistics.median(s.coverage_of_self for s in stats), 3)}

    clades = {"pericardin_sister_clade": sister[0]}
    for child in tree.nodes[node_an].children:
        if not tree.is_ancestor(child, prc_an) and child != prc_an:
            clades["other_branch_of_paint_node"] = child
    identity = {"Q9VTR6 Pericardin": {name: clade_identity(prc_an, root) for name, root in clades.items()}}
    for an in sister_leaves[:3]:
        identity[f"{acc_of[an]} ({info.get(acc_of[an], {}).get('species', '?')})"] = {
            name: clade_identity(an, root) for name, root in clades.items()}

    # 4. IBA rows QuickGO serves from the node.
    rows = node_iba_rows(PAINT_NODE)
    proteins = {r["geneProductId"].split(":", 1)[1] for r in rows}
    in_tree = set(acc_of.values())
    below_node = {acc_of[an] for an in below}
    iba = {
        "node": f"PANTHER:{PAINT_NODE}",
        "rows": len(rows),
        "proteins": len(proteins),
        "taxa": len({r["taxonId"] for r in rows}),
        "rows_by_term": dict(collections.Counter(r["goId"] for r in rows).most_common()),
        "positive_control_pericardin_present": PERICARDIN in proteins,
        "proteins_not_in_tree": len(proteins - in_tree),
        "proteins_not_below_paint_node": len(proteins - below_node),
        "proteins_with_pericardin_repeat_PF07054": sorted(
            a for a in proteins if "PF07054" in info.get(a, {}).get("pfam", [])),
    }

    out = {
        "source": {
            "generated_by": "projects/TRANSPOSON_DERIVED_ANNOTATIONS/scripts/pthr33395_membership.py",
            "run_date": datetime.date.today().isoformat(),
            "panther_release": release.manifest().get("release", ""),
            "family": f"PANTHER:{FAMILY}",
            "tree_leaves": len(leaves),
        },
        "domain_architectures": architectures,
        "leaves_below_paint_node": leaves_below_node,
        "paint_node_to_pericardin": path,
        "pericardin_sister_clade": sister_desc,
        "alignment_identity": identity,
        "node_iba_rows": iba,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(yaml.safe_dump(out, sort_keys=False, width=100, allow_unicode=True))
    print(yaml.safe_dump({k: out[k] for k in ("pericardin_sister_clade", "alignment_identity", "node_iba_rows")},
                         sort_keys=False, width=100))
    return 0


if __name__ == "__main__":
    sys.exit(main())
