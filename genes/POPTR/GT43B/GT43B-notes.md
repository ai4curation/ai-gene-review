# PtrGT43B (B9IJ10) — curation notes

## Why this gene was picked up

It came out of the first poplar run of the whole-proteome module check as a
single-gene curation lead with no review, in the xylan biosynthesis modules. The
record is an unreviewed TrEMBL entry whose only function annotation is an animal
activity mapped from a shared family signature, even though the poplar protein itself
has been assayed.

## What the protein is

One of seven poplar GT43 glycosyltransferases, five of which are wood-expressed and
Golgi-localized
[source: PMID:21596688 "five of which, namely PtrGT43A, PtrGT43B, PtrGT43C, PtrGT43D, and PtrGT43E, were shown to be highly expressed in the developing wood and their encoded proteins were localized in the Golgi"].
Cross-complementation places it in the IRX9 group
[source: PMID:21596688 "overexpression of PtrGT43A/B/E but not PtrGT43C/D was able to rescue the xylan defects conferred by the Arabidopsis irx9 mutant"],
and knockdown in hybrid poplar gives the wall phenotype
[source: PMID:21596688 "RNAi down-regulation of GT43B in the hybrid poplar (Populus alba x tremula) leading to reductions in wall thickness and xylan content in wood"].
The activity needs both groups together
[source: PMID:22476457 "microsomes from transgenic tobacco BY2 cells coexpressing PtrGT43B and PtrGT43C exhibited a high XylT activity capable of generating beta-(1,4)-linked xylooligosaccharides, whereas little XylT activity was detected in microsomes with expression of PtrGT43B or PtrGT43C alone"],
which is why the new activity row carries `contributes_to` rather than `enables`
[source: PMID:22476457 "These findings indicate that poplar GT43 members are XylTs that act cooperatively in catalyzing the successive transfer of xylosyl residues during xylan backbone biosynthesis"].

## The InterPro2GO problem

`GO:0015018` galactosylgalactosylxylosylprotein 3-beta-glucuronosyltransferase
activity is the reaction of the animal B3GAT enzymes on the proteoglycan linker
(EC 2.4.1.135). Checks run for this review:

- Every experimental annotation to `GO:0015018` in GOA (15 rows, IDA/IMP/EXP) is on an
  animal B3GAT protein, in human, mouse, rat, fly or nematode. None is on a plant
  protein.
- The mapping from IPR005027 currently reaches about 3,260 green-plant proteins,
  including every characterized xylan xylosyltransferase of Arabidopsis, rice and
  poplar.
- UniProt gives the characterized plant members EC 2.4.2.24, a
  xylosyltransferase, and the animal ones EC 2.4.1.135.

So the row is removed, with an InterPro2GO defect at PROBABLE confidence and
`requested_change: CHECK`, suggesting a mapping to the shared activity or a taxon
restriction. The confidence is not CONFIRMED because no one has assayed poplar GT43B
for glucuronosyltransferase activity and found none; the argument is the empty
experimental record outside animals plus the assayed xylosyltransferase activity.

## Other decisions

- `GO:0016020` membrane is TOO_GENERAL once Golgi membrane is asserted; the row's own
  evidence, a signature shared with animal Golgi enzymes, cannot say which membrane,
  so it is not a MODIFY.
- `GO:0045492` xylan biosynthetic process (ARBA) is ACCEPTed at that grade. Wood xylan
  is glucuronoxylan and `GO:0010417` would be more precise, but that term is a
  descendant of one the gene already carries, and this row's own evidence (a family
  association rule) does not establish the glucuronic acid substitution. It is left as
  a suggested question instead.
- Two NEW rows are added: `GO:0047517` with `contributes_to` (IDA) and `GO:0009834`
  plant-type secondary cell wall biogenesis (IMP). Comparator checks were run for
  both against Arabidopsis IRX9 (Q9ZQC6), IRX14 (Q8L707) and IRX9H (Q9SXC4), which
  carry `GO:0047517` by EXP or IMP and `GO:0009834` by IBA and IMP.

## Process notes

- `just deep-research POPTR GT43B --provider falcon` failed with a 403 from the
  Edison/FutureHouse endpoint; no report file was written, so there is no provider
  deep-research file for this gene.
- Both cited papers are abstract-only in the cache, which is enough for the claims
  quoted here; the subunit-level question (which protein carries the chemistry) is
  recorded as a knowledge gap rather than guessed at.
- The related poplar review in this repository is `genes/POPTR/POPTR_001G068100`
  (IRX10), a different family acting on the same polymer.
