# PLABA AP2-Z notes

## Summary

AP2-Z / `PBANKA_0612400` encodes the *P. berghei* ApiAP2-family
transcription factor `A0A509AJL3` / `AP2Z_PLABA`. The locus was found in an
AP2-G target-gene screen as `ap2r-1`; disruption of the two AP2-related target
genes from that screen arrested ookinete development, and Nishi et al. later
renamed `ap2r-1` to `AP2-Z` after showing that it is a zygote ApiAP2 factor
[PMID:34119684; PMID:35947628].

Nishi et al. showed that AP2-Z is under translational repression in female
gametocytes and then appears in zygote nuclei at about 4-6 h of ookinete
culture. ChIP-seq of AP2-Z::GFP at 6 h produced 1,110 reproducible peaks,
assigned AP2-Z binding upstream of 516 genes, and recovered a
5'-[TC][AC]TG[AT]AC[AG]-3'-like ApiAP2-family motif near peak summits. RNA-seq
of `ap2-z` knockout zygotes showed a mixed but predominantly activating effect
on target transcription, and the mutants arrested as retorts instead of
forming mature ookinetes [PMID:35947628].

The existing `GO:0003677` DNA binding row is therefore correct but less
specific than the evidence: AP2-Z is a zygote sequence-specific DNA-binding
transcription factor, so `GO:0000977` and `GO:0000981` are better
molecular-function terms. Likewise, the `GO:0006351` DNA-templated
transcription row should be refined to `GO:0045944` positive regulation of
transcription by RNA polymerase II: AP2-Z direct targets are enriched among
genes downregulated in `ap2-z` mutants even though the mutant transcriptome also
has upregulated genes, and AP2-Z is not the polymerase machinery that directly
synthesizes RNA. The nucleus, chromatin and development-of-symbiont rows match
the localization, ChIP-seq and knockout data [PMID:35947628].

## PANTHER and PAINT

AP2-Z has an experimentally characterized ApiAP2 domain in UniProtKB but no
PANTHER cross-reference in the 2026_05 Swiss-Prot record. The candidate PAINT
follow-up is to add an ApiAP2 AP2-Z family containing Plasmodium and related
apicomplexan orthologs, then annotate the AP2-Z node to
`GO:0000981` DNA-binding transcription factor activity, RNA polymerase
II-specific, `GO:0045944` positive regulation of transcription by RNA
polymerase II and the Plasmodium ookinete-development process represented by
`GO:0044114` development of symbiont in host. *P. berghei* ANKA is absent from
the GO/PANTHER reference-taxon set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`, so PLABA terminal IBAs
would also require adding `PLABA` to the PAINT export set after a family
exists.

## Deep Research

`just deep-research-falcon PLABA AP2-Z --fallback perplexity-lite` failed
because neither the Falcon provider nor the fallback Perplexity provider was
available in this checkout. This review used the cached full text of
PMID:35947628, the abstract-only cached PMID:34119684 record and the fetched
Swiss-Prot entry instead.
