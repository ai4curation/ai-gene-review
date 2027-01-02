# ygjI (P42590) — Inner membrane transporter YgjI

## Why this gene was picked up

Reviewed with the *ebg* locus during the Claude Conjectures triage
(`projects/CLAUDE_CONJECTURES.md`, conjecture 32). The conjecture page is
AI-generated and not peer reviewed and supports nothing here. YgjI is the
proposed import step: periplasmic YgjK would strip glucose from a
hydroxylysine-linked disaccharide, YgjI would carry the resulting
galactosyl-hydroxylysine into the cytoplasm, and Ebg would cleave it there.

## What is established

YgjI (b3078, also called EbgB) is a polytopic inner-membrane protein: UniProt
gives "Cell inner membrane; Multi-pass membrane protein" with **13 annotated
transmembrane segments**, and assigns it to the **amino acid-polyamine-
organocation (APC) superfamily** (SIMILARITY, ECO:0000305), with InterPro
IPR002293 on the family rows. Its membrane location has direct support from the
genome-wide topology study that fixed the periplasmic or cytoplasmic placement of
601 inner-membrane protein C-termini by alkaline-phosphatase and GFP fusion
[source: PMID:15919996 "we established the periplasmic or cytoplasmic locations of the C termini for 601 inner membrane proteins"].
Hall & Malik had already predicted
transport from sequence [PMID:9718732].

No substrate has ever been measured. YgjI is an orphan transporter.

## The tree, and why a weak node does not sink a sound claim

`just phylo ECOLI ygjI` (PANTHER 19.0), family PTHR42770 (AMINO ACID
TRANSPORTER-RELATED), 106 leaves:

- `GO:0005886 plasma membrane` (IBA). Node PTN008675589, the family root, a
  duplication node before LUCA. The seeds bracket the node and
  `target_in_seed_clade: true`. **YgjI is itself among the seeds** — its own IDA
  is part of the evidence the PAINT curator used. Per CLAUDE.md that is expected
  and is a marker that experimental grounding exists on the target, *not*
  circularity, and it must not be labelled `CIRCULAR_OR_REDUNDANT`. Accepted.
- `GO:0022857 transmembrane transporter activity` (IBA). Same root node, but a
  different seed set, and this one is poor: the 7 seeds "all sit in one branch
  below the node ... ygjI is outside that clade", **all 7 are paralogs, none an
  ortholog**, and the nearest (YjeH) is at **13% identity and tree distance
  7.512**.

That node placement is weak. It is nevertheless not grounds to remove the row,
because `REMOVE` says the claim is unlikely to be correct, and the claim — that
YgjI is a transmembrane transporter — is strongly supported from other
directions: 13 transmembrane segments, APC-superfamily membership, and the
InterPro family assignment that carries the parallel IEA. The right treatment is
to accept the claim and record in the reason that it rests on domain architecture
rather than on the phylogeny. This is the inverse of the usual IBA problem and
worth keeping as a worked example.

## Why the generic transporter term is kept rather than refined

The temptation is to deepen `GO:0022857` to an amino-acid transporter term, since
every seed of that node is an amino acid or polyamine carrier — PlaP and PuuP
(putrescine importers), CadB (cadaverine/lysine antiporter), PotE (putrescine),
AdiC (arginine/agmatine antiporter), GadC (glutamate/GABA antiporter), YjeH
(methionine/branched-chain exporter), ArcD (arginine/ornithine antiporter) — and
since the APC superfamily is named for exactly that range.

It is kept generic anyway. CLAUDE.md requires that a `MODIFY` have both a deeper
replacement term *and* this row's own evidence for it, and the row's evidence is
the node, whose seeds split between amino-acid and polyamine carriers. The honest
common denominator across them is the superfamily's own breadth, which is what
`GO:0022857` says. The substrate of YgjI is unknown, so the general term is as
precise as the evidence allows and is kept, not relabelled `TOO_GENERAL` — there
is no more specific transporter term asserted elsewhere in this review for it to
be subsumed by.

What the seed composition *does* do is make the conjecture's proposal
structurally plausible rather than arbitrary: galactosyl-hydroxylysine is a
glycosylated amino acid, and an APC-superfamily carrier sitting in a
sugar-catabolic operon under EbgR control is a reasonable candidate to import
one. Plausible is not annotatable. It is recorded as a knowledge gap and a
suggested experiment.

## Membrane rows

`GO:0016020 membrane` (IEA, InterPro) is an ancestor of the plasma-membrane term
asserted on three other rows, so it is uninformative on its own and marked
`TOO_GENERAL`. No `GO:0005887 integral component of plasma membrane` row is
proposed: the 13 TM segments would support it, but the topology paper establishes
C-terminal sidedness rather than integral membrane status per se, and adding a
term that the existing rows already imply for most purposes is over-annotation
for little gain.
