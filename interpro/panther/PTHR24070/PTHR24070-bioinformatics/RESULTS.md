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

Two figures are reported throughout, and they should not be conflated. A **signal** is any
cysteine in the last five residues; a **motif** is one that fits CaaX, CC or CXC. The
difference between them is the `C-near-terminus` count, which is suggestive and not a
prenylation motif.

Family-wide, **672 of 861 leaves (78 per cent)** carry a signal and **575 (67 per cent)** a
motif: 568 CaaX, 4 CC, 3 CXC and 97 cysteines near the terminus, with 189 showing none.

By branch below the root `PTN000631348`:

| branch | leaves | with a signal | motif only | PAINT seeds at the root |
|---|---|---|---|---|
| `PTN001529822` | 96 | 71 (74 per cent) | 59 (61 per cent) | yes |
| `PTN008393309` | 161 | 124 (77 per cent) | 113 (70 per cent) | yes |
| `PTN009079585` | 13 | 10 (77 per cent) | 8 (62 per cent) | none |
| `PTN004661761` | 12 | 10 (83 per cent) | 6 (50 per cent) | none |
| `PTN001177705` | 579 | 457 (79 per cent) | 389 (67 per cent) | yes |

On signal the two branches that carry no PAINT seed in any of the root's three assertions
are not distinguishable from the three that do: 77 and 83 per cent against 74 to 79 per
cent. On motifs alone the ranking changes, and the change is worth stating plainly: the
12-leaf branch `PTN004661761` falls to 6 of 12, the lowest of the five rather than the
highest, because 4 of its 10 signals are bare cysteines. That branch is 3 CaaX, 3 CXC and
4 cysteines near the terminus.

The hypothesis the family review tested was that these two branches inherit the root's
plasma-membrane assertion while lacking any structural basis for membrane attachment. The
scan does not support it, but the reason is a limit of the scan rather than a clean
negative: 6 of 12 against 61 to 70 per cent is a difference of a few proteins at n=12, and
since a missing tail motif is weak evidence for any one member, the scan cannot resolve a
branch that small either way. What it can say is that the 13-leaf branch is
indistinguishable from the seeded ones on both measures, and that neither small branch
shows the wholesale absence of anchors the hypothesis predicted. The review records the
hypothesis as dropped on that basis and not on a demonstrated equivalence.

One detail is worth noting for anyone re-running this. The sequence blob holds 862
records while the tree holds 861 leaves; the scan reports per-branch counts from the tree
and so covers 861, and the extra sequence is not placed in any branch.
