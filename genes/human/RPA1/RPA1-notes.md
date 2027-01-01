# RPA1 review notes

## Core function synthesis

RPA1 encodes the 70 kDa DNA-binding subunit of the eukaryotic replication protein A
complex, the heterotrimeric ssDNA-binding factor also containing RPA2 and RPA3.
The 70/32/14 kDa trimer binds ssDNA in multiple engagement modes through OB-fold
DNA-binding domains distributed across the three subunits; structural work on the
trimerization core resolved the C-terminal RPA70 domain, the central RPA32 domain
and RPA14 as a three-helix assembly that participates in the multistep ssDNA-binding
mechanism [source: PMID:11927569 "The human single-stranded DNA-binding protein, replication protein A (RPA) binds DNA in at least two different modes"].

RPA1 contributes the principal high-affinity ssDNA-binding domains of the RPA
complex. A crystal structure of the central RPA70 ssDNA-binding domain bound to
DNA showed tandem subdomains around the DNA channel, while the early SV40
replication dissection found that the 70 kDa human SSB/RPA subunit bound ssDNA
and that the trimer was required for SV40 DNA replication [source: PMID:8990123 "RPA70, binds to single-stranded (ss)DNA and mediates interactions with many cellular and viral proteins."] [source: PMID:2159011 "The 70 kDa subunit was found to bind to single-stranded DNA, whereas the other subunits did not"]. Replacement
experiments in human cells separated RPA1 domain requirements for replication,
repair and checkpoints and support the same central model: RPA1 ssDNA binding is
necessary but not the only activity needed for genome maintenance [source: PMID:18469000 "RPA is composed of the following three subunits: RPA1, RPA2, and RPA3"].

The reviewed GO core should therefore focus on `GO:0003697` single-stranded DNA
binding by the `GO:0005662` DNA replication factor A complex in the nucleus. The
main biological processes downstream of the same core activity are DNA
replication, nucleotide-excision repair, homologous-recombination repair and
replication-stress checkpoint signaling; RPA-coated ssDNA is the substrate and
platform that recruits ATRIP/ATR, ETAA1 and other checkpoint factors rather than
a separate kinase or repair enzyme activity [source: Reactome:R-HSA-176187 "ATR and its binding partner ATRIP (ATR-interacting protein) sense replication fork stalling indirectly by associating with persistent ssDNA bound by RPA"].

## Telomere and G-quadruplex evidence

Human RPA directly binds and unfolds G-quadruplexes formed from a human telomeric
repeat oligonucleotide in vitro [source: PMID:16973897 "human RPA is able to bind and unfold G-quadruplex structures formed from a 21mer human telomeric sequence"].
That directly supports G-rich telomeric DNA binding for the complex. The
cellular telomere-maintenance process terms need stricter handling: the
G-quadruplex assay explains a plausible biochemical role at telomeres, while the
PMID:17959650 cell paper connects RPA localization to single-stranded telomeric
DNA accumulation in ALT-associated PML bodies.

## Interaction rows

The many GO:0005515 IPI rows record known RPA1 partners, including the core RPA2
and RPA3 subunits, WRN, BLM, PrimPol, ETAA1 and RPA4. They are useful evidence
for complex membership or regulatory recruitment, but bare protein binding is
not an informative retained molecular function when the same literature
identifies RPA as a heterotrimeric ssDNA-binding complex. The review should
remove generic `GO:0005515` rows under the protein-binding policy unless a row's
own paper supports a more specific GO binding term that should be proposed
instead.

## PTHR47165 family

UniProt places human RPA1 (P27694) in PANTHER PTHR47165/SF4. The InterPro API
slice retrieved for PTHR47165 contains only RPA1-like reviewed proteins from
eukaryotes; the official PANTHER label is the uninformative plant-style
"OS03G0429900 PROTEIN", but SF4 is the conserved RPA70/RPA1 subfamily. PAINT
places the canonical ssDNA-binding, DNA-replication, DNA-repair and RPA-complex
assertions on PTN000588618 for the conserved RPA1 branch.

## Deep research status

`just deep-research-falcon human RPA1 --fallback perplexity-lite` was attempted on
2026-12-10. Falcon failed because `agentapi` was not on `PATH`; the
Perplexity-lite fallback also failed because the installed deep-research client
reported only the `claude_code` provider as available. These notes therefore
record the manual synthesis used for this review.
