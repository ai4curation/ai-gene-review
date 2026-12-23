"""Measure whether relabelling entailed cytoplasm rows would be a deterministic rule.

The cytoplasm policy (``projects/CYTOPLASM.md``) makes a eukaryotic ``GO:0005737``
row ``TOO_GENERAL`` when the review asserts a location GO places under cytoplasm.
A bulk sweep applying that rule to merged reviews is only safe if the rule is a
strict logical consequence of the review's own assertions and leaves nothing to
judgement. This script measures, for the eukaryotic ``ACCEPT`` rows and the
``MODIFY`` rows on propagated evidence, how many would be relabelled and where the
rule stops being mechanical:

* entailed by the term but not the qualifier (``located_in`` cytosol does not entail
  ``is_active_in`` cytoplasm);
* entailed only through a core-function location;
* entailed only through an organelle or structure, never cytosol, where a curator's
  "cytoplasm" most likely meant a second, cytosolic pool;
* an isoform distinction argued in the row's summary or reason with no ``isoform:``
  field, which the rule cannot see.

It also counts the narrowest strict subset: ``ACCEPT`` rows with a ``located_in``
qualifier, no isoform in field or prose, entailed by an annotation row on cytosol or
a part of it. Even there a relabel changes only the action, not the reviewer's prose.

Run from the repository root:
    uv run python projects/CYTOPLASM/scripts/sweep_determinism.py
"""

from __future__ import annotations

import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict

from ai_gene_review.validation import cytoplasm_policy as cp
from ai_gene_review.validation.action_consistency import go_ancestors

CYTOSOL = "GO:0005829"
CATEGORIES = {"EUK_ACCEPT": "ACCEPT", "EUK_MODIFY_PROPAGATED": "MODIFY, propagated"}
ISOFORM_RE = re.compile(r"\bisoform", re.I)

ROWS = [
    ("covered", "Covered by a term under cytoplasm, qualifier ignored"),
    ("entailed", "Entailed, qualifier included"),
    ("weaker_only", "Covered only with a weaker qualifier"),
    ("core_only", "Entailed only through a core-function location"),
    ("organelle_only", "Entailed only through an organelle or structure, not cytosol"),
    ("isoform_prose", "Isoform argued in prose, no `isoform:` field"),
    ("strict", "Narrowest strict subset (see docstring)"),
]


def _prose(annotation: Dict[str, Any]) -> str:
    review = annotation.get("review") or {}
    return f"{review.get('summary') or ''} {review.get('reason') or ''}"


def main() -> None:
    """Print the measurement as a Markdown table."""
    ancestors = go_ancestors().load()
    under_cytosol = lambda t: t == CYTOSOL or CYTOSOL in ancestors(t)  # noqa: E731
    counts: Counter = Counter()
    reviews = 0
    for path in sorted(Path("genes").glob("*/*/*-ai-review.yaml")):
        if cp.CYTOPLASM not in path.read_text(errors="replace"):
            continue
        if cp.domain_for_review(path) != cp.EUKARYOTA:
            continue
        reviews += 1
        data = cp._load_yaml(path)
        rows = cp._annotations(data)
        no_core = {**data, "core_functions": []}
        for finding in cp.find_cytoplasm_findings(data, cp.EUKARYOTA, ancestors):
            label = CATEGORIES.get(finding.category)
            if label is None:
                continue
            index = int(finding.path.split("[")[1].split("]")[0])
            annotation = rows[index]
            isoform = annotation.get("isoform")
            qualifier = finding.qualifier or None
            if finding.entailing or finding.weaker:
                counts[(label, "covered")] += 1
            if not finding.entailing:
                if finding.weaker:
                    counts[(label, "weaker_only")] += 1
                continue
            counts[(label, "entailed")] += 1
            from_rows = cp.entailing_terms(
                no_core, index, ancestors, isoform, qualifier
            )
            if not from_rows:
                counts[(label, "core_only")] += 1
            if not any(under_cytosol(t) for t in finding.entailing):
                counts[(label, "organelle_only")] += 1
            iso_prose = bool(ISOFORM_RE.search(_prose(annotation)))
            if not isoform and iso_prose:
                counts[(label, "isoform_prose")] += 1
            if (
                label == "ACCEPT"
                and (qualifier or "located_in") == "located_in"
                and not isoform
                and not iso_prose
                and any(under_cytosol(t) for t in from_rows)
            ):
                counts[(label, "strict")] += 1
    labels = list(CATEGORIES.values())
    print(f"Eukaryotic reviews with a cytoplasm mention: {reviews}\n")
    print("| Rows | " + " | ".join(labels) + " |")
    print("|---|" + "---:|" * len(labels))
    for key, text in ROWS:
        cells = [
            "" if key == "strict" and label != "ACCEPT" else f"{counts[(label, key)]:,}"
            for label in labels
        ]
        print(f"| {text} | " + " | ".join(cells) + " |")


if __name__ == "__main__":
    main()
