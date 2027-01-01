# The JAZF1–TR4 interface in the PANTHER 19.0 alignment

Source: PANTHER 19.0 TreeGrafter family alignment PTHR23057. Human canonical position 64 maps uniquely to alignment column 76 (one-based). A dash represents an alignment gap. The counts describe conservation at one position and do not identify a binding partner.

```yaml
anchor: UniProtKB:Q86VZ6
anchor_position: 64
alignment_column_one_based: 76
residues_by_subfamily:
  PTHR23057:SF0:
    '-': 1
    A: 1
    D: 2
    F: 25
    G: 1
    H: 1
    I: 2
    L: 2
    N: 1
    P: 2
    Q: 2
    T: 1
    V: 3
  PTHR23057:SF1:
    F: 2
  PTHR23057:SF2:
    F: 2
  PTHR23057:SF4:
    H: 13
    L: 1
  PTHR23057:SF5:
    '-': 1
    H: 2
    Y: 1
```

To regenerate the table, run the following with the project Python interpreter from the repository root after fetching the PANTHER 19.0 release.

```python
from collections import Counter, defaultdict

import yaml

from ai_gene_review.etl.panther_release import PantherRelease, column_of_position, embed_row


def main():
    release = PantherRelease()
    family = "PTHR23057"
    tree = release.tree(family)
    alignment = release.alignment(family)
    human = tree.an_of["PTN002507488"]
    sequence = release.sequences(family)[tree.nodes[human].long_id]
    embedding = embed_row(alignment[human], sequence)
    column = column_of_position(embedding, 64)
    assert column is not None and embedding[column] == (64, True)
    assert alignment[human][column] == "F"

    counts = defaultdict(Counter)
    for leaf, row in alignment.items():
        counts[tree.subfamily_of[leaf]][row[column]] += 1
    result = {
        "anchor": "UniProtKB:Q86VZ6",
        "anchor_position": 64,
        "alignment_column_one_based": column + 1,
        "residues_by_subfamily": {
            group: dict(sorted(count.items())) for group, count in sorted(counts.items())
        },
    }
    print(yaml.safe_dump(result, sort_keys=False), end="")


if __name__ == "__main__":
    main()
```
