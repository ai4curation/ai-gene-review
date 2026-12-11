# eIF2alpha notes

## Evidence summary

`eIF2alpha` (`A0A509AJP9`, `PBANKA_0212100`) is the reviewed
_Plasmodium berghei_ eukaryotic translation initiation factor 2 alpha subunit.
The seeded rows are all family or domain inferences for conserved eIF2alpha
activities, except for the direct `GO:0010494` stress-granule row from
PMID:20584882 and the ARBA/SubCell row that maps the same curated location.

PMID:20584882 is full text in the cache and is the direct _P. berghei_ evidence
for the stress-granule row. Zhang et al. used a phospho-eIF2alpha antibody in
sporozoites, found the signal enriched in wild-type salivary-gland sporozoites
and absent from `PbeIK2(-)` salivary-gland sporozoites, then showed that
phospho-eIF2alpha and PABP granules were present in wild type and absent in the
`PbeIK2(-)` control. The eIF2alpha substrate was not mutated in this paper, so
the latency, protein-synthesis and infectivity phenotypes are evidence about
the eIK2 kinase and not direct evidence for a new biological-process row on
eIF2alpha.

PMID:22355110 is abstract-only in the cache. Its abstract supports the broader
statement that phosphorylation of the regulatory Ser-59 on Plasmodium
eIF2alpha is essential for completion of the erythrocytic cycle, but this review
does not quote the uncached mutagenesis details.

This round considered a `NEW` `GO:0032057` row for Ser-59-phosphorylated
eIF2alpha inhibition of eIF2B. The row was not added because the cached
PMID:22355110 record is abstract-only and the direct _P. berghei_ Ser-59
mutagenesis evidence has not been read from the full text. The substrate-side
mechanism is instead recorded as a knowledge gap and question for follow-up once
the full paper or an equivalent direct parasite eIF2B-binding assay is
available.

## PANTHER and PAINT

The cached 2026_04 Swiss-Prot record maps `A0A509AJP9` to `PTHR10602:SF0`,
`EUKARYOTIC TRANSLATION INITIATION FACTOR 2 SUBUNIT 1`. Current PAINT rows in
`interpro/panther/PTHR10602/PTHR10602-paint.tsv` place
`GO:0003743`, `GO:0043022`, `GO:0006413`, `GO:0005850` and `GO:0033290` on
conserved eIF2alpha nodes, matching the TreeGrafter rows that QuickGO returns
for _P. berghei_.

`just paint-losses PLABA eIF2alpha` reports:

> PTHR10602: A0A509AJP9 is not a leaf of this tree; losses not checked.

No loss row blocks the conserved eIF2alpha functions, but PLABA is still absent
from the GO/PANTHER terminal IBA export set described in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`. The candidate PAINT
follow-up is to add `A0A509AJP9` as a PTHR10602 leaf and include PLABA in the
terminal IBA export so these existing PAINT nodes can propagate as IBA rows.

## Research log

- 2026-12-10: `just deep-research-falcon PLABA eIF2alpha --fallback
  perplexity-lite` failed before writing a provider report. Falcon was
  unavailable and the fallback Perplexity provider was also unavailable in this
  checkout.
