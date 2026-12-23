"""Build the IBA-comparison and pair-matched control annotation variants.

Reads variant directories written by genesets-rs
``scripts/prepare_aigr_changeset_eval.py`` (``all``, ``iba``, ``aigr_base``,
``aigr_drop_moa``, each with a ``gene_terms.tsv`` of direct gene-term pairs) and
writes, in the same eval directory:

- ``iba_aigr``: IBA pairs minus those AIGR removes or marks over-annotated.
- ``rand_iba_NN``: all-GOA pairs sampled to IBA's pair count (5 draws).
- ``pairnull_moa_NN``: AIGR base minus as many random pairs of reviewed genes as
  the over-annotation drop removes (5 draws).

Usage::

    python build_comparison_variants.py EVAL_DIR
"""

import csv
import random
import sys
from pathlib import Path

Pair = tuple[str, str]


def read_pairs(path: Path) -> tuple[list[str], list[Pair]]:
    """Return the header and the (gene, term) rows of a gene_terms.tsv file."""
    with path.open() as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    return rows[0], [(r[0], r[1]) for r in rows[1:]]


def write_pairs(eval_dir: Path, variant: str, header: list[str], pairs: list[Pair]) -> None:
    """Write a variant directory with its gene_terms.tsv."""
    out = eval_dir / variant
    out.mkdir(exist_ok=True)
    with (out / "gene_terms.tsv").open("w") as fh:
        fh.write("\t".join(header) + "\n")
        fh.writelines(f"{g}\t{t}\n" for g, t in sorted(pairs))
    print(variant, len(pairs))


def main(eval_dir: Path) -> None:
    """Write the comparison variants into ``eval_dir``."""
    header, all_pairs = read_pairs(eval_dir / "all" / "gene_terms.tsv")
    _, iba = read_pairs(eval_dir / "iba" / "gene_terms.tsv")
    _, base = read_pairs(eval_dir / "aigr_base" / "gene_terms.tsv")
    _, moa = read_pairs(eval_dir / "aigr_drop_moa" / "gene_terms.tsv")
    base_set, all_set = set(base), set(all_pairs)
    moa_removed = base_set - set(moa)
    aigr_removed = all_set - base_set
    write_pairs(eval_dir, "iba_aigr", header, list(set(iba) - moa_removed - aigr_removed))
    for i in range(5):
        write_pairs(eval_dir, f"rand_iba_{i:02d}", header, random.Random(1000 + i).sample(all_pairs, len(set(iba))))
    reviewed = {line.strip() for line in (eval_dir / "reviewed_genes.txt").read_text().splitlines()[1:] if line.strip()}
    candidates = [p for p in base if p[0] in reviewed]
    for i in range(5):
        drop = set(random.Random(2000 + i).sample(candidates, len(moa_removed)))
        write_pairs(eval_dir, f"pairnull_moa_{i:02d}", header, [p for p in base if p not in drop])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
