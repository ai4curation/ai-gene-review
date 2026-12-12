# PIAS4 curation notes

## Scope

Remote deep-research providers failed in this checkout, so I used UniProt, the existing
PTHR10782 review, PIAS1 as the closest curated paralog, Reactome, and the PIAS4 GOA papers.

## Functional synthesis

PIAS4/PIASy is a nuclear SP-RING SUMO E3 ligase and transcriptional coregulator. Its early
papers showed two separable coregulator mechanisms: it binds activated STAT1 and represses
STAT1-mediated activation through an LXXLL-dependent corepressor function [PMID:11248056],
and it binds LEF1, stimulates LEF1 SUMOylation in a reconstituted in vitro system, and
sequesters LEF1 into nuclear bodies [PMID:11731474].

PIAS4 is also a SUMO E3 in DNA-damage responses. It SUMOylates HERC2 and RNF168 at DSBs,
promoting RNF8/HERC2/RNF168 ubiquitin signalling [PMID:22508508], and SUMOylates TIP60 and
ALKBH5 in later DNA-repair and oxidative-stress studies. These DDR activities are still
instances of its core SUMO ligase activity; only rows that describe a direct PIAS4-catalysed
step are kept as core.

PIAS4 has several ubiquitin-ligase annotations from UniProt. Those papers support PIAS4 as an
E3 for SUMO, not ubiquitin: the cached abstracts for CEBPA, c-Myb, TCF4, DJ-1, HERC2/RNF168,
TIP60, ALKBH5 and PARP1 all describe PIASy/PIAS4-mediated SUMOylation. I therefore treat
`GO:0061630 ubiquitin protein ligase activity` as an electronic/curation error despite the EC
cross-reference.

Major row-level decisions:

- The vertebrate PIAS-clade IBA rows agree with `PTHR10782-review.yaml`.
- Bare protein-binding rows from binary interactome screens are removed; they do not assert a
  useful molecular function beyond "binds a protein".
- Reactome nucleoplasm and SUMO-transferase rows are kept where the event cache names PIAS4 as
  a SUMO E3 in the reaction.
- Broad stress-response, vitamin-D metabolism and keratinocyte-apoptosis rows are treated as
  pathway consequences rather than direct PIAS4 participation.
