"""Refresh gocam_batches.yaml against a git ref and, optionally, the files of open PRs.

Removes from each batch the GO-CAMs that already have a GoCamReview and the genes that
already have a gene review, and records them under ``dropped_since_plan``. Gene entries
that are isoforms, cleavage chains or Protein Ontology forms are first resolved to the
gene folder they would be reviewed in. Entries that cannot get a gene review (the PR root
class, ComplexPortal complexes) move to ``not_gene_reviewable``. ``n_gene_products`` is
recomputed from ``gocams/index.tsv``.

Usage (from the repository root)::

    gh api "repos/ai4curation/ai-gene-review/pulls?state=open&per_page=100" ...  # optional, see below
    python projects/GOCAM_MODULE_ALIGNMENT/refresh_gocam_batches.py \\
        --ref origin/main --open-pr-files open_pr_files.tsv \\
        --move-gene UniProtKB:Q9Y297=hedgehog

``--open-pr-files`` is a TSV of ``<pr number>\\t<changed path>`` lines, one per file
changed by an open PR. It is read as-is; the script makes no network calls.
"""

from __future__ import annotations

import argparse
import collections
import csv
import datetime
import io
import re
import subprocess
from pathlib import Path

import yaml

PLAN = Path("projects/GOCAM_MODULE_ALIGNMENT/gocam_batches.yaml")

# Label species suffix -> genes/ directory.
SPECIES_DIR = {
    "Hsap": "human",
    "Mmus": "mouse",
    "Rnor": "rat",
    "Cele": "worm",
    "Scer": "yeast",
    "Spom": "SCHPO",
    "Dmel": "DROME",
    "Drer": "DANRE",
    "Xlae": "XENLA",
    "Xtro": "XENTR",
    "Ecol": "ECOLI",
}

NOT_REVIEWABLE = re.compile(r"^(ComplexPortal:|PR:000000001$)")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout


def resolve_gene(entry: dict, labels: dict[str, str]) -> tuple[str, str, str | None]:
    """Return (gene id, symbol, species code) for the gene folder an entry is reviewed in."""
    gid, label = entry["id"], entry["label"]
    sym, _, sp = label.rpartition(" ")
    if not sym:
        sym, sp = label, ""
    host = gid
    if gid.startswith("UniProtKB:"):
        # Isoform (P51449-2) or cleavage chain (P10071-PRO_0000406137): host accession.
        host = re.sub(r"-(PRO_\d+|\d+)$", "", gid)
        if host != gid:
            sym = labels.get(host, "").rpartition(" ")[0] or sym.split("-")[0]
    elif gid.startswith("PR:"):
        acc = re.match(r"^PR:([A-Z0-9]{6,10})-\d+$", gid)
        if acc:
            host = f"UniProtKB:{acc.group(1)}"
        sym = sym.split("/")[0]
        if sp == "Mmus" and len(sym) > 1 and sym[0] == "m" and sym[1:].isupper():
            sym = sym[1:].capitalize()
        # Only when the PR: id carried an accession we resolved away from. For a bare
        # PR: id, host is still gid, and labels[gid] is that same id's index.tsv label
        # -- the state string ("spg1/GTP Spom") -- so the override would re-expand the
        # symbol the split above just stripped, and the gene would never match its
        # genes/ folder.
        if host != gid:
            host_label = labels.get(host)
            if host_label:
                sym = host_label.rpartition(" ")[0]
    return host, sym, sp or None


