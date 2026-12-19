"""List the gene reviews in this repository that use the ligand-named receptor terms.

Usage (from the repository root):
  python projects/RECEPTOR_KINASE_INHERITANCE/scripts/scan_reviews.py \
      projects/RECEPTOR_KINASE_INHERITANCE/data/ligand_named_terms.txt

For each review mentioning one of the terms, prints the rows on those terms (or
MODIFYed to one), their actions, the review's core functions on them, and whether
the review keeps any separate generic kinase term.
"""
import collections
import glob
import sys

import yaml

terms = {line.split(" ! ")[0] for line in open(sys.argv[1]) if line.strip()}
KINASE = {"GO:0004714", "GO:0004713", "GO:0004672", "GO:0004675", "GO:0004674", "GO:0016301", "GO:0019199"}
KEPT = {"ACCEPT", "KEEP_AS_NON_CORE", "NEW"}
for path in sorted(glob.glob("genes/*/*/*-ai-review.yaml")):
    text = open(path).read()
    if not any(t in text for t in terms):
        continue
    doc = yaml.safe_load(text)
    actions, kinase_kept, folded = collections.Counter(), set(), set()
    for row in doc.get("existing_annotations") or []:
        tid = row["term"]["id"]
        review = row.get("review") or {}
        act = review.get("action")
        repl = [r.get("id") for r in review.get("proposed_replacement_terms") or []]
        if tid in terms or set(repl) & terms:
            actions[f"{tid} {act}" + (f"->{','.join(repl)}" if repl else "")] += 1
        if tid in KINASE and not row.get("negated"):
            if act in KEPT:
                kinase_kept.add(tid)
            elif act == "MODIFY":
                kinase_kept |= set(repl) & KINASE
                if set(repl) & terms:
                    folded.add(tid)
    core = [c["molecular_function"]["id"] for c in doc.get("core_functions") or [] if (c.get("molecular_function") or {}).get("id") in terms | KINASE]
    print(f"{path}\tcore={core}\tkinase_kept={sorted(kinase_kept)}\tkinase_rows_modified_into_ligand_term={sorted(folded)}\t{dict(actions)}")
