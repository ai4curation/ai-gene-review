# Does PP_3569 sit with the quinate or the glucose dehydrogenases of PTHR32303:SF4?

## Why this was run

*Pseudomonas putida* KT2440 QuiA (Q88GZ6, PP_3569) is assigned the substrate quinate
(EC 1.1.5.8) only by the genome submitter: UniProt carries both the protein name and the
EC number with evidence `ECO:0000313|EMBL:AAN69170.1` on an unreviewed, PE 3 entry, and no
biochemistry, mutant phenotype or expression study on this protein has been published. At
the same time TreeGrafter propagates *glucose* dehydrogenase activity to it from PANTHER
node PTN004940506 in PTHR32303:SF4, a subfamily that mixes glucose, quinate/shikimate,
glycerol and methanol dehydrogenases. The two annotations name different substrates, and
neither is supported by evidence on the protein itself.

The question this analysis asks is narrow and answerable from sequence alone: **does
PP_3569 group with characterized quinate dehydrogenases or with characterized quinoprotein
glucose dehydrogenases?** A *reciprocal* answer — PP_3569 closest to the quinate enzymes
while its KT2440 paralogue Gcd (Q88MX4, PP_1444, whose glucose activity was measured in the
strain) is closest to the glucose enzymes — would be evidence independent of either label.

## Method

`fetch_sequences.py` pulls six UniProt sequences; `pairwise_identity.py` computes all
pairwise global (Needleman-Wunsch) alignments with Biopython's `PairwiseAligner`, BLOSUM62,
gap open −11, gap extend −1, and reports identities over the alignment length. Output is in
`pairwise_identity.out`.

```bash
uv run python fetch_sequences.py
uv run python pairwise_identity.py | tee pairwise_identity.out
```

| label | accession | status | substrate evidence |
|---|---|---|---|
| `PSEPK_quiA` | Q88GZ6 | unreviewed, PE 3 | **the subject — unassayed** |
| `PSEPK_gcd` | Q88MX4 | unreviewed, PE 3 | glucose DH activity measured in KT2440 (PMID:27287323) |
| `ACIAD_quiA` | Q59086 | **reviewed** | curated CATALYTIC ACTIVITY, quinate + a quinone = 3-dehydroquinate + quinol, EC 1.1.5.8 |
| `XANAJ_qumA` | Q9XD78 | reviewed | "probable" quinate dehydrogenase (quinone) |
| `ECOLI_gcd` | P15877 | **reviewed** | quinoprotein glucose dehydrogenase, EC 1.1.5.2 |
| `METEA_mxaF` | P16027 | reviewed | Ca/PQQ methanol DH, EC 1.1.2.7 — outgroup, different acceptor |

## Result

Percent identity, global alignment:

```
                PSEPK_quiA    PSEPK_gcd   ACIAD_quiA   XANAJ_qumA    ECOLI_gcd   METEA_mxaF
PSEPK_quiA           --            38.5         60.4         69.7         39.2         21.3
PSEPK_gcd             38.5        --            38.4         36.8         47.0         20.8
ACIAD_quiA            60.4         38.4        --            57.9         39.0         21.1
XANAJ_qumA            69.7         36.8         57.9        --            36.5         20.3
ECOLI_gcd             39.2         47.0         39.0         36.5        --            21.1
METEA_mxaF            21.3         20.8         21.1         20.3         21.1        --
```

The split is reciprocal and the margins are wide:

- **PP_3569 groups with the quinate enzymes.** 69.7% to *Xanthomonas* QumA and 60.4% to the
  reviewed *Acinetobacter baylyi* QuiA, against 39.2% to *E. coli* Gcd — a 21-point margin
  over the glucose comparator.
- **Gcd (PP_1444) groups with the glucose enzymes.** 47.0% to *E. coli* Gcd, against
  38.4% and 36.8% to the two quinate enzymes.
- **The two KT2440 paralogues are only 38.5% identical to each other**, i.e. they are not
  recent duplicates. They sit in different substrate groups within SF4, which is also the
  level (~36–39%) at which the two groups are separated from each other generally.
- The methanol dehydrogenase outgroup is at 20–21% to everything, confirming that the
  40-point spread above is within the membrane quinone-linked part of the family and is not
  an artifact of the alignment settings.

## What this does and does not establish

**Does:** it is evidence for the substrate assignment that is independent of the
submitter's label, because it is read off the sequences of enzymes whose substrates were
determined experimentally. PP_3569 is not a borderline case between the two groups; it is
inside the quinate group by a 21-point margin. It also means the TreeGrafter glucose
dehydrogenase row on this entry is propagating across the substrate boundary that this
comparison makes visible, which is why that row is marked over-annotated in the review and
raised upstream as a query.

**Does not:** sequence identity is not a substrate assay. Members of this family do change
substrate at much lower divergence than 40 points, and 60% identity to a characterized
quinate dehydrogenase does not exclude a different or broader specificity for PP_3569 —
nor does it fix the *shikimate* question, since the reviewed *A. baylyi* enzyme is a
quinate/**shikimate** dehydrogenase and either or both activities could have been retained.
The substrate remains unmeasured, and the review keeps that as a knowledge gap with the
reciprocal ΔquiA/Δgcd growth test and the purified-domain substrate panel as the
experiments that would settle it.

**Caveat on the closest hit:** the single highest identity, 69.7%, is to Q9XD78, whose own
annotation is "probable" rather than demonstrated. The anchor that carries the argument is
therefore Q59086 at 60.4%, which is a reviewed entry with a curated catalytic-activity
statement. The conclusion does not depend on Q9XD78.
