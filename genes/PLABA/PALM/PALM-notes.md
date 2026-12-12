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

## GO term search

On 2026-12-12 I searched the cached GO OAK adapter for a term specific enough
for final liver-stage merozoite formation. `runoak -i sqlite:obo:go search
merozoite` and `runoak -i sqlite:obo:go search "liver merozoite"` returned no
hits. As a positive control, `runoak -i sqlite:obo:go search schizogony`
returned `GO:0020014` / `schizogony`, but that term is the generic multiple
fission cell division program and is not restricted to host liver-stage
merozoite formation.

The same OAK snapshot returned only nine nodes from `runoak -i sqlite:obo:go
descendants GO:0044114`: `GO:0044114` / `development of symbiont in host`, the
regulation children `GO:0044127` and `GO:0044129`, the dormancy children
`GO:0085014`, `GO:0085015` and `GO:0085016`, and the trypanosomatid
differentiation terms `GO:0120310` / `amastigogenesis`, `GO:0120324` /
`procyclogenesis` and `GO:0140384` / `metacyclogenesis`. None captures hepatic
Plasmodium merozoite formation.

## PANTHER and PAINT

PALM has no PANTHER cross-reference in its UniProtKB record, and
`just fetch-gene PLABA PALM` reported:

> No PANTHER family found in UniProt data

That makes PALM a PANTHER family-coverage gap rather than a terminal PAINT
propagation gap. The candidate PAINT request is to first add a
Plasmodium-specific PALM family for the orthologous apicoplast proteins and then
curate the apicoplast localization and hepatic merozoite formation once
*P. berghei* is added to the GO/PANTHER export set.
