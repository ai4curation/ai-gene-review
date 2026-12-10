# Manual deep research: Leishmania donovani AdoMetDC (Q25264)

Automated deep research was unavailable for this review: Falcon was not
configured, and the `perplexity-lite` fallback reported the same provider
failure. The notes below summarize the cached L. donovani primary paper, the
Q25264 UniProtKB record, and the existing PTHR11570 family review.

## Core activity and pathway

Roberts et al. cloned and sequenced the L. donovani ADOMETDC locus and created
promastigote null mutants by double targeted replacement. The abstract states
that "The Delta adometdc null mutants were created in the insect vector form of
the parasite by double targeted gene replacement" and that "The Delta adometdc
strains were incapable of growth in medium without polyamines; however,
auxotrophy could be rescued by spermidine but not by putrescine, spermine, or
methylthioadenosine" [PMID:11734561].

The same abstract records the metabolic consequence of blocking
decarboxylated-SAM synthesis: "Incubation of Delta adometdc parasites in medium
lacking polyamines resulted in a drastic increase of putrescine and glutathione
levels with a concomitant decrease in the amounts of spermidine and the
spermidine-containing thiol trypanothione" [PMID:11734561]. This supports
GO:0008295 spermidine biosynthetic process as the direct process supplied by
Q25264 and argues against keeping GO:0006597 spermine biosynthetic process as
established for L. donovani.

UniProt curates Q25264 with the EC 4.1.1.50 reaction and the one-step
S-adenosylmethioninamine pathway from S-adenosyl-L-methionine. That curated
record agrees with the genetic rescue: "ADOMETDC overexpression abrogated
polyamine auxotrophy in the Delta adometdc L. donovani" [PMID:11734561].

## PANTHER and PAINT

Q25264 belongs to PTHR11570:SF0, the catalytic AdoMetDC subfamily. The local
PTHR11570 family review scopes AdoMetDC activity and spermidine biosynthesis to
catalytic subfamilies, not the trypanosomatid SF2 prozyme branch. The PAINT
file has Eukaryota-level IBDs at PTN000170807 for GO:0004014, GO:0005829,
GO:0006597 and GO:0008295, but TriTrypDB currently has no terminal PAINT IBA
export, so Q25264 has TreeGrafter/InterPro IEAs rather than matching IBA rows.

`just paint-losses LEIDO Q25264` found no lineage loss; it also reported that
Q25264 is not a leaf in the local tree, so lineage loss checking was not
available beyond the exact PAINT loss table.
