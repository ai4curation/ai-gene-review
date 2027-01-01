# rhlB curation notes

## 2026-08-31

RhlB is curated for its ATP-dependent RNA-helicase role in RNA catabolism and
as a candidate helicase of the RNase E-centered degradosome. Full-text
biochemical work shows that RhlB and PNPase can form a
ribonucleolytically active complex [source: PMID:16275923 "PNPase-alpha and RhlB form a ribonucleolytically active complex"] and that RhlB supports PNPase degradation
of structured RNA. This is strong mechanistic evidence from *E. coli* and is
used as homologous support, not as a claim that the KT2440 complex has been
purified.
PMID:40096066 adds direct same-genus evidence for RhlB binding to the P.
aeruginosa RNase E scaffold, while the KT2440 interaction remains untested.

The species-aware OpenScientist report identifies RhlE-family paralogs as
plausible alternative degradosome helicases in pseudomonads. RhlB is therefore
retained for its conserved molecular function and UniProt assignment, while
its exact KT2440 complex membership remains an explicit question.

The nested localization annotations are normalized by accepting the more
specific cytosol term and retaining cytoplasm as non-core.

The dedicated OpenScientist gene-level request timed out after its full
7,200-second provider allowance on 2026-08-31 and produced no report file. No
biological claims are attributed to that failed run; this review instead cites
the local UniProt record, cached full-text literature, and the completed
species-aware degradosome module report.

## 2026-09-01 wave134 annotation-reviewer pass

All eight seeded GOA rows were rechecked. The specific RNA-binding, RNA-helicase,
ATP-binding/hydrolysis, RNA-catabolic, and cytosolic annotations remain accepted;
the broad nucleic-acid-binding and cytoplasm parents remain non-core. The review
continues to distinguish conserved RhlB biochemistry from unproven recruitment
of Q88NB7 into a KT2440 RNase E complex.

## 2026-11-10 module-completion pass

Harmonised with the new E. coli K-12 exemplar review (`genes/ECOLI/` same
symbol) for the RNase E degradation module: every row now carries a vetted
quote (HAMAP-derived UniProt text, or the E. coli experimental literature
for homology support); broad parent terms entailed by an accepted specific term
in this review are TOO_GENERAL rather than KEEP_AS_NON_CORE; ancillary binding
and cofactor rows are KEEP_AS_NON_CORE. No new provider deep research was run
(no API keys available in this session).
