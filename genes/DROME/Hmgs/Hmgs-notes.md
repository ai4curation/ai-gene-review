# Review notes: *Drosophila melanogaster* Hmgs (CG4311, UniProtKB:A4UZK1)

## Which accession, and a duplicate-entry problem

FlyBase gene `Hmgs` (FBgn0010611, CG4311) encodes the single *Drosophila*
hydroxymethylglutaryl-CoA synthase. There is no reviewed Swiss-Prot entry; UniProt holds
**two** unreviewed entries whose sequences are byte-identical (checked by md5 of the
FASTA bodies), both 465 aa, both classified PTHR43323:SF2:

| accession | integrated | PE | reference proteome | FlyBase xref | GO rows (QuickGO) |
|---|---|---|---|---|---|
| A4UZK1 | 10-JUN-2026 | 1 (protein level) | UP000000803 | absent | the 10 rows reviewed here, including all FlyBase curation |
| Q7K4Q9 | 03-OCT-2006 | 2 (transcript level) | absent | FBgn0010611 | 6 rows: PANTHER IBA for GO:0004421 and GO:0006084 plus four InterPro2GO IEAs |

`just fetch-gene DROME Hmgs` resolves to **A4UZK1**, which is the reference-proteome entry
and carries every curated row, so that is the review's `id`. The consequence to be aware
of is that the gene's annotation set is split: the PAINT IBA rows for this family sit on
Q7K4Q9 and so are **not** among the rows reviewed below, even though they are rows on this
gene. Their content is identical to the IEA rows that are reviewed (GO:0004421 and
GO:0006084 from the family root PTN000222418, the same node assessed SOUND in the
PTHR43323 family review and accepted on *C. elegans* hmgs-1 in this batch), so no judgement
is lost; the split is recorded as a UniProt source defect. A second consequence: because
A4UZK1 has no FlyBase cross-reference, `just mod-description-deep-research DROME Hmgs`
skips the gene ("no FlyBase or AGR cross-reference in UniProt entry"), so there is no
FlyBase curated gene description for this review.

Note also that all six annotated transcripts (RefSeq NP_524711.1, NP_725567.1-NP_725570.1,
NP_001286488.1) encode the same 465-residue protein, so there is no isoform question here.

## Catalytic identity

The protein has the full HMG-CoA synthase apparatus: Pfam PF01154 N-terminal domain at
5-178 and PF08540 C-terminal domain at 180-456, the catalytic cysteine as
`ACT_SITE 121 Acyl-thioester intermediate` with the two flanking general acid/base
residues at 87 and 255, and three CoA-binding residues
[source: file:DROME/Hmgs/Hmgs-uniprot.txt "Reaction=acetoacetyl-CoA + acetyl-CoA + H2O = (3S)-3-hydroxy-3-"].

## The compartment question, which is the substance of this review

FlyBase's three ISS rows all transfer from **UniProtKB:P22791, rat Hmgcs2** - the
*mitochondrial, ketogenic* paralog. Two of them transfer its compartment: `is_active_in`
GO:0005739 mitochondrion and `located_in` GO:0005759 mitochondrial matrix. Rat Hmgcs2 is
mitochondrial because it carries a cleavable presequence
[source: file:rat/Hmgcs2/Hmgcs2-uniprot.txt "TRANSIT 1..37"], and the fly protein has no
such extension: its HMG-CoA synthase N-terminal domain begins at residue 5
[source: file:DROME/Hmgs/Hmgs-uniprot.txt "DOMAIN 5..178"], and the N-terminus
`MASHWPENVGIRAIEILFPSQYVDQTELE` aligns directly with the *mature* region of HMGCS2
(`...TDTWPKDVGILALEVYFPAQYVDQTDLEK`, which begins at residue 41, after the 37-residue
transit peptide) and with the N-terminus of cytosolic human HMGCS1
(`MPGSLPLNAEACWPKDVGIVALEIYFPSQYVDQAELEK`). So the row transfers a compartment that
depends on a sequence feature the recipient does not have.

That is not the same as saying flies have no ketogenesis. They do, and HMGS is required
for it in two tissues:

