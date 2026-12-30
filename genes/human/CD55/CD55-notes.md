# CD55 curation notes

Reviewed as part of the complement regulators batch (C1QC, C4B, C4BPA, CD55, CFP, SERPING1), the
second batch of gene reviews for the `complement_activation` module.

**Rows:** 45 (15 ACCEPT, 23 KEEP_AS_NON_CORE, 2 MARK_AS_OVER_ANNOTATED, 4 REMOVE, 1 NEW).

## What the gene is

CD55, decay-accelerating factor, is GPI-anchored on host cells and stops complement amplifying on
them
[source: file:human/CD55/CD55-uniprot.txt "Interaction of daf with cell-associated C4b and C3b polypeptides interferes with their ability to catalyze the conversion of C2 and factor B to enzymatically active C2a and Bb and thereby prevents the formation of C4b2a and C3bBb, the amplification convertases of the complement cascade"].
The mechanism is dissociation, not cleavage
[source: PMID:2445886 "DAF, which associates with C4b and C3b in the membrane, acts on C2a and Bb, but not on intact C2 and B, and dissociates them rapidly from the binding sites, thereby preventing the assembly of the classical and alternative pathways C3 convertases."],
and it works the same way on both convertases
[source: PMID:2445886 "we found that DAF functions on the alternative pathway C3 convertase, C3bBb in the same manner"].
Human loss of function is a complement-driven disease
[source: PMID:28657829 "We studied 11 patients with abdominal pain and diarrhea caused by early-onset protein-losing enteropathy with primary intestinal lymphangiectasia"].
It has real second jobs: enterovirus receptor
[source: PMID:7525274 "Mouse cells transfected with the CD55 clone bind echovirus 7, and this binding is blocked by the anti-receptor mAb."],
lipid A binding in an LPS receptor complex
[source: PMID:12731067 "Our results imply a new functional role of CD55 as a member of a multimeric LPS receptor complex."],
and CD97-mediated T cell costimulation
[source: PMID:16818763 "we show that direct stimulation of CD55 on CD4(+) T cells with CD97 can modulate T cell activation but does not interfere with CD55-mediated complement regulation"].

## Decisions worth flagging

**`GO:0140776` protein-containing complex destabilizing activity is proposed as NEW, and the
comparator check is negative.** The term's definition — binding one subunit of a complex and
promoting dissociation of subunits — is decay acceleration exactly, and CD55 has no molecular
function row for the activity it is named after (its only MF rows are virus receptor activity,
lipid binding and bare protein binding). But no complement regulator currently carries
GO:0140776, so this may be a convention rather than an oversight. The proposal therefore rests on
direct evidence for CD55 itself, not on comparison, and the convention question is raised
explicitly for curators; CR1 and CD46 would be affected the same way. A new GO term was considered
first and is not needed: GO:0140776 already exists and fits.

**The membrane-raft row cites a CD24 paper.** `GO:0045121` IDA cites PMID:11313396, whose subject
is CD24 cross-linking in B cells and whose glycolipid-enriched-membrane analysis follows CD24 and
Lyn. CD55 may appear in the full text as a raft marker, which would make the row sound, but the
paper is abstract-only here. The term is right for a GPI-anchored protein, so the row is kept as
non-core and the citation is recorded as a `WRONG_REFERENCE` source defect at `SUSPECTED`
confidence with `requested_change: CHECK`.

**The antibody-cross-linking rows are marked over-annotated.** `GO:0007204` calcium concentration
and `GO:0045730` respiratory burst come from an experiment that cross-links GPI-anchored antigens
with antibody and treats CD55 alongside CD14 and CDw52 as a class. CD55 has no cytoplasmic domain.
They are not removed: the CD97 costimulation rows record a real signalling role.

## Not done

No provider deep research exists for this gene and none could be generated in this environment.
The several picornaviruses UniProt lists as using CD55 were not reviewed individually; only the
echovirus 7 cloning paper was read.

## Provenance

Every `supporting_text` in the review is a verbatim quote from the cited source, checked with
`uv run python -m ai_gene_review.validation.quote_check` (516 quotes verified across the batch, 0
not found). Term identifiers were checked against QuickGO; no PANTHER family or PTN identifier is
asserted anywhere in this review. `just paint-losses` was not run for this batch because no IBA row
is overruled: the only IBA rows left unresolved are the C1QC synaptic sub-location rows, which
carry `propagation_review` with `root_cause: UNRESOLVED`.
