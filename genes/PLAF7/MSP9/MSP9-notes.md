# MSP9 curation notes

## Review provenance

`just deep-research-falcon PLAF7 MSP9 --fallback perplexity-lite` failed
because neither the Falcon nor Perplexity provider was available in this
environment; no `MSP9-deep-research-*.md` file was generated. This review is a
manual literature review based on the seeded GOA rows, the cached UniProt
record, abstract-only local primary-paper caches, PMC/ASM checks for the two
GeneDB localization papers, and the earlier PLAF7 MSP1 review's summary of the
shared MSP1-MSP9 Band 3 literature.

## Evidence summary

MSP9/ABRA is the 743 aa PF3D7_1228600 product. UniProt records a predicted
N-terminal signal peptide but no transmembrane helix or GPI-anchor signal, and
curates the protein as secreted and peripherally membrane associated.

All five primary sources used here are abstract-only in the local cache. The
two MSP9 Band 3-binding abstracts are still direct enough to identify the host
erythrocyte receptor-binding molecular function:

- Kushwaha et al. 2002 reports that ABRA localizes in the parasitophorous
  vacuole, associates with the merozoite surface at schizont rupture, and binds
  Band 3 through its N-terminus [source: PMID:12076769 "In addition to the recombinant fragments, native ABRA derived from the P. falciparum-infected erythrocytes also showed binding to band 3 protein"].
- Li et al. 2004 independently found two MSP9 regions that bind the 5ABC region
  and intact erythrocytes, soluble 5ABC inhibited the interaction, and the same
  two MSP9 fragments blocked reinvasion [source: PMID:14630931 "Native MSP9 as well as recombinant polypeptides derived from two regions of MSP9 (MSP9/Delta1 and MSP9/Delta2) interacted with both 5ABC and intact erythrocytes"].
- Paul et al. 2018 placed MSP9 in a MSP1 p38/p42 complex and found that MSP9
  and MSP6 bound human erythrocytes [source: PMID:29511044 "Among the proteins of MSP-1 complex, PfMSP-6 and PfMSP-9 bound to human erythrocytes"].

The two seeded GeneDB rows rest on papers whose cached abstracts do not expose
the complete localization experiments, so their figure/results text is not
quoted in YAML `supporting_text`. Their PMC/ASM full texts were checked:
Sharma et al. 1998 used anti-ABRA peptide immunofluorescence to label
trophozoites, the parasitophorous vacuole or tubovesicular network, and
mature-schizont merozoites, while Kadekoppala et al. 2008 compared the
anti-MSP9 immunofluorescence pattern in MSP7-null and parental schizonts. The
YAML rows cite the direct Kushwaha parasitophorous-vacuole abstract, the local
Kadekoppala abstract, and UniProt's curated cell-membrane, extracellular-side
and parasitophorous-vacuole-lumen statements rather than quoting uncached
full-text results.

## Annotation decisions

| Term | Decision | Notes |
| --- | --- | --- |
| `GO:0005576 extracellular region` | `ACCEPT` | MSP9 is secreted, surface exposed and part of host-erythrocyte-binding complexes. |
| `GO:0005886 plasma membrane` | `ACCEPT` | The protein is not a transmembrane protein, but the cell-membrane/surface row is correct for the peripheral MSP9 pool on the merozoite surface. |
| `GO:0016020 membrane` | `TOO_GENERAL` | The direct Kadekoppala et al. imaging details support membrane association, but the generic membrane term is entailed by the plasma-membrane and external-side rows. |
| `GO:0020003 symbiont-containing vacuole` | `ACCEPT` | Broad but true for the parasitophorous-vacuole pool; no more precise child term for the P. falciparum vacuolar-space lumen was available in the local GO cache. |
| `GO:0009897 external side of plasma membrane` | `NEW` | MSP9 is secreted and peripherally associates with the outside of the merozoite surface at schizont rupture. |
| `GO:0046789 host cell surface receptor binding` | `NEW` | Native and recombinant MSP9/ABRA bind the host erythrocyte Band 3/5ABC receptor. |
| `GO:0044650 adhesion of symbiont to host cell` | `NEW` | MSP9 itself binds intact erythrocytes and 5ABC/Band 3 during merozoite-to-erythrocyte adhesion. |

## PANTHER and PAINT note

MSP9 is assigned to `PTHR13275:SF4`, but `just paint-losses PLAF7 MSP9`
reported that `Q8I5D2` is not a leaf in the local `PTHR13275` PAINT tree, so
no IRD or IKR loss can be checked. The family label is centered on VPS72/YL-1
chromatin proteins rather than Plasmodium MSP9/ABRA surface proteins; the
candidate PAINT request is to review whether the MSP9 placement is spurious or
should become a dedicated apicomplexan MSP9 family before any host-receptor
binding or surface-localization term is painted.
