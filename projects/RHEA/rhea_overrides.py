"""Where gene reviews depart from Rhea-derived GO annotations.

A GOA row is Rhea-derived when its WITH/FROM column names a RHEA reaction. That covers the
direct rhea2go projection (GO_REF:0000116) and the combined-automated rows (GO_REF:0000120)
that merge Rhea with EC, InterPro and other sources. It is keyed on WITH/FROM rather than on
evidence code or GO_REF, so it keeps working if Rhea-derived rows change evidence code.

Each Rhea-derived row is matched to its review row on (GO term, evidence code, reference,
qualifier) and classified by the review's action on that row. The row's own action is
tested first; a `contributes_to` row elsewhere for the same term only changes the class of
rows the review kept.

Overrides (the review departs from the projection):
  REJECT     REMOVE or MARK_AS_OVER_ANNOTATED
  RELATION   MODIFY whose only replacement is the same term (a relation-only correction,
             normally paired with a NEW contributes_to row), or a review row for the same
             term, evidence and reference whose qualifier differs from GOA's
  GENERALIZE MODIFY to an ancestor (the projection was too specific)
  LATERAL    MODIFY to a term in neither lineage (the projection named another activity)
  GENERAL    TOO_GENERAL

Kept:
  AGREE      ACCEPT or KEEP_AS_NON_CORE, where either the row itself is contributes_to or no
             contributes_to row exists for the term
  REFINE     MODIFY to a descendant (the projection is true but general)
  BOTH_RELATIONS
             ACCEPT or KEEP_AS_NON_CORE, while another row for the same term (from GOA or
             a NEW row in the review, any evidence or reference) has contributes_to. The
             review kept the projected `enables` without adjudicating between the two
             relations, so these need a look.

No verdict:
  UNDECIDED  UNDECIDED
  PENDING    PENDING or no action (an unreviewed seeded stub)
  UNMATCHED  no review row matches the GOA row

The lineage split uses GO's is_a/part_of closure through OAK (`sqlite:obo:go`). The script
checks a known is_a pair before classifying and exits non-zero if the closure is missing or
broken, rather than writing a degraded report.

Usage: python projects/RHEA/rhea_overrides.py [--genes genes] [--tsv OUT.tsv] [--md OUT.md]
"""
import argparse
import collections
import csv
import glob
import os
import re
import sys

import yaml

try:
    Loader = yaml.CSafeLoader
except AttributeError:  # pragma: no cover
    Loader = yaml.SafeLoader

AGREE_ACTIONS = {"ACCEPT", "KEEP_AS_NON_CORE"}
REJECT_ACTIONS = {"REMOVE", "MARK_AS_OVER_ANNOTATED"}
OVERRIDE = ["REJECT", "RELATION", "GENERALIZE", "LATERAL", "GENERAL"]
KEPT = ["AGREE", "REFINE", "BOTH_RELATIONS"]
NO_VERDICT = ["UNDECIDED", "PENDING", "UNMATCHED"]
CLASSES = OVERRIDE + KEPT + NO_VERDICT
# A known is_a pair: DNA-directed DNA polymerase activity is_a DNA polymerase activity.
SENTINEL = ("GO:0003887", "GO:0034061")
REASON_MAX = 300


class Closure:
    """is_a/part_of ancestors (reflexive) from OAK's GO SQLite adapter."""

    def __init__(self, handle):
        from oaklib import get_adapter
        from oaklib.datamodels.vocabulary import IS_A, PART_OF

        self.adapter = get_adapter(handle)
        self.preds = [IS_A, PART_OF]
        self.cache = {}
        child, parent = SENTINEL
        if parent not in self(child) or len(self(child)) < 3:
            sys.exit(f"GO closure from {handle} fails the {child} is_a {parent} check; "
                     "refusing to write a degraded report")

    def __call__(self, term):
        if term not in self.cache:
            self.cache[term] = set(self.adapter.ancestors(term, predicates=self.preds)) | {term}
        return self.cache[term]

    def version(self):
        from sqlalchemy import text

        q = text("select value from statements where predicate='owl:versionInfo' "
                 "and subject like 'obo:go%' limit 1")
        row = self.adapter.session.execute(q).fetchone()
        return row[0] if row else "unknown"


def rhea_rows(goa_path):
    """Rhea-derived GOA rows, keyed by (go, evidence, reference, qualifier)."""
    out = collections.defaultdict(lambda: {"rhea": set(), "sole": True, "n": 0})
    with open(goa_path, newline="") as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) < 11 or row[0] == "GENE PRODUCT DB":
                continue
            withfrom = [w for part in row[10].split("|") for w in part.split(",") if w]
            rhea = {w for w in withfrom if w.startswith("RHEA:")}
            if not rhea or row[3].startswith("NOT"):
                continue
            rec = out[(row[4], row[8], row[9], row[3])]
            rec["rhea"] |= rhea
            rec["label"] = row[5]
            rec["n"] += 1
            if len(rhea) != len(withfrom):
                rec["sole"] = False
    return out


