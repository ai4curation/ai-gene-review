"""Attribute curated CORE terms lost by the drop-over-annotated variant to review rows.

For every (gene set, CORE term) that ``aigr_drop_moa`` lost relative to
``aigr_base`` in the genesets-rs AIGR change-set eval, list the
``MARK_AS_OVER_ANNOTATED`` rows of the member genes whose term is the lost term
or one of its descendants. Those rows are what removed the hit.

Usage::

    python moa_core_loss_attribution.py EVAL_DIR > results/moa_core_loss_attribution.tsv

``EVAL_DIR`` is the eval directory written by genesets-rs
``scripts/prepare_aigr_changeset_eval.py`` and scored by
``scripts/run_aigr_changeset_eval.py``: it must hold ``closure.tsv``,
``terms.tsv``, ``goa_changeset_human.tsv`` and
``report/curated_core_term_changes.tsv``.
"""

import csv
import sys
from collections import defaultdict
from pathlib import Path

ACTION_COLUMN = 10  # 0-based column of the review action in the change-set TSV


def main(eval_dir: Path) -> None:
    """Print one TSV row per lost (gene set, CORE term) with the rows that caused it."""
    ancestors: dict[str, set[str]] = defaultdict(set)
    with open(eval_dir / "closure.tsv") as fh:
        for child, ancestor in csv.reader(fh, delimiter="\t"):
            ancestors[child].add(ancestor)
    labels: dict[str, str] = {}
    with open(eval_dir / "terms.tsv") as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if row and row[0].startswith("GO:"):
                labels[row[0]] = row[1]
    moa: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    with open(eval_dir / "goa_changeset_human.tsv") as fh:
        for row in csv.reader(fh, delimiter="\t"):
            if len(row) > ACTION_COLUMN and row[ACTION_COLUMN] == "MARK_AS_OVER_ANNOTATED":
                moa[row[1]].append((row[2], row[3], row[5]))
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    out.writerow(["gene_set", "term_id", "term_label", "over_annotated_rows"])
    with open(eval_dir / "report" / "curated_core_term_changes.tsv") as fh:
        for row in csv.DictReader(fh, delimiter="\t"):
            if row["variant"] != "aigr_drop_moa" or row["change"] != "lost":
                continue
            term = row["term_id"]
            causes = set()
            for gene in row["genes_losing_term"].split(","):
                for term_id, term_label, evidence in moa.get(gene, []):
                    if term_id == term or term in ancestors.get(term_id, ()):
                        causes.add(f"{gene}:{term_label}[{evidence}]")
            out.writerow([row["gene_set"], term, labels.get(term, ""), "; ".join(sorted(causes))])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