- Cortex glia make ketone bodies from their own lipid droplets during starvation and
  export them to mushroom-body neurons; two non-overlapping RNAi lines against HMGS in
  adult cortex glia block starvation-dependent memory
  [source: PMID:35177854 "During starvation, downregulation of HMGS expression in adult cortex glia resulted in a strong K-AM impairment, whereas memory after massed training in fed flies was normal"],
  and the authors place HMGS at the rate-limiting step
  [source: PMID:35177854 "As the rate-limiting step of this ketogenesis pathway is catalysed by HMG-CoA synthase (HMGS)"],
  with the route explicitly the classical two-step HMGS/HMG-lyase one
  [source: PMID:35177854 "our results show that ketogenesis in Drosophila cortex glia depends on a two-step reaction from acetoacetyl-CoA to acetoacetate that relies on HMGS and HMG-lyase, as in the classical path described in the mammalian liver"].
- Infection raises ketogenesis in fat body and macrophages, and the ketone bodies feed
  brain neurons
  [source: PMID:39824470 "We found that the immune response to severe bacterial infection is accompained by increased ketogenesis in the fat body and macrophages, leading to elevated levels of β-hydroxybutyrate in circulation."].

GOA's ketone-body rows come from the second paper (IMP) and the ketone-biosynthesis NAS
from the first; FlyBase curators read both full texts. Neither paper localises the enzyme.

So the honest reading is: the fly's single HMG-CoA synthase serves both the cytosolic
mevalonate pathway and ketogenesis, and the mitochondrial rows state a compartment that
their own evidence does not establish. Both are marked `MARK_AS_OVER_ANNOTATED` rather
than removed - flies do make ketone bodies, and in mammals that chemistry is
mitochondrial, so a mitochondrial pool is not refuted, only unsupported by this transfer.
Under `projects/ORGANELLES.md` rule 3 the root organelle term is never TOO_GENERAL and is
never MODIFYed to a sub-compartment, so the two rows take the same action.

A cytosolic pool, by contrast, is required rather than merely plausible, which is why a
`NEW located_in GO:0005829 cytosol` row is proposed (IC). *Drosophila* has exactly one
HMG-CoA synthase gene - a UniProt query for taxon 7227 cross-referenced to PTHR43323
returns only A4UZK1 and Q7K4Q9, the two duplicate entries for CG4311 - and the fly
demonstrably runs a mevalonate pathway: Hmgcr presents its catalytic domain to the cytosol
from the ER membrane, and Mvk, Pmvk and Mvd are soluble cytosolic enzymes
[source: PMID:14960281 "we found that the fly genome lacks several enzymes required for cholesterol biosynthesis"].
HMG-CoA is the substrate of that pathway's first committed reduction, so it must be made
on the cytosolic side, and the only enzyme that can make it is this one. This is an
inference, not an observation, and it is stated as such; it does not exclude a second,
mitochondrial pool.

## No sterol branch in insects

As for the other genes in this batch, insects do not make sterols
[source: PMID:20940226 "Drosophila cannot synthesize sterols, but do require them for development."],
the fly genome lacks the sterol-branch enzymes [PMID:14960281], and the insect mevalonate
pathway instead feeds juvenile hormone
[source: PMID:15355237 "The mevalonate pathway in insects has two important peculiarities, the absence of the sterol branch and the synthesis of juvenile hormone (JH)"].
GOA carries no sterol row on Hmgs, so none had to be removed - but, as for *C. elegans*
hmgs-1, the UniProt keyword block does assert `Steroid biosynthesis` and
`Sterol biosynthesis`, here from the RuleBase rule RU364071 and from ARBA, which is
recorded as a source defect.

## Ketone terms

