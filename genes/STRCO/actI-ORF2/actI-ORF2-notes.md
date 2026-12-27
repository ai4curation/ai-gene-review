# actI-ORF2 / KSβ / CLF (Q02062, SCO5088) — review notes

Part of the **BGC exemplar curation project** (`projects/BGC.md`). MIBiG BGC0000194
(*Streptomyces coelicolor* A3(2), actinorhodin type II PKS). GenBank CAC44201.1 →
UniProt **Q02062** (ACTI2_STRCO), gene *actI-ORF2* / SCO5088.

## Function

ActI-ORF2 is the **chain-length factor (CLF, KSβ)** of the actinorhodin minimal
type II PKS. It is the **non-catalytic** partner of the ketosynthase (ActI-ORF1,
KSα): together they form the heterodimeric KS-CLF that polymerizes the actinorhodin
polyketide chain, with CLF determining the chain length.

- "Although CLF regulates chain length, it does not have an active site; KS must
  catalyze both chain initiation and elongation." [PMID:15286722]
- The polyketide is elongated "inside an amphipathic tunnel approximately 17 Å in
  length at the heterodimer interface"; the first cyclization occurs within the
  KS-CLF tunnel. [PMID:15286722]
- KSβ/CLF descends from a ketosynthase but lacks the active-site cysteine, so it is
  catalytically dead — directly analogous to PqsB in PqsBC (see `genes/PSEAE/pqsB`).

## Annotation issues

- GO:0016746 acyltransferase activity (IEA) and GO:0016747 acyltransferase activity,
  transferring groups other than amino-acyl groups (IEA) → both
  **MARK_AS_OVER_ANNOTATED**: these attribute catalytic MF to a subunit with no
  active site. CLF `contributes_to` the KS-CLF activity / should be annotated to the
  complex, not as `enables`.

Add (NEW, via core_functions): **GO:0034082 type II polyketide synthase complex**
(CC) and **GO:1901112 actinorhodin biosynthetic process** (BP) — currently missing
from the GOA despite being well established.

## Predicted-complex evidence (BGC project)

Moriwaki et al. (bioRxiv 2025.10.26.684697) predict the KSα–KSβ/CLF heterodimer
(BGC0000194; CAC44200.1/CAC44201.1) at **ipTM 0.96**, matching PDB 1TQY.

## References
- PMID:15286722 — Keatinge-Clay et al. 2004, Nat Struct Mol Biol (act KS-CLF
  structure, PDB 1TQY). VERIFIED.

## Re-review, December 2026

The cached GOA was stale, and the refetch added the row this subunit should not
have: GO:0004315 (3-oxoacyl-ACP synthase activity, IBA) propagated from the PANTHER
family root onto the chain-length factor, plus GO:0006633.

**GO:0004315 is REMOVEd.** The nucleophile is absent. Aligning Q02062 against its own
partner ActI-ORF1 and against *E. coli* FabF (Biopython PairwiseAligner, BLOSUM62,
global):

| anchor | ActI-ORF2 | motif context |
|---|---|---|
| ActI-ORF1 C212 / *E. coli* FabF C164 | **Q161** | `ALVAE·Q·AGGLD` |
| ActI-ORF1 H352 / *E. coli* FabF H304 | **D297** | `DVVFA·D·GAGVP` |
| ActI-ORF1 H389 / *E. coli* FabF H341 | **R332** | `KTTTG·R·LYSGG` |

Q161 is the conserved glutamine that marks chain-length factors: "the ketosynthase
domain active-site cysteine residue is replaced by a highly conserved glutamine in
KSQ and in chain-length factor" [PMID:10519556]. UniProt says the same in a curated
caution, and the entry carries no ACT_SITE feature, unlike ActI-ORF1.

The tree agrees that this is over-propagation rather than a close transfer: the IBD
is at the family root at LUCA, the gene sits in PTHR11712:SF322 four steps below it
across two duplications, four of the seven seeds are paralogs by the tree, and the
nearest seed is 22% identical. Against the verdict, the gene is inside the seed clade
and four seeds share its branch below the node; that is what a root node means and
does not bear on scope. The PTHR11712 family review independently asks PAINT for an
IKR at PTN002620060, exactly the three-leaf SF322 clade, so the gene-level REMOVE and
the family-level assessment agree.

**GO:0006633 is MODIFYed to GO:1901112**, as on the partner subunit: the subunit does
take part in a biosynthetic process, just not that one.

**Two NEW rows.** GO:0034082 (type II polyketide synthase complex, chains B/D/F/H of
PDB 1TQY) and GO:0016218 with `contributes_to` — the claim the removed `enables` rows
were reaching for. The polymerising activity belongs to the heterodimer: the chain is
elongated in a tunnel at the subunit interface, so this protein forms part of the
catalytic site while contributing no catalytic residue, and it sets the number of
extension cycles [PMID:14558809].

**Unresolved: is the CLF entirely without chemistry?** [PMID:10519556] reports that
chain length factor is a chain *initiation* factor with malonyl-ACP decarboxylase
activity, which would make it an enzyme after all. Against that, [PMID:10684659]
found "neither the universally conserved S145 residue nor Q171, which aligns with the
active site cysteine of the ketosynthase, is essential for PKS activity", and
[PMID:15286722] concluded KS performs both initiation and elongation. That reference
is marked DISPUTED and no decarboxylase activity is annotated. GO has no
malonyl-ACP decarboxylase term (the nearest, GO:0050080, is CoA-specific) and no
chain-length-factor term, so the `proposed_new_terms` entry carries the request.

### Review round 2

- `PMID:10684659`'s residue numbering is no longer equated with this sequence. The
  paper's Q171 would be Q161 here at an offset of -10, but its other named residue,
  the "universally conserved S145", is Ser at position 145 of Q02062 itself, an
  offset of 0. The two cannot both hold and the abstract does not say which sequence
  it numbers. Nothing depends on the equation: Q161 is established from the sequence
  and the alignment, confirmed in `PP_3303-bioinformatics/RESULTS.md` by anchoring on
  both actI-ORF1 and *E. coli* FabF, which agree.
- The `PMID:10519556` decarboxylase conflict is now in the structured slot, as
  `findings[].finding_review` with `finding_status: DISPUTED` and `superseded_by`,
  rather than in `reference_review` prose alone.
- The `GO:0004315` REMOVE now says why its two acyltransferase parents are kept as
  `MARK_AS_OVER_ANNOTATED` instead of removed with it.
