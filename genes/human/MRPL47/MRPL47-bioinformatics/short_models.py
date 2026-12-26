"""Compare short PANTHER 19.0 plant gene models with full-length land-plant sequences."""

from pathlib import Path
from Bio.Align import PairwiseAligner
from ai_gene_review.etl.panther_release import DEFAULT_DB, PantherRelease

release = PantherRelease(Path(__file__).resolve().parents[4] / DEFAULT_DB)
sequences = {
    k.rsplit("UniProtKB=", 1)[-1]: s for k, s in release.sequences("PTHR21183").items()
}
aligner = PairwiseAligner(
    mode="local",
    match_score=2,
    mismatch_score=-1,
    open_gap_score=-6,
    extend_gap_score=-1,
)
for query, target in (
    ("D8T4P5", "D8SJY0"),
    ("D8T4P5", "Q94JQ7"),
    ("D8SJY0", "Q94JQ7"),
    ("A0A2K1JI40", "A9SCI5"),
    ("A0A2K1JI40", "Q94JQ7"),
):
    a = aligner.align(sequences[target], sequences[query])[0]
    paired = [(i, j) for i, j in a.indices.T if i >= 0 and j >= 0]
    print(
        query,
        len(sequences[query]),
        target,
        len(sequences[target]),
        "target span",
        f"{paired[0][0] + 1}-{paired[-1][0] + 1}",
        "paired",
        len(paired),
        "identical",
        sum(sequences[target][i] == sequences[query][j] for i, j in paired),
        sep="\t",
    )