def lineage(term, repl, anc):
    kinds = set()
    for r in repl:
        kinds.add("REFINE" if term in anc(r) else "GENERALIZE" if r in anc(term) else "LATERAL")
    for k in ("LATERAL", "GENERALIZE", "REFINE"):
        if k in kinds:
            return k
    return "LATERAL"


def classify(ann, contrib_terms, anc):
    review = ann.get("review") or {}
    action = review.get("action") or "PENDING"
    term = ann["term"]["id"]
    repl = [t.get("id") for t in review.get("proposed_replacement_terms") or [] if t and t.get("id")]
    if action in REJECT_ACTIONS:
        return "REJECT", action, repl
    if action == "TOO_GENERAL":
        return "GENERAL", action, repl
    if action == "MODIFY":
        if repl and set(repl) == {term}:
            return "RELATION", action, repl
        return (lineage(term, repl, anc) if repl else "LATERAL"), action, repl
    if action in AGREE_ACTIONS:
        # A kept contributes_to row already has the subunit relation; only a kept
        # enables (or unqualified) row beside a contributes_to row is BOTH_RELATIONS.
        both = term in contrib_terms and ann.get("qualifier") != "contributes_to"
        return ("BOTH_RELATIONS" if both else "AGREE"), action, repl
    if action == "UNDECIDED":
        return "UNDECIDED", action, repl
    return "PENDING", action, repl


def gene_list(genes, limit=12):
    g = sorted(genes)
    return ", ".join(g[:limit]) + (f", ... (+{len(g) - limit})" if len(g) > limit else "")


def short(text):
    text = " ".join(str(text or "").split())
    return text if len(text) <= REASON_MAX else text[:REASON_MAX].rstrip() + "..."


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--genes", default="genes")
    ap.add_argument("--tsv", default="projects/RHEA/overrides/rhea_overrides.tsv")
    ap.add_argument("--md", default="projects/RHEA/overrides/RHEA-OVERRIDES-SUMMARY.md")
    ap.add_argument("--go", default="sqlite:obo:go", help="OAK handle for GO")
    a = ap.parse_args()
    anc = Closure(a.go)

    rows, collisions = [], 0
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
            with open(rev_path) as fh:
                doc = yaml.load(fh, Loader=Loader) or {}
        except yaml.YAMLError as e:
            print(f"skip {rev_path}: {e}", file=sys.stderr)
            continue
        anns = [x for x in doc.get("existing_annotations") or [] if x and x.get("term")]
        contrib = collections.defaultdict(set)
        for x in anns:
            if x.get("qualifier") == "contributes_to" and not x.get("negated"):
                src = "review" if (x.get("review") or {}).get("action") == "NEW" else "GOA"
                contrib[x["term"]["id"]].add(src)
        index = collections.defaultdict(list)
        loose = collections.defaultdict(list)
        for x in anns:
            if not x.get("negated"):
                k = (x["term"]["id"], x.get("evidence_type"), x.get("original_reference_id"))
                index[k + (x.get("qualifier"),)].append(x)
                loose[k].append(x)
        for (go, ev, ref, qual), rec in sorted(rr.items()):
            matches = (index.get((go, ev, ref, qual)) or index.get((go, ev, ref, None))
                       or loose.get((go, ev, ref)) or [])
            if len(matches) > 1:
                collisions += 1
            if matches:
                cls, action, repl = classify(matches[0], contrib, anc)
                if matches[0].get("qualifier") not in (None, qual) and cls in KEPT:
                    # The review row carries a different relation than GOA's row (edited in
                    # place, or GOA has since changed): the review does not keep `enables`.
                    cls = "RELATION"
                reason = short((matches[0].get("review") or {}).get("reason"))
            else:
                cls, action, repl, reason = "UNMATCHED", "", [], ""
            rows.append({
                "organism": org, "gene": gene, "uniprot": doc.get("id", ""),
                "go_id": go, "go_label": rec.get("label", ""), "evidence": ev, "reference": ref,
                "goa_qualifier": qual,
                "rhea_ids": ",".join(sorted(rec["rhea"], key=lambda r: int(r.split(":")[1]))),
                "rhea_sole_source": "yes" if rec["sole"] else "no",
                "class": cls, "action": action, "replacement": ",".join(repl),
                "contributes_to_for_term": ",".join(sorted(contrib.get(go, ()))) or "no",
                "reason": reason,
            })
    if collisions:
        print(f"{collisions} GOA rows matched more than one review row; classified the first",
              file=sys.stderr)

    os.makedirs(os.path.dirname(a.tsv) or ".", exist_ok=True)
    with open(a.tsv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["gene"], delimiter="\t",
                           lineterminator="\n")
        w.writeheader()
        w.writerows(r for r in rows if r["class"] != "AGREE")

    write_summary(a.md, rows, anc.version())
    by = collections.Counter(r["class"] for r in rows)
    print(f"{len(rows)} rows; " + ", ".join(f"{c} {by[c]}" for c in CLASSES))


