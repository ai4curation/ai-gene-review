# Q8I4Z1/PfDOC2 curation notes

## Review provenance

`just deep-research-falcon PLAF7 Q8I4Z1 --fallback perplexity-lite` failed
because neither the Falcon nor Perplexity provider was available in this
environment; no `Q8I4Z1-deep-research-*.md` file was generated. This review is
a manual literature review based on the cached UniProt record, the GOA seed,
and the two abstract-only primary papers cited by GeneDB and UniProt.

## Evidence summary

Q8I4Z1 is the reviewed 1846 aa PF3D7_1243900 product, named PfDOC2 or
PfDOC2.1 by the two primary papers. UniProt records a single C2 domain
(`497..623`), long low-complexity/coiled-coil C-terminal regions and a PANTHER
assignment to `PTHR46436:SF2`, which is labelled as a CEP76 family rather than
as an apicomplexan DOC2 family.

Farrell et al. 2012 (`PMID:22246776`) is abstract-only here. The abstract
states that a P. falciparum conditional allele of the gene orthologous to
Toxoplasma DOC2.1 was defective in microneme secretion and chiefly impaired
invasion:
[source: PMID:22246776 "A conditional allele of the orthologous gene engineered into Plasmodium falciparum was also defective in microneme secretion"]
[source: PMID:22246776 "However, the major effect was on invasion, suggesting that microneme secretion is dispensable for Plasmodium egress"].
That supports a `GO:0017156 calcium-ion regulated exocytosis` row and refining
the existing broad `GO:0044409 symbiont entry into host` row to `GO:0085017
entry into host cell by a symbiont-containing vacuole`.

Jean et al. 2014 (`PMID:24992295`) is also abstract-only. Its abstract supports
the existing calcium-dependent phospholipid binding row:
[source: PMID:24992295 "In summary, we show that PfDOC2 is a calcium lipid-binding protein of the protein kinase C type of DOC2 proteins"].
The same abstract supports generic membrane association
[source: PMID:24992295 "Here, we report that PfDOC2 is expressed throughout the erythrocytic cycle and demonstrate that it is associated with membrane fractions"]
but does not expose enough detail to decide whether GeneDB's
`GO:0020002 host cell plasma membrane` or `GO:0031410 cytoplasmic vesicle` rows
are accurate. I left those two rows `UNDECIDED` pending the full paper rather
than second-guessing the full-text GeneDB curation from a short abstract.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005544 calcium-dependent phospholipid binding` | `ACCEPT` | The 2014 abstract directly states that PfDOC2 is a calcium lipid-binding protein. |
| `GO:0016020 membrane` | `KEEP_AS_NON_CORE` | UniProt's peripheral-membrane statement maps faithfully to this generic membrane term and agrees with the 2014 abstract, but it does not resolve the parasite membrane compartment that is core for PfDOC2-mediated microneme secretion. |
| `GO:0020002 host cell plasma membrane` | `UNDECIDED` | The local 2014 cache is abstract-only and does not show the host-cell localization data. |
| `GO:0031410 cytoplasmic vesicle` | `UNDECIDED` | The local 2014 cache is abstract-only; UniProt notes punctate vesicle-like localization from the 2012 work but that is not the direct GeneDB row. |
| `GO:0044409 symbiont entry into host` | `MODIFY` to `GO:0085017` | The P. falciparum conditional allele primarily impaired merozoite invasion of erythrocytes, the vacuole-forming host-cell entry event. |
| `GO:0017156 calcium-ion regulated exocytosis` | `NEW` | The P. falciparum conditional allele was defective in calcium-dependent microneme secretion. |

## PANTHER and PAINT note

Q8I4Z1 is assigned to PANTHER `PTHR46436:SF2`, but current QuickGO exports no
IBA row for this PLAF7 entry. `just paint-losses PLAF7 Q8I4Z1` reported no IRD
or IKR losses on this lineage. The current family assignment is labelled around
centrosomal protein CEP76, so the conservative PAINT request is to inspect
whether PTHR46436 contains a defensible apicomplexan DOC2 clade before placing
PfDOC2's calcium/phospholipid binding and microneme exocytosis functions.
