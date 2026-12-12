# MAL1 review notes

## Automated and manual research

`just deep-research ANOGA MAL1 --provider perplexity` was attempted on
2026-12-11, but this checkout only exposed `claude_code` as a provider and the
Perplexity request failed before writing a deep-research file. I therefore
curated MAL1 from the seeded UniProt/GOA files, the GOA-cited abstract-only
PMID:17913537 cache, the full-text PMID:38428508 cache, and the local
PTHR10357 PAINT files.

## Direct Anopheles evidence

Williams et al. 2024 is the direct functional paper for Q7PYT9/AnGluc. The
authors expressed recombinant AnGluc, detected the native protein in duplicate
Anopheles saliva samples by mass spectrometry, confirmed alpha-glucosidase
secretion into saliva by ELISA with AnGluc-specific polyclonal antibodies, and
measured recombinant AnGluc sucrose hydrolysis. The endpoint sucrose assay gave
419.51 +/- 23.57 U/mg for AnGluc, and the Michaelis-Menten assay reported a Km
of 20.4 +/- 7.4 mM for sucrose.

PMID:17913537 is cached as an abstract only. The abstract says the authors ran a
proteomic and immunoproteomic analysis of Anopheles and Aedes saliva and
identified salivary antigens recognized after mosquito exposure, but the cached
text does not show the Q7PYT9 peptide or spot assignment underlying UniProt's
IDA extracellular-region row. I retained that row because PMID:38428508 now
directly establishes AnGluc in mosquito saliva.

## PTHR10357 PAINT context

Q7PYT9 is a PTHR10357:SF233 MALTASE A1 member together with Aedes MAL1/P13080,
Culex MAL1/B0XAA1 and Drosophila Mal-A1/P07190. The only current GO:0004558 IBD
rows in PTHR10357 are at bacterial SF210 and Dikarya branches, not at or above
the dipteran MALTASE A1 branch that contains An. gambiae MAL1/Q7PYT9.

The PTHR10357 family review already records an UNRESOLVED Eumetazoa-wide IRD to
GO:0009313 oligosaccharide catabolic process at PTN000820349 because that node
includes presumed catalytic insect, nematode and cnidarian GH13
alpha-glucosidases. The direct sucrose hydrolase data for AnGluc, AeGluc and
CxGluc now support PAINT follow-up for the MALTASE A1 branch, at least for
sucrose alpha-glucosidase activity and sucrose catabolism; alpha-1,4-specific
propagation would need assays with maltose, maltotriose or longer
alpha-1,4-linked substrates from SF233 members.
