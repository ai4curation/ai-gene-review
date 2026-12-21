"""Where gene reviews depart from Rhea-derived GO annotations.

A GOA row is Rhea-derived when its WITH/FROM column names a RHEA reaction. That covers the
direct rhea2go projection (GO_REF:0000116) and the combined-automated rows (GO_REF:0000120)
that merge Rhea with EC, InterPro and other sources. It is keyed on WITH/FROM rather than on
evidence code or GO_REF, so it keeps working if Rhea-derived rows change evidence code.

Each Rhea-derived row is matched to its review row on (GO term, evidence code, reference)
and classified by the review's verdict:

  AGREE      ACCEPT or KEEP_AS_NON_CORE, with no contributes_to row on the same term
  RELATION   the review records contributes_to for the same term (on any row, including NEW),
             or MODIFY whose only replacement is the same term, and does not accept the
             projected `enables` row: the activity is right, but the protein only contributes
             to a complex's activity
  RELATION_ACCEPTED
             the review records contributes_to for the term but also ACCEPTs (or keeps) the
             projected `enables` row; the two rows contradict each other, so these need a look
  REFINE     MODIFY to a descendant of the projected term (the projection is true but general)
  GENERALIZE MODIFY to an ancestor (the projection was too specific)
  LATERAL    MODIFY to a term in neither lineage (the projection named the wrong activity)
  REJECT     REMOVE or MARK_AS_OVER_ANNOTATED
  GENERAL    TOO_GENERAL
  UNDECIDED  UNDECIDED, PENDING or no action
  UNREVIEWED no review row matches the GOA row

The REFINE / GENERALIZE / LATERAL split needs GO's is_a/part_of closure, read from an OAK
GO SQLite file (--go-db; default ~/.data/oaklib/go.db, which `runoak -i sqlite:obo:go`
downloads). Without it these rows are reported as TERM.

Output: a TSV with one row per (gene, GO term, evidence, reference) for every class except
AGREE, with the RHEA ids and the review's reason, plus a Markdown summary (counts, sole-source vs combined rows, reactions overridden in more than
one review).

Usage: python projects/RHEA/rhea_overrides.py [--genes genes] [--tsv OUT.tsv] [--md OUT.md]
"""
import argparse
import collections
import csv
import glob
import os
import sys

import yaml

try:
    Loader = yaml.CSafeLoader
except AttributeError:  # pragma: no cover
    Loader = yaml.SafeLoader

AGREE_ACTIONS = {"ACCEPT", "KEEP_AS_NON_CORE"}
REJECT_ACTIONS = {"REMOVE", "MARK_AS_OVER_ANNOTATED"}
CLASSES = ["AGREE", "RELATION", "RELATION_ACCEPTED", "REFINE", "GENERALIZE", "LATERAL", "TERM",
           "REJECT", "GENERAL", "UNDECIDED", "UNREVIEWED"]
NOT_OVERRIDE = {"AGREE", "REFINE", "UNREVIEWED"}


def rhea_rows(goa_path):
    """Rhea-derived GOA rows, keyed by (go, evidence, reference)."""
    out = collections.defaultdict(lambda: {"rhea": set(), "sole": True, "qualifiers": set()})
    with open(goa_path, newline="") as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) < 11 or row[0] == "GENE PRODUCT DB":
                continue
            withfrom = [w for part in row[10].split("|") for w in part.split(",") if w]
            rhea = {w for w in withfrom if w.startswith("RHEA:")}
            if not rhea or row[3].startswith("NOT"):
                continue
            key = (row[4], row[8], row[9])
            rec = out[key]
            rec["rhea"] |= rhea
            rec["label"] = row[5]
            rec["qualifiers"].add(row[3])
            if len(rhea) != len(withfrom):
                rec["sole"] = False
    return out


class Ancestors:
    """is_a/part_of closure from an OAK SQLite GO file; empty if unavailable."""

    def __init__(self, path):
        self.con = None
        if path and os.path.exists(path):
            import sqlite3
            self.con = sqlite3.connect(f"file:{path}?mode=ro", uri=True)
        self.cache = {}

    def __call__(self, term):
        if self.con is None:
            return None
        if term not in self.cache:
            q = ("select object from entailed_edge where subject=? and "
                 "predicate in ('rdfs:subClassOf','BFO:0000050')")
            self.cache[term] = {r[0] for r in self.con.execute(q, (term,))} | {term}
        return self.cache[term]


