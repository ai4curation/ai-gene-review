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
Q25264.

Boitz et al. later summarized the Leishmania polyamine pathway as ARG, ODC,
SPDSYN and ADOMETDC and stated that "Spermine, a prevalent polyamine of higher
eukaryotes, is not made or metabolized further by Leishmania (33), and there is
no spermine synthase (SPMSYN) homolog in the leishmanial genome (34)"
[PMID:27795357]. This genomic absence of the spermine synthase branch, rather
than the inability of exogenous spermine to rescue the L. donovani ADOMETDC
null, is the primary reason to treat GO:0006597 spermine biosynthetic process
as over-propagated to Q25264.

UniProt curates Q25264 with the EC 4.1.1.50 reaction and the one-step
S-adenosylmethioninamine pathway from S-adenosyl-L-methionine. That curated
record agrees with the genetic rescue: "ADOMETDC overexpression abrogated
polyamine auxotrophy in the Delta adometdc L. donovani" [PMID:11734561].

## PANTHER and PAINT

Q25264 belongs to PTHR11570:SF0, the catalytic AdoMetDC subfamily. The local
PTHR11570 family review scopes AdoMetDC activity and spermidine biosynthesis to
catalytic subfamilies, not the trypanosomatid SF2 prozyme branch. The PAINT
file has Eukaryota-level IBDs at PTN000170807 for GO:0004014, GO:0005829,
GO:0006597 and GO:0008295, and a PTN000902589 IKR negates GO:0004014 on the
inactive prozyme branch. The Q25264 GOA rows report PTN000170870 as the
TreeGrafter graft node; the local PANTHER 19 tree database was unavailable, so
the exact position of PTN000170870 relative to PTN000170807 was not checked.
Q25264, T. brucei P50244 and T. cruzi O76240 all sit in catalytic SF0 in the
member inventory, whereas the inactive T. brucei prozyme A5HNV6 sits in SF2.
TriTrypDB currently has no terminal PAINT IBA export, so Q25264 has
TreeGrafter/InterPro IEAs rather than matching IBA rows.

`just paint-losses LEIDO Q25264` found no lineage loss; it also reported that
Q25264 is not a leaf in the local tree, so lineage loss checking was not
available beyond the exact PAINT loss table.
