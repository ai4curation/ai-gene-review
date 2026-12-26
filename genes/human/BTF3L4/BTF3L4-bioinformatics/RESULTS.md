# Is the BTF3L4 clade of PTHR10351 "rapidly diverged"?

## Question

PAINT places an IRD (Inferred from Rapid Divergence) at PANTHER node
`PTN002570413` of PTHR10351. It blocks both `GO:0005854` nascent
polypeptide-associated complex and `GO:0005829` cytosol from descending from the
family root `PTN000039173` into the clade below it, which is dominated by
subfamily `PTHR10351:SF29` (TRANSCRIPTION FACTOR BTF3 HOMOLOG 4). Human BTF3L4
(Q96K17, leaf `PTN002470207`, `PTHR10351:SF29`) sits below that node, which is why
its GOA file contains no IBA row.

An IRD asserts that the clade diverged far enough that the ancestral function
cannot be inferred by descent. This analysis asks what the sequences say about
that premise.

## Method

`analyze_nacbeta_divergence.py` reads the four NAC-beta UniProt flat files already
in this repository (human BTF3 P20290, human BTF3L4 Q96K17, yeast EGD1 Q02642,
yeast BTT1 P40314), takes the sequence and the curated `NAC-A/B` domain bounds
from each, and computes a global pairwise alignment against human BTF3
(Biopython `PairwiseAligner`, BLOSUM62, gap open -11, extend -1). It reports
percent identity over all aligned columns and over the columns inside BTF3's
NAC-A/B domain (82..147), and prints the residues that align to BTF3's
N-terminal basic cluster, the element that anchors NAC on the ribosome.

Run from the repository root with `uv run python
genes/human/BTF3L4/BTF3L4-bioinformatics/analyze_nacbeta_divergence.py` (Biopython is
already a project dependency); `results.json` is the machine-readable output.

## Results

| Protein | Length | Aligned columns | Identity vs BTF3 | Identity over NAC-A/B | Residues aligned to BTF3 68-78 |
|---|---|---|---|---|---|
| BTF3L4 (Q96K17, human) | 158 | 157 | **81.5%** (128/157) | **81.8%** (54/66) | `GTARRKKKVVH` |
| EGD1 (Q02642, yeast) | 157 | 154 | 37.7% (58/154) | 36.4% (24/66) | `RRKLNKKAGSS` |
| BTT1 (P40314, yeast) | 149 | 145 | 33.8% (49/145) | 33.3% (22/66) | `RRKINKKGNLY` |

Reference window: human BTF3 68-78 is `GTARRKKKVVH`, containing the basic cluster
`RRKKK` at 71-75.

Two observations follow.

1. **BTF3L4 is the least diverged member in the comparison, not the most.** It is
   81.5% identical to human BTF3 across essentially its whole length and 81.8%
   identical over the NAC-A/B domain. The yeast proteins EGD1 and BTT1 — which are
   themselves among the five seeds of the family-root IBD that the IRD blocks — are
   only 37.7% and 33.8% identical to BTF3. The clade the IRD prunes is therefore
   far closer to the seeded, annotated human protein than two of the seeds are to
   each other's human ortholog.

2. **The ribosome-anchoring basic cluster is retained verbatim.** The eleven
   residues of BTF3 that contain the `RRKKK` cluster align to an identical
   `GTARRKKKVVH` in BTF3L4. The script's cluster search (longest run of four or
   more consecutive K/R) finds `RRKKK` in both human proteins and none in either
   yeast protein; the aligned windows show that the yeast proteins instead carry
   the `RRK(X)nKK`-type arrangement (`RRKLNKK`, `RRKINKK`) described for yeast
   beta-NAC. So the element is conserved in BTF3L4 in its human form, and the
   yeast seeds carry the divergent version of it.

## Interpretation and limits

The sequence evidence does not support "rapid divergence" as a reason to stop the
family-root NAC and cytosol assertions at `PTN002570413`. By identity, domain
coverage and the ribosome-binding cluster, BTF3L4 is a conservative paralog of
BTF3.

This analysis is about sequence only. It does not show that BTF3L4 is in a NAC
complex in vivo — that rests on the NACA affinity-purification and
interaction-proteomics evidence reviewed in `BTF3L4-ai-review.yaml` — and it does
not test the `GO:0005829` cytosol half of the IRD, for which no BTF3L4-specific
localisation experiment was found. It also cannot exclude a regulatory or
expression-level divergence that leaves the sequence intact; the paralog could be
conserved in sequence and still not participate in NAC under normal conditions.
What it does rule out is the specific premise an IRD states.