def species_dir(sp: str | None) -> str | None:
    """Return the genes/ directory for a label species suffix, or None if it has none.

    Model organisms use a lowercase directory name (SPECIES_DIR). Every other species
    lives in a directory named after its UniProt mnemonic, which is the label suffix
    itself: ``epr BACSU`` -> ``genes/BACSU``, ``fliC SALTY`` -> ``genes/SALTY``. An
    ``NCBITaxon:<id>`` suffix carries no mnemonic and so cannot be resolved; None never
    matches a reviewed gene, which keeps those entries in the plan as before.
    """
    if not sp:
        return None
    if sp in SPECIES_DIR:
        return SPECIES_DIR[sp]
    if sp.startswith("NCBITaxon:"):
        return None
    return sp


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--plan", type=Path, default=PLAN)
    ap.add_argument("--out", type=Path, default=PLAN)
    ap.add_argument("--ref", default="origin/main", help="git ref to check reviews against")
    ap.add_argument("--open-pr-files", type=Path, help="TSV of <pr>\\t<path> for open PRs")
    ap.add_argument("--move-gene", action="append", default=[], help="GENE_ID=BATCH: give gene ownership to BATCH")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()

    plan = yaml.safe_load(a.plan.read_text())
    base = git("rev-parse", a.ref).strip()
    paths = git("ls-tree", "-r", "--name-only", a.ref, "--", "gocams", "genes").splitlines()

    reviewed_models = {p.split("/")[1] for p in paths if p.startswith("gocams/") and p.endswith("-review.yaml")}
    reviewed_genes = {
        (p.split("/")[1], p.split("/")[2].lower()) for p in paths if p.startswith("genes/") and p.endswith("-ai-review.yaml")
    }

    pr_models: dict[str, set[str]] = collections.defaultdict(set)
    pr_genes: dict[tuple[str, str], set[str]] = collections.defaultdict(set)
    if a.open_pr_files:
        for line in a.open_pr_files.read_text().splitlines():
            num, _, f = line.partition("\t")
            parts = f.split("/")
            if parts[0] == "gocams" and len(parts) > 2 and f.endswith("-review.yaml"):
                pr_models[parts[1]].add(num)
            if parts[0] == "genes" and len(parts) > 3 and f.endswith("-ai-review.yaml"):
                pr_genes[(parts[1], parts[2].lower())].add(num)

    index = collections.defaultdict(set)
    labels: dict[str, str] = {}
    for row in csv.DictReader(io.StringIO(git("show", f"{a.ref}:gocams/index.tsv")), delimiter="\t"):
        if row["gene_product"]:
            index[row["model_id"]].add(row["gene_product"])
            labels.setdefault(row["gene_product"], row["gene_label"])

    batches = {b["batch"]: b for b in plan["batches"]}
    for spec in a.move_gene:
        gid, _, to = spec.partition("=")
        entry = None
        for b in plan["batches"]:
            for g in list(b.get("genes_to_review") or []):
                if g["id"] == gid:
                    b["genes_to_review"].remove(g)
                    entry = g
        if entry is None:
            entry = {"id": gid, "label": labels.get(gid, gid)}
        batches[to].setdefault("genes_to_review", []).append(entry)

    def why(found: bool, prs: set[str]) -> str | None:
        if found:
            return f"reviewed on main by {a.date}"
        if prs:
            return "in open PR " + ", ".join(f"#{p}" for p in sorted(prs, key=int))
        return None

    unresolved_species: collections.Counter[str] = collections.Counter()

    for b in plan["batches"]:
        dropped = b.setdefault("dropped_since_plan", {"models": [], "genes": []})
        keep = []
        for m in b["models"]:
            r = why(m["model"] in reviewed_models, pr_models.get(m["model"], set()))
            if r:
                dropped["models"].append({"model": m["model"], "reason": r})
            else:
                keep.append(m)
        b["models"] = keep

        genes, seen = [], set()
        for g in b.get("genes_to_review") or []:
            if NOT_REVIEWABLE.match(g["id"]):
                b.setdefault("not_gene_reviewable", []).append(g)
                continue
            host, sym, sp = resolve_gene(g, labels)
            if host != g["id"]:
                g = {"id": host, "label": f"{sym} {sp}" if sp else sym, "resolved_from": g["id"]}
            if host in seen:
                continue
            seen.add(host)
            sdir = species_dir(sp)
            if sdir is None and sp:
                unresolved_species[sp] += 1
            key = (sdir, sym.lower())
            r = why(key in reviewed_genes, pr_genes.get(key, set()))
            if r:
                dropped["genes"].append({"id": g["id"], "reason": r})
            else:
                genes.append(g)
        b["genes_to_review"] = genes
        if not dropped["models"] and not dropped["genes"]:
            b.pop("dropped_since_plan")

    owner = {g["id"]: b["batch"] for b in plan["batches"] for g in b["genes_to_review"]}
    for b in plan["batches"]:
        gp = set().union(*(index[m["model"]] for m in b["models"])) if b["models"] else set()
        hosts = {re.sub(r"-(PRO_\d+|\d+)$", "", x) for x in gp}
        b["n_models"] = len(b["models"])
        b["n_gene_products"] = len(gp)
        b["n_genes_to_review"] = len(b["genes_to_review"])
        deps = sorted({owner[x] for x in gp | hosts if x in owner and owner[x] != b["batch"]})
        if deps:
            b["depends_on_batches_for_genes"] = deps
        else:
            b.pop("depends_on_batches_for_genes", None)

    head = ["description", "generated", "refreshed", "base_commit", "n_batches", "n_models", "n_genes_to_review"]
    plan["refreshed"] = a.date
    plan["base_commit"] = base
    plan["n_batches"] = len(plan["batches"])
    plan["n_models"] = sum(b["n_models"] for b in plan["batches"])
    plan["n_genes_to_review"] = sum(b["n_genes_to_review"] for b in plan["batches"])
    plan = {**{k: plan[k] for k in head if k in plan}, **{k: v for k, v in plan.items() if k not in head}}
    a.out.write_text(yaml.safe_dump(plan, sort_keys=False, width=200, allow_unicode=True))
    print(f"{plan['n_models']} models, {plan['n_genes_to_review']} genes to review (base {base[:10]})")
    if unresolved_species:
        total = sum(unresolved_species.values())
        listed = ", ".join(f"{s} x{n}" for s, n in unresolved_species.most_common())
        print(f"{total} gene entries retained untested: no genes/ directory for {listed}")


if __name__ == "__main__":
    main()
