# SERPINF2 (alpha-2-antiplasmin) — curation notes

Human SERPINF2, UniProtKB:P08697. Fibrinolysis batch of the RGD_PATHWAY_ONTOLOGY campaign,
with PLG, PLAT, PLAU and SERPINE1.

## Deep research

As for the whole batch: perplexity is unavailable, and the committed
`SERPINF2-deep-research-asta.md` is off-topic retrieval against the research template's own
prompt text (20 citations to generic annotation tooling, two mentions of "antiplasmin" in
52 KB, no synthesis step). Marked `relevance: NONE`; research below by hand.

## Core function, and the step that distinguishes it from PAI-1

Alpha-2-antiplasmin inhibits **plasmin**: [source: file:human/SERPINF2/SERPINF2-uniprot.txt "Serine protease inhibitor. The major targets of this inhibitor are plasmin and trypsin"] It is the fastest inhibitor in plasma, and the
batch's two serpins act at adjacent steps — PAI-1 on the plasminogen activators, α2AP on
the product they make.

It protects a clot in three ways, only the first of which is plain inhibition:

1. Near-instantaneous stoichiometric trapping of free plasmin.
2. Factor XIIIa cross-links its N-terminal glutamine to the fibrin alpha chains, so the
   inhibitor is built into the clot it protects. The `GO:0005577` fibrinogen complex row is
   *not* the way to say that, which was an error in the first version of this review. That
   term is defined as "a highly soluble, elongated protein complex found in blood plasma …
   converted into fibrin monomer by the action of thrombin" — fibrinogen, not fibrin — while
   the row's reference reports the other side of that conversion: [source: PMID:17317851 "Met-alpha(2)AP is cleaved by antiplasmin-cleaving enzyme (APCE), yielding Asn-alpha(2)AP, which is crosslinked into fibrin approximately 13 times faster than Met-alpha(2)AP"].
   Being cross-linked into the polymer does not make a protein a constituent of the soluble
   precursor. `genes/human/FN1` adjudicated this same distinction on this same term and
   declined the assertion, so the row is marked over-annotated and the promotion to
   `core_functions.in_complex` is withdrawn. A GO search returns no cellular-component term
   for the fibrin clot at all, which is raised as a suggested question.
3. Its C-terminal lysine-rich tail competes with fibrin for plasminogen's lysine-binding
   kringle sites.

## One row conflates the two serpins, and its own reference settles it

`GO:0010757` negative regulation of plasminogen activation is **core for SERPINE1** and
wrong for this gene: α2AP acts on plasmin, not on plasminogen's activation. The row's IDA
reference is the 1976 isolation paper, which is unusually useful here because it measured
both activities and reports the contrast: [source: PMID:134998 "Inhibition of plasmin by the inhibitor is almost instantaneous even at 0 degrees, in contrast to the slow inhibition of urokinase"].

The likely origin of the error is the paper's own subtitle, "A novel proteinase inhibitor
which inhibits activator-induced clot lysis" — but inhibiting the lysis an activator
*induces* is not inhibiting the activator. Treated as `MODIFY` to `GO:0051918` rather than
`REMOVE`, with a `REPOINT` defect at `PROBABLE`: the essence is sound and the paper does
record slow activator inhibition, so the term is imprecise rather than flatly false.

`GO:0042730` fibrinolysis, from Reactome's "Dissolution of Fibrin Clot" event, gets the
same treatment as the equivalent row on SERPINE1: pathway membership is not GO
participation, and an inhibitor of plasmin does none of the lysing. Checked, as there:
`GO:0051918` is not a descendant of `GO:0042730`, so the row needs relabelling rather than
marking too general.

## Two clusters that looked wrong and are not

Both were checked rather than flagged, and in both cases the suspicion was mine and the
data refuted it. Worth recording, because a reviewer scanning this gene's annotations
would reasonably reach for a paralog-confusion or transfer explanation for either.

**The profibrotic signalling cluster** (`GO:0071636` TGF-β production, `GO:0070374` ERK,
`GO:0046330` JNK, `GO:0051496` stress fibres, `GO:0045944`, `GO:0045597`, `GO:0032967`
collagen biosynthesis) is an odd programme for a plasma antiprotease. It is nonetheless
real: both IDA references are genuine α2AP papers — "Alpha2-antiplasmin is involved in the
production of transforming growth factor beta" (PMID:17958745) and "alpha2-antiplasmin is
associated with the progression of fibrosis" (PMID:20008146). Kept as non-core: the
activity is protease-independent and experimentally supported, but the receptor and
mechanism are unidentified, which is raised as a `suggested_questions` entry.

**The vascular and collagen ISS cluster** (`GO:0002034` renin-angiotensin vessel-diameter
homeostasis, `GO:0048514` blood vessel morphogenesis, `GO:0030199` collagen fibril
organization, `GO:0048661` smooth muscle proliferation) all transfers from
`UniProtKB:Q61247`. An angiogenesis and collagen programme is exactly what the *neighbouring*
gene SERPINF1 encodes — PEDF, a well-known angiogenesis inhibitor whose symbol differs from
this one by a single character — so paralog confusion was the obvious hypothesis. I looked
the accession up rather than asserting it: **Q61247 is A2AP_MOUSE, gene *Serpinf2*, mouse
alpha-2-antiplasmin**, the correct one-to-one orthologue. The transfer is sound in
principle. The rows are kept as non-core because they rest on similarity transfer from
mouse rather than human evidence, not because anything is wrong with the source.

## Obsolete row

`GO:2000049` is retired, so it is marked over-annotated rather than requested for removal,
as elsewhere in this batch. Worth noting that PLG in this same batch carries `GO:2000048`,
the *negative* counterpart of this term, also by TAS. Two genes in one pathway carrying
opposite halves of the same retired cadherin-adhesion pair suggests both came from one era
of annotation practice rather than from evidence specific to either gene.
