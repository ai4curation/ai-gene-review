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

PMID:27795357, the Boitz et al. L. donovani arginase paper, was fetched as a
new full-text publication because its introduction explicitly summarizes the
Leishmania polyamine pathway and states that Leishmania neither makes nor
further metabolizes spermine and lacks a spermine synthase homolog.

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
lineages where decarboxylated SAM feeds spermine synthase, but Boitz et al.
state that Leishmania neither makes nor further metabolizes spermine and lacks
a spermine synthase homolog. The negative spermine-rescue result in the
ADOMETDC-null paper is treated only as secondary support because it shows that
salvaged spermine does not bypass the spermidine requirement.

## PAINT

The PTHR11570 PAINT rows would support IBA export for the cytosol, AdoMetDC
activity and spermidine biosynthesis terms on this catalytic SF0 member if
TriTrypDB received terminal PAINT annotations. PTHR11570 also has a
PTN000902589 IKR for GO:0004014 under PTN000170807; the member inventory shows
that Q25264, T. brucei P50244 and T. cruzi O76240 are in catalytic SF0, while
the inactive T. brucei prozyme A5HNV6 is SF2. `just paint-losses LEIDO Q25264`
reported no loss on the Q25264 lineage, with the caveat that Q25264 is not a
leaf of the local PANTHER tree, and the local PANTHER 19 tree database was not
available to place the GOA PTN000170870 TreeGrafter graft node relative to
PTN000170807.
