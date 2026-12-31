# SERPING1 curation notes

Reviewed as part of the complement regulators batch (C1QC, C4B, C4BPA, CD55, CFP, SERPING1), the
second batch of gene reviews for the `complement_activation` module.

**Rows:** 46 (20 ACCEPT, 10 KEEP_AS_NON_CORE, 15 REMOVE, 1 NEW).

## What the gene is

C1 inhibitor is the serpin that shuts down the initiator proteases of complement
[source: file:human/SERPING1/SERPING1-uniprot.txt "Forms a proteolytically inactive stoichiometric complex with the C1r or C1s proteases"].
Binding does more than inhibit: it loosens C1 itself
[source: PMID:760802 "binding of C1-inhibitor to subcomponents C1r and C1s caused release of these subcomponents from the C1-immune aggregates complex, indicating that C1-inhibitor binding decreased the inter-subcomponent binding forces in C1"].
The same inhibitor stops the lectin pathway
[source: PMID:10946292 "C1 inhibitor (C1 INH), an inhibitor for C1r and C1s, formed equimolar complexes with MASP-1 and MASP-2 and inhibited their proteolytic activities."]
[source: PMID:11527969 "The enzymic activity of both MASP-1 and MASP-2 was specifically titrated by C1 inhibitor, and abolished at a 1:1 C1 inhibitor:protease ratio."],
and it reaches beyond complement
[source: file:human/SERPING1/SERPING1-uniprot.txt "May also regulate blood coagulation, fibrinolysis and the generation of kinins"].

## Decisions worth flagging

**`GO:0045959` negative regulation of complement activation, classical pathway is proposed as NEW.**
GOA records the lectin-pathway sibling (`GO:0001869`) for this gene but not the classical-pathway
term, although inhibition of C1r and C1s is the protein's best-known activity and the basis of its
name. Comparator check: C4BPA, CD46 and CR1 all carry GO:0045959, three of them by IDA, so the
query returns positives and the absence on the pathway's most upstream inhibitor is a gap. The
participation test is met directly — the inhibitor performs the inhibition.

**`GO:0008015` blood circulation is kept as non-core.** The contact-system activity against FXIIa
and plasma kallikrein is real and is why deficiency causes hereditary angioedema, but
`GO:0008015` is too vague to state it, and the activity belongs with the kallikrein-kinin pathway.
Whether it should be annotated there instead is raised as a suggested question.

**Fifteen bare `GO:0005515` rows are removed** under the protein-binding policy, including the
interactions with stcE, SARS-coronavirus proteins and MASP1. Removing them does not call the
interactions false; the MASP1 interaction is recorded through the lectin-pathway rows, which cite
the same paper.

## Not done

No provider deep research exists for this gene and none could be generated in this environment.
Hereditary angioedema genetics and the C1-inhibitor mutation literature (two cited papers,
PMID:2365061 and PMID:2563376) were not reviewed beyond their titles: they support only the
`GO:0008015` row, which is kept as non-core.

## Provenance

Every `supporting_text` in the review is a verbatim quote from the cited source, checked with
`uv run python -m ai_gene_review.validation.quote_check` (516 quotes verified across the batch, 0
not found). Term identifiers were checked against QuickGO; no PANTHER family or PTN identifier is
asserted anywhere in this review. `just paint-losses` was not run for this batch because no IBA row
is overruled: the only IBA rows left unresolved are the C1QC synaptic sub-location rows, which
carry `propagation_review` with `root_cause: UNRESOLVED`.