def write_summary(path, rows, go_version):
    by = collections.Counter(r["class"] for r in rows)
    sole = collections.Counter((r["class"], r["rhea_sole_source"]) for r in rows)
    n_over = sum(by[c] for c in OVERRIDE)
    n_kept = sum(by[c] for c in KEPT)
    per_rhea = collections.defaultdict(collections.Counter)
    genes_per_rhea = collections.defaultdict(set)
    for r in rows:
        for rh in r["rhea_ids"].split(","):
            per_rhea[rh][r["class"]] += 1
            if r["class"] in OVERRIDE:
                genes_per_rhea[rh].add(f"{r['organism']}/{r['gene']}")

    # GO labels contain gene-symbol-like tokens ("fatty acyl-[ACP] hydrolase"); keep the
    # page's gene autolinker to the ORG/gene cells.
    label_tokens = sorted({t for r in rows for t in re.findall(r"\b[A-Z][A-Z0-9]+\b", r["go_label"])})
    L = ["---", "title: Rhea-derived annotations overridden by gene reviews",
         "autolink_exclude: [" + ", ".join(label_tokens) + "]", "---", "",
         "# Rhea-derived annotations overridden by gene reviews", "",
         "Generated by `projects/RHEA/rhea_overrides.py`; do not edit by hand. "
         f"GO closure: release {go_version}.", "",
         f"Rhea-derived GOA rows (WITH/FROM names a RHEA id) across "
         f"{len({(r['organism'], r['gene']) for r in rows})} reviewed genes: {len(rows)} rows. "
         f"Reviews override {n_over}, keep {n_kept} ({by['BOTH_RELATIONS']} of them while GOA or "
         f"the review also has `contributes_to` for the term), and leave {by['UNDECIDED']} "
         f"undecided; {by['PENDING']} are unreviewed stubs and {by['UNMATCHED']} have no "
         "matching review row.", "",
         "| Group | Class | Rows | Rhea sole source | Combined with EC/InterPro/... |",
         "|---|---|---:|---:|---:|"]
    for group, classes in (("override", OVERRIDE), ("kept", KEPT), ("no verdict", NO_VERDICT)):
        for c in classes:
            L.append(f"| {group} | {c} | {by[c]} | {sole[(c, 'yes')]} | {sole[(c, 'no')]} |")

    L += ["", "## Lateral changes and rejections", "",
          "Rows where the review names a different activity or removes the projected one. "
          "The last column says whether GOA or the review has a `contributes_to` row for the term.", "",
          "| Gene | Projected term | RHEA | Class | Replacement | contributes_to |",
          "|---|---|---|---|---|---|"]
    for r in rows:
        if r["class"] in ("LATERAL", "REJECT"):
            L.append(f"| {r['organism']}/{r['gene']} | {r['go_id']} {r['go_label']} | {r['rhea_ids']} | "
                     f"{r['class']} ({r['action']}) | {r['replacement']} | {r['contributes_to_for_term']} |")

    L += ["", "## Reactions overridden in more than one review", "",
          "A reaction whose projected term is overridden across several genes points at the mapping "
          "or at a shared UniProt practice (for example, a complex's reaction recorded on every subunit), "
          "rather than at one entry.", "",
          "| RHEA | Overridden | Kept | Override classes | Genes |", "|---|---:|---:|---|---|"]
    multi = sorted(((rh, g) for rh, g in genes_per_rhea.items() if len(g) > 1),
                   key=lambda x: (-len(x[1]), x[0]))
    for rh, g in multi:
        c = per_rhea[rh]
        cls = ", ".join(f"{k} {v}" for k, v in c.most_common() if k in OVERRIDE)
        L.append(f"| {rh} | {len(g)} | {sum(c[k] for k in KEPT)} | {cls} | {gene_list(g)} |")

    L += ["", "## Two relations for one term", "",
          "`RELATION`: the review corrected the projected `enables` row to `contributes_to`. "
          "`BOTH_RELATIONS`: the review kept the projected `enables` row while another row for the "
          "same term (any evidence or reference) has `contributes_to`; the source column says "
          "whether that row is GOA's or a NEW row in the review. These need adjudicating.", "",
          "| Gene | GO term | RHEA | Class | Action on the projected row | contributes_to from |",
          "|---|---|---|---|---|---|"]
    for r in rows:
        if r["class"] in ("RELATION", "BOTH_RELATIONS"):
            L.append(f"| {r['organism']}/{r['gene']} | {r['go_id']} {r['go_label']} | {r['rhea_ids']} | "
                     f"{r['class']} | {r['action']} | {r['contributes_to_for_term']} |")
    with open(path, "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
