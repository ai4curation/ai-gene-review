# PLABA PALM notes

## Summary

PALM / `PBANKA_0101100` encodes the reviewed *P. berghei* apicoplast protein
`A0A509AEG2` / `PALM_PLABA`. The UniProtKB entry predicts a cleaved 1-22 signal
peptide and curates direct experimental apicoplast localization from
PMID:21848587.

The local PMID:21848587 cache is abstract-only after the PMC fetch hit HTTP 429,
so this review quotes only the abstract and UniProt's curated CC/FUNCTION and
CC/SUBCELLULAR LOCATION text. The abstract directly supports the core phenotype:
targeted `palm` deletion allowed most life-cycle development but severely
impaired release of liver merozoites into blood, final merozoite segregation and
establishment of blood-stage infection.

The exact molecular activity of PALM is still dark. The cached abstract reports
normal apicoplast morphology in `palm` knockout mutants and places PALM in the
final steps of hepatic merozoite formation, but does not identify a substrate,
binding partner or structural mechanism.

## PANTHER and PAINT

PALM has no PANTHER cross-reference in its UniProtKB record, and
`just fetch-gene PLABA PALM` reported:

> No PANTHER family found in UniProt data

That makes PALM a PANTHER family-coverage gap rather than a terminal PAINT
propagation gap. The candidate PAINT request is to first add a
Plasmodium-specific PALM family for the orthologous apicoplast proteins and then
curate the apicoplast localization and hepatic merozoite formation once
*P. berghei* is added to the GO/PANTHER export set.
