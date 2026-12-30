# flgB (P24500, BSU16180) — curation notes

CACAO batch 4 (B. subtilis flagellar tranche). Two CACAO rows, both IMP from
PMID:25313396: `GO:0044780` bacterial-type flagellum assembly and `GO:0071978`
bacterial-type flagellum-dependent swarming motility.

## Why this gene was picked

It is the sibling case to `flgG` in the same operon. Both carry an
InterPro2GO row asserting `GO:0030694` bacterial-type flagellum basal body, rod,
and both carry a UniProt SubCell row asserting `GO:0009425` basal body. For
`flgG` those rows are wrong, because that protein is the hook. The question here
was whether the same transfer from the Gram-negative paradigm had gone wrong for
`flgB` too. It has not: `flgB` really is a rod protein, and the evidence for that
is experimental and in this organism.

## Identity and placement in the structure

- The InterPro signature behind the IEA rows is IPR006300, whose name is
  "Flagellar basal-body rod protein FlgB" — i.e. the signature for *this* protein,
  not a cross-family reach. Contrast IPR012836 ("Flagellar basal-body rod FlgF"),
  which is what lands the same `GO:0030694` mapping on the hook protein FlgG
  (see `genes/BACSU/flgG/flgG-notes.md`).
- The hook-basal body complex of *B. subtilis* was purified and its components
  identified by N-terminal sequencing [source: PMID:9159525 "The purified HBB complex consisted of the inner (M and S) rings, a rod and a hook."], and FlgB is among
  them [source: PMID:9159525 "The band at 20 kDa was a mixture of FIgB and FIgC, as revealed by two-dimensional gel analysis."] [source: PMID:9159525 "FIgB"] (the cached abstract renders FlgB as). UniProt cites this paper with `ECO:0000269` for both the FUNCTION and
  the SUBCELLULAR LOCATION line, so the basal body location on this entry is
  experimentally grounded rather than transferred.
- The rod assignment specifically is also author-stated, by the same group that
  identified the hook: Calvo & Kearns list "the rod (FlgB and FlgC), the hook
  (FlgD and FlgE)" when summarising which components are needed for hook-basal
  body completion (PMID:25313396, Discussion; read from PMC4288692, not cacheable).
  So FlgB sits in the proximal rod and FlgE (this repository's `flgG`) is the hook —
  the two rod/hook assignments are consistent across both papers.

## The CACAO rows

Both come from the operon-wide screen in PMID:25313396. The *flgB* deletion is
strain DS4680, and it appears in the swarm expansion assay, the σD-dependent gene
expression assay (DK1856) and the FlgM secretion assay (DK717). It is in the class
of 20 mutants defective for both swarming and σD-dependent gene expression
[source: PMID:25313396 "Mutation of 24 of the 32 fla-che operon genes resulted in severe swarming motility defects."] [source: PMID:25313396 "The remaining 20 genes were defective for both swarming and σ D -dependent gene expression"] — full text, not cacheable. Both rows
are sound; neither needed correction.

An independent line supports flagellar assembly in the annotated strain itself:
a 168-background *flgB* knockout has no flagellum [source: PMID:12813063 "The surface properties were different for the strains possessing flagella on their cells and strain FlgB, having no flagellum, due to knockout of the corresponding gene."].
That matters because the PMID:25313396 strains are all in the undomesticated 3610
background, which swarms, while the annotated accession is the domesticated 168
reference.

## Upstream defects

None. This is the control case: the same two electronic mappings that are wrong
for `flgG` are right here, which is the point of reviewing the pair together.
