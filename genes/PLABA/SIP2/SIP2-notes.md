# PLABA SIP2 notes

## Summary

SIP2 / `PBANKA_0102900` encodes the *P. berghei* ApiAP2-family transcription
factor `A0A509ADD7` / `SIP2_PLABA`. Nishi et al. showed that endogenous
PbSIP2::GFP is expressed in early schizonts, that conditional `pbsip2`
excision allows DNA replication but arrests development immediately before the
cytokinesis/segmentation step that forms merozoites, and that the knockout
strongly downregulates rhoptry, inner membrane complex, microneme, dense-granule
and merozoite-surface genes [PMID:40117352].

Anti-GFP ChIP-seq at 24 h post-injection identified 645 reproducible PbSIP2
peaks and assigned 489 upstream targets. Most peaks carried a nearby GTGCA
motif, and recombinant DIP-seq with the tandem AP2 domains confirmed direct
GTGCA binding. The strongest in vivo targets were associated with a schizont
bipartite motif, `TGCAN4-6GTGCA`, and the highest-downregulated target class in
the knockout was rhoptry genes. SIP2 is therefore a nuclear
sequence-specific DNA-binding transcription activator for the late-schizont
merozoite-formation regulon, not merely a broad schizogony phenotype gene
[PMID:40117352].

## PANTHER and PAINT

SIP2 has a PANTHER family cross-reference to `PTHR42264`, a broad "regulatory
domain-containing protein" family that InterPro currently summarizes with no GO
terms. The small reviewed set fetched from InterPro places `SIP2_PLABA`
alongside unrelated yeast OCA5 and Dictyostelium proteins, so the candidate
family request is not to paint the whole node with a transcription-factor term;
it is to split SIP2 and its RBC-infecting apicomplexan orthologs into an
ApiAP2 family or subfamily that can be annotated to sequence-specific
DNA-binding transcription activator activity. *P. berghei* ANKA is absent from
the GO/PANTHER reference-taxon set documented in
`projects/EUKARYOTIC_PATHOGENS/iba_zero_diagnosis.md`, so terminal PLABA IBA
would also require adding `PLABA` to the PAINT export set after the family
boundary is fixed.

## Deep Research

`just deep-research-falcon PLABA SIP2 --fallback perplexity-lite` failed because
neither the Falcon provider nor the fallback Perplexity provider was available
in this checkout. The MOD-description recipe was skipped because no MOD
provider is configured for `PLABA`. This review used the fetched full text of
PMID:40117352 and the fetched Swiss-Prot entry.
