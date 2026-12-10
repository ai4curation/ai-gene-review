# Curation notes: Leishmania donovani AdoMetDC (Q25264)

## Fetch and research

`just fetch-gene LEIDO Q25264` seeded four electronic GO rows and a reviewed
Swiss-Prot record. `just fetch-gene-pmids LEIDO Q25264` found no GOA-cited
PMIDs because all seeded rows are GO_REF IEAs. Falcon and the `perplexity-lite`
fallback were unavailable, so `Q25264-deep-research-manual.md` is the research
fallback for this review.

PMID:11734561, the Roberts et al. JBC paper listed in UniProt, was fetched as a
new abstract-only publication. The abstract is enough to establish that the
gene encoding L. donovani ADOMETDC was cloned and sequenced, ADOMETDC-null
promastigotes were generated, and spermidine specifically rescued the knockout
growth defect.

## Existing annotations

The GO:0004014 activity row is accepted from the combined EC/Rhea/InterPro/
PANTHER signal, the curated UniProt catalytic record and the L. donovani
species paper. The GO:0005829 cytosol row is retained as a specific, plausible
cellular component for soluble AdoMetDC; it is not the broad eukaryotic
cytoplasm term.

GO:0008295 spermidine biosynthetic process is the supported pathway role.
Roberts et al. showed that polyamine starvation of Delta adometdc parasites
increased putrescine and glutathione while decreasing spermidine and
trypanothione, and that spermidine rescued the Delta adometdc auxotrophy where
putrescine, spermine and methylthioadenosine did not.

GO:0006597 spermine biosynthetic process was marked over-annotated. PAINT
propagates that term from the Eukaryota AdoMetDC node, and it is valid for
lineages where decarboxylated SAM feeds spermine synthase, but the L. donovani
paper does not establish that branch. The negative spermine-rescue result is
evidence against using spermine biosynthesis for this species without a
Leishmania spermine synthase.

## PAINT

The PTHR11570 PAINT rows would support IBA export for the cytosol, AdoMetDC
activity and spermidine biosynthesis terms on this catalytic SF0 member if
TriTrypDB received terminal PAINT annotations. `just paint-losses LEIDO Q25264`
reported no loss on the Q25264 lineage, with the caveat that Q25264 is not a
leaf of the local PANTHER tree.
