# ING3 review notes

Reviewed ING3 as the ING-family subunit of human NuA4 and piccolo NuA4 KAT5
histone acetyltransferase complexes. The accepted core is nuclear H3K4me3 reader
activity in NuA4 complexes that contributes to chromatin organization and
nucleosomal histone acetylation.

Falcon/perplexity deep research was unavailable in this checkout because only
the claude_code provider was installed, so this review was built manually from
the cached UniProt, GOA, PMID, Reactome and PAINT records plus the generated
PTHR10333 phylogenetic slices.

Key curation decisions:

- The PANTHER root H3K4me3 reader, nucleus and chromatin-organization rows were
  accepted.
- NuA4 histone acetyltransferase complex rows were accepted from the ING3/NuA4
  human evidence and the eumetazoan PAINT node.
- Piccolo NuA4 and the contributes_to H4 acetyltransferase row were accepted;
  direct `enables` rows for specific H4 lysine acetyltransferase activities were
  marked as over-annotated because ING3 is a non-catalytic reader subunit rather
  than KAT5 itself.