def term_shift(term, repl, anc):
    a = anc(term)
    if a is None:
        return "TERM"
    kinds = set()
    for r in repl:
        ra = anc(r) or {r}
        kinds.add("REFINE" if term in ra else "GENERALIZE" if r in a else "LATERAL")
    for k in ("LATERAL", "GENERALIZE", "REFINE"):
        if k in kinds:
            return k
    return "TERM"


def classify(ann, contrib_terms, anc):
    review = ann.get("review") or {}
    action = review.get("action") or "UNDECIDED"
    term = ann["term"]["id"]
    repl = [t.get("id") for t in review.get("proposed_replacement_terms") or [] if t]
    if term in contrib_terms or (action == "MODIFY" and repl and set(repl) == {term}):
        return ("RELATION_ACCEPTED" if action in AGREE_ACTIONS else "RELATION"), action, repl
    if action in AGREE_ACTIONS:
        return "AGREE", action, repl
    if action == "MODIFY":
        return (term_shift(term, repl, anc) if repl else "TERM"), action, repl
    if action in REJECT_ACTIONS:
        return "REJECT", action, repl
    if action == "TOO_GENERAL":
        return "GENERAL", action, repl
    return "UNDECIDED", action, repl


def gene_list(genes, limit=12):
    g = sorted(genes)
    return ", ".join(g[:limit]) + (f", ... (+{len(g) - limit})" if len(g) > limit else "")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--genes", default="genes")
    ap.add_argument("--tsv", default="projects/RHEA/overrides/rhea_overrides.tsv")
    ap.add_argument("--md", default="projects/RHEA/overrides/RHEA-OVERRIDES-SUMMARY.md")
    ap.add_argument("--go-db", default=os.path.expanduser("~/.data/oaklib/go.db"))
    a = ap.parse_args()
    anc = Ancestors(a.go_db)
    if anc.con is None:
        print(f"no GO db at {a.go_db}; MODIFY rows reported as TERM", file=sys.stderr)

    rows = []
    for goa in sorted(glob.glob(f"{a.genes}/*/*/*-goa.tsv")):
        gdir = os.path.dirname(goa)
        org, gene = gdir.split(os.sep)[-2:]
        rr = rhea_rows(goa)
        if not rr:
            continue
        rev_path = os.path.join(gdir, f"{gene}-ai-review.yaml")
        if not os.path.exists(rev_path):
            continue
        try:
            doc = yaml.load(open(rev_path), Loader=Loader) or {}
        except yaml.YAMLError as e:
            print(f"skip {rev_path}: {e}", file=sys.stderr)
            continue
        anns = [x for x in doc.get("existing_annotations") or [] if x and x.get("term")]
        contrib = {x["term"]["id"] for x in anns
                   if x.get("qualifier") == "contributes_to" and not x.get("negated")}
        index = collections.defaultdict(list)
        for x in anns:
            index[(x["term"]["id"], x.get("evidence_type"), x.get("original_reference_id"))].append(x)
        for (go, ev, ref), rec in sorted(rr.items()):
            matches = [x for x in index.get((go, ev, ref), []) if not x.get("negated")]
            if matches:
                cls, action, repl = classify(matches[0], contrib, anc)
                reason = " ".join(str((matches[0].get("review") or {}).get("reason") or "").split())
            else:
                cls, action, repl, reason = "UNREVIEWED", "", [], ""
            rows.append({
                "organism": org, "gene": gene, "uniprot": doc.get("id", ""),
                "go_id": go, "go_label": rec.get("label", ""), "evidence": ev, "reference": ref,
                "goa_qualifier": ",".join(sorted(rec["qualifiers"])),
                "rhea_ids": ",".join(sorted(rec["rhea"], key=lambda r: int(r.split(":")[1]))),
                "rhea_sole_source": "yes" if rec["sole"] else "no",
                "class": cls, "action": action, "replacement": ",".join(repl),
                "review_has_contributes_to": "yes" if go in contrib else "no",
                "reason": reason[:300],
            })

    os.makedirs(os.path.dirname(a.tsv) or ".", exist_ok=True)
    with open(a.tsv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["gene"], delimiter="\t",
                           lineterminator="\n")
        w.writeheader()
        w.writerows(r for r in rows if r["class"] != "AGREE")

    by = collections.Counter(r["class"] for r in rows)
    sole = collections.Counter((r["class"], r["rhea_sole_source"]) for r in rows)
    reviewed = [r for r in rows if r["class"] != "UNREVIEWED"]
    over = [r for r in reviewed if r["class"] not in NOT_OVERRIDE]
    per_rhea = collections.defaultdict(lambda: collections.Counter())
    genes_per_rhea = collections.defaultdict(set)
    for r in reviewed:
        for rh in r["rhea_ids"].split(","):
            per_rhea[rh][r["class"]] += 1
            if r["class"] not in NOT_OVERRIDE:
                genes_per_rhea[rh].add(f"{r['organism']}/{r['gene']}")

    # GO labels contain gene-symbol-like tokens ("fatty acyl-[ACP] hydrolase"); keep the
    # page's gene autolinker to the ORG/gene cells.
    import re
    label_tokens = sorted({t for r in rows for t in re.findall(r"\b[A-Z][A-Z0-9]+\b", r["go_label"])})
    L = ["---", "title: Rhea-derived annotations overridden by gene reviews",
         "autolink_exclude: [" + ", ".join(label_tokens) + "]", "---", "",
         "# Rhea-derived annotations overridden by gene reviews", "",
         "Generated by `projects/RHEA/rhea_overrides.py`; do not edit by hand.", "",
         f"Rhea-derived GOA rows (WITH/FROM names a RHEA id) across {len({(r['organism'], r['gene']) for r in rows})} "
         f"reviewed genes: {len(rows)} rows, {len(reviewed)} matched to a review row, "
         f"{len(over)} overridden (every class except AGREE and REFINE; a REFINE keeps the projected "
         "claim and only sharpens it).", "",
         "| Class | Rows | Rhea sole source | Combined with EC/InterPro/... |", "|---|---:|---:|---:|"]
    for c in CLASSES:
        L.append(f"| {c} | {by[c]} | {sole[(c, 'yes')]} | {sole[(c, 'no')]} |")
    L += ["", "## Lateral changes and rejections", "",
          "Rows where the review names a different activity or removes the projected one.", "",
          "| Gene | Projected term | RHEA | Class | Replacement |", "|---|---|---|---|---|"]
    for r in reviewed:
        if r["class"] in ("LATERAL", "REJECT"):
            L.append(f"| {r['organism']}/{r['gene']} | {r['go_id']} {r['go_label']} | {r['rhea_ids']} | "
                     f"{r['class']} ({r['action']}) | {r['replacement']} |")
    L += ["", "## Reactions overridden in more than one review", "",
          "A reaction whose projected term is overridden across several genes points at the mapping "
          "or at a shared UniProt practice (for example, a complex's reaction recorded on every subunit), "
          "rather than at one entry.", "",
          "| RHEA | Overridden | Accepted or refined | Classes | Genes |", "|---|---:|---:|---|---|"]
    multi = sorted(((rh, g) for rh, g in genes_per_rhea.items() if len(g) > 1),
                   key=lambda x: (-len(x[1]), x[0]))
    for rh, g in multi:
        c = per_rhea[rh]
        cls = ", ".join(f"{k} {v}" for k, v in c.most_common() if k not in NOT_OVERRIDE)
        L.append(f"| {rh} | {len(g)} | {c['AGREE'] + c['REFINE']} | {cls} | {gene_list(g)} |")
    L += ["", "## RELATION rows (projection says `enables`, review says `contributes_to`)", "",
          "`RELATION_ACCEPTED` marks reviews that record `contributes_to` but also accept the projected "
          "`enables` row.", "",
          "| Gene | GO term | RHEA | Class | Action on the projected row |", "|---|---|---|---|---|"]
    for r in reviewed:
        if r["class"].startswith("RELATION"):
            L.append(f"| {r['organism']}/{r['gene']} | {r['go_id']} {r['go_label']} | {r['rhea_ids']} | {r['class']} | {r['action']} |")
    with open(a.md, "w") as fh:
        fh.write("\n".join(L) + "\n")
    print(f"{len(rows)} rows; " + ", ".join(f"{c} {by[c]}" for c in CLASSES))


if __name__ == "__main__":
    main()