GOA carries two different ketone process terms. `GO:0046951 ketone body biosynthetic
process` is exactly right: its definition names acetoacetate and D-3-hydroxybutyrate and
says "Biosynthesis involves the formation of hydroxymethylglutaryl-CoA, which is cleaved
to acetate and acetyl-CoA", which is the reaction HMGS performs. `GO:0042181 ketone
biosynthetic process` is the chemical-class term under `GO:0042180 cellular ketone
metabolic process`; checked in QuickGO, it is **not** an ancestor of GO:0046951 (their
ancestor sets are disjoint apart from the roots), so the pair is a lateral imprecision
rather than a parent/child redundancy, and TOO_GENERAL does not apply. Both GO:0042181
rows are therefore MODIFY with GO:0046951 as the replacement, which is the long-standing
use of MODIFY for a lateral correction. Both cited papers measure ketone bodies
specifically, so the row's own evidence supports the deeper term.

## Comparator check on juvenile hormone, run for the two fly reviews

QuickGO for `GO:0006718 juvenile hormone biosynthetic process` with descendants returns 52
rows, every one of them on a JH-specific enzyme: JHAMT (fly Q9VJK8 by IDA, IMP and IMP;
*Bombyx* Q767F1), the methyl farnesoate epoxidases CYP15A1 and CYP15C1, SDR-1, and the
farnesol dehydrogenase CG15739 by TAS. No mevalonate-trunk enzyme in any insect carries
it. The query returns positives, so the absence is real and not a malformed query. The
convention matches the participation test: GO:0006718 names the steps that make JH from
farnesyl diphosphate, and the trunk enzymes supply the precursor. No JH term is proposed
for Hmgs or Hmgcr.

## Queries run

- UniProt REST: `gene:Hmgs AND organism_id:7227`; `"CG4311" AND organism_id:7227`;
  `(taxonomy_id:7227) AND (xref:panther-PTHR43323)`; flat files for Q7K4Q9, A4UZK1,
  Q01581 (HMGCS1), P54868 (HMGCS2), P22791 (rat Hmgcs2), P54871 (worm hmgs-1).
- NCBI efetch for the six Hmgs RefSeq proteins: all 465 aa, identical N-termini.
- QuickGO annotation search for both accessions (16 rows, split 10/6).
- QuickGO ancestors of GO:0004421 (GO:0016746 is an is_a ancestor), of GO:0042181 and of
  GO:0046951 (disjoint), and term definitions for GO:0042181 and GO:0046951.
- QuickGO `GO:0006718` with descendants (52 rows; see above).
- `just phylo DROME Hmgs` reports "no IBA rows; nothing written", which is correct for
  A4UZK1: the IBA rows are on the duplicate entry Q7K4Q9.

## Decisions

| term | rows | action |
|---|---|---|
| GO:0004421 hydroxymethylglutaryl-CoA synthase activity | IEA, ISS | ACCEPT (core) |
| GO:0046951 ketone body biosynthetic process | IMP | ACCEPT (core) |
| GO:0042181 ketone biosynthetic process | NAS, IMP | MODIFY -> GO:0046951 |
| GO:0008299 isoprenoid biosynthetic process | IEA | ACCEPT |
| GO:0006084 acetyl-CoA metabolic process | IEA | KEEP_AS_NON_CORE |
| GO:0016746 acyltransferase activity | IEA | TOO_GENERAL |
| GO:0005739 mitochondrion | ISS | MARK_AS_OVER_ANNOTATED |
| GO:0005759 mitochondrial matrix | ISS | MARK_AS_OVER_ANNOTATED |
| GO:0005829 cytosol | - | NEW (IC) |

## For the family and module owner

- PTHR43323:SF2 is described in the family review as "Fungal and other HMG-CoA synthases
  (ERG13, hcs1)". Both invertebrate genes in this batch, fly Hmgs and worm hmgs-1, sit in
  SF2, and they are the single, pre-duplication HMG-CoA synthase of their organisms: SF1
  (mitochondrial HMGCS2) and SF4 (cytosolic HMGCS1) are the vertebrate paralog
  subfamilies. SF2 is therefore not a fungal subfamily but the whole pre-duplication
  remainder of the family, which matters for anything that uses SF2 as a selector.
- Nothing here disturbs the family's `GO:0004421` FAMILY_WIDE term assessment or the
  SOUND verdicts on PTN000222418 (GO:0004421, GO:0006084); the fly rows for those two
  terms live on the duplicate accession Q7K4Q9 and the worm review accepts both.
- The fly data are the first evidence in this family that a **single** pre-duplication
  enzyme serves ketogenesis as well as the mevalonate pathway. `PTHR43323-paint.tsv` holds
  no IBD for `GO:0046951` or `GO:0042181` at any node: the family's only compartment or
  ketogenesis PAINT row is `GO:0005739` at PTN000222428 (taxon:32524, seeds mouse and rat
  Hmgcs2), so ketogenesis is carried only by the vertebrate SF1 members' own annotations.
  Whether it should be asserted more broadly is a question for the family, but note that
  there is no HMG-CoA lyase or ketogenesis evidence for *C. elegans*, so it should not
  simply be moved up.
