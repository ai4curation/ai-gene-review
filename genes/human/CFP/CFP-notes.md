# CFP curation notes

Reviewed as part of the complement regulators batch (C1QC, C4B, C4BPA, CD55, CFP, SERPING1), the
second batch of gene reviews for the `complement_activation` module.

**Rows:** 65 (18 ACCEPT, 8 KEEP_AS_NON_CORE, 2 TOO_GENERAL, 2 MARK_AS_OVER_ANNOTATED, 35 REMOVE).

## What the gene is

Properdin is the only positive regulator of complement
[source: PMID:16301317 "Properdin is a positive regulator of complement activation that stabilizes the alternative pathway convertases (C3bBb)."].
It nucleates convertase assembly and also binds convertases already formed
[source: PMID:16301317 "I demonstrated that properdin promotes the association of C3b with factor B and provides a focal point for the assembly of C3bBb on a surface."]
[source: PMID:16301317 "I also found that properdin binds to preformed alternative pathway C3 convertases."],
by cross-linking the subunits and reorganising C3b
[source: PMID:23901101 "The combined effect of molecular cross-linking and structural reorganization increases stability of the C3 convertase and facilitates recruitment of fluid-phase C3 convertase to the cell surfaces."],
and it blocks the regulators
[source: PMID:31507604 "FP is shown to inhibit C3b degradation by FI"].
Oligomerisation is required
[source: PMID:28264884 "Recombinant FP E244K is monomeric, fails to support bacteriolysis, and binds weakly to C3 products."].
The deficiency says what it is for
[source: PMID:8530058 "Properdin deficiency is an inherited X-linked disorder causing increased susceptibility to meningococcal disease."].

## Decisions worth flagging

**`GO:0098548` cytoplasmic side of Golgi membrane is marked over-annotated.** Properdin has a
cleaved signal peptide and is secreted
[source: file:human/CFP/CFP-uniprot.txt "SUBCELLULAR LOCATION: Secreted"],
so the mature chain cannot face the cytosol, and the cited paper (PMID:23901101) is an
electron-microscopy study of properdin bound to the C3 convertase with no localisation result in
its abstract. The row is not removed, because an intracellular pool in the granule-forming cells
cannot be excluded from abstract-only evidence; it carries a `WRONG_REFERENCE` source defect at
`SUSPECTED` confidence with `requested_change: CHECK`, and a suggested experiment that would settle
it.

**Two rows cite a paper whose abstract is about factor B.** `GO:0045958` and `GO:0050821` cite
PMID:9748277 as well as PMID:16301317; the former's cached abstract reports factor B
aspartic-acid-715 mutants and does not mention properdin. The claims stand on PMID:16301317
either way, so the rows are accepted and the citation is recorded as a check.

**`GO:0006956` complement activation is kept as non-core, not marked over-annotated.** Properdin
stabilises a convertase that other proteins assemble and other proteases run, so it promotes
activation without performing a proteolytic step — but stabilising the convertase is genuinely
part of getting the cascade to run on a microbial surface. The informative claim is the positive
regulation of the alternative pathway, which is accepted as core.

**`GO:0042742` defense response to bacterium is accepted.** This is the comparator row cited in the
terminal-complement batch (PR #9802) when deciding not to propose the same term for the MAC
components: properdin carries it by author statement from the deficiency paper.

## Not done

No provider deep research exists for this gene and none could be generated in this environment.
The granule-storage rows rest on Reactome; properdin's synthesis and release by neutrophils was not
reviewed from the primary literature.

## Provenance

Every `supporting_text` in the review is a verbatim quote from the cited source, checked with
`uv run python -m ai_gene_review.validation.quote_check` (516 quotes verified across the batch, 0
not found). Term identifiers were checked against QuickGO; no PANTHER family or PTN identifier is
asserted anywhere in this review. `just paint-losses` was not run for this batch because no IBA row
is overruled: the only IBA rows left unresolved are the C1QC synaptic sub-location rows, which
carry `propagation_review` with `root_cause: UNRESOLVED`.
