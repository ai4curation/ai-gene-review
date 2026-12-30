# PTHR24070: C-terminal prenylation signals across the family

`prenylation_scan.py` reads the PANTHER 19.0 tree and member sequences of PTHR24070 from
the local release database and reports, for each of the five branches below the family
root, how many leaves carry a C-terminal lipid-anchor signal. The raw output is
`prenylation_scan.out`. Nothing is fetched over the network and no number here is written
by hand: every figure below is copied from that output.

Invocation for the committed run, from the repository root:

```
python interpro/panther/PTHR24070/PTHR24070-bioinformatics/prenylation_scan.py \
    --db .cache/panther_release/PANTHER19.0.sqlite
```

`--db` is only needed when the release cache is not under the working directory; with the
cache in place the script resolves it the way the rest of the repository does.

## What the scan asks, and what it cannot answer

Ras-superfamily GTPases reach a membrane through a C-terminal lipid anchor: a CaaX box
that is farnesylated or geranylgeranylated, or a CC/CXC pair that is doubly
geranylgeranylated. The question here is only whether such an anchor is plausible for a
given member, because that is what the family review's argument turns on. The scan does
**not** say which lipid is attached, which enzyme attaches it, or which membrane the
protein ends up at — a CaaX box is equally compatible with the plasma membrane, the ER
and the lysosome, and in this family RHEB carries one and works on the lysosome.

The test is permissive by design. PANTHER members include fragments and gene predictions
whose C-terminus may be wrong, so a missing signal is weak evidence about any one
protein; the scan is informative in aggregate and across branches, not per leaf. A
`C-near-terminus` hit means a cysteine within the last five residues that does not fit
the CaaX, CC or CXC patterns, which is suggestive and not a motif.

Four well-characterised members are checked first as a positive control. If the test
cannot find the anchors of HRAS, KRAS, NRAS and RHEB, its negatives mean nothing, so the
script exits non-zero and refuses to report counts. The committed run passed: HRAS ends
CVLS, NRAS CVVM, RHEB CSVM, and KRAS CIIM — the 4A tail, which is why the control accepts
either CIIM or CVIM rather than assuming the 4B form.

## Findings

Family-wide, **672 of 861 leaves (78 per cent)** carry a signal: 568 CaaX, 4 CC, 3 CXC and
97 cysteines near the terminus, with 189 showing none.

By branch below the root `PTN000631348`:

| branch | leaves | with a signal | PAINT seeds at the root |
|---|---|---|---|
| `PTN001529822` | 96 | 71 (74 per cent) | yes |
| `PTN008393309` | 161 | 124 (77 per cent) | yes |
| `PTN009079585` | 13 | 10 (77 per cent) | none |
| `PTN004661761` | 12 | 10 (83 per cent) | none |
| `PTN001177705` | 579 | 457 (79 per cent) | yes |

The two branches that carry no PAINT seed in any of the root's three assertions are not
distinguishable from the three that do: 77 and 83 per cent against 74 to 79 per cent. The
hypothesis that those branches inherit the root's plasma-membrane assertion while lacking
any structural basis for membrane attachment is therefore not supported, and the family
review records it as dropped.

One detail is worth noting for anyone re-running this. The sequence blob holds 862
records while the tree holds 861 leaves; the scan reports per-branch counts from the tree
and so covers 861, and the extra sequence is not placed in any branch.
