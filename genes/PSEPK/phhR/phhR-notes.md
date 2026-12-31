# PhhR evidence notes

## Scope and primary sources — 2026-12-23 UTC

Q88EH4 / PP_4489 is the KT2440 NtrC/TyrR-family regulator PhhR (UniProt names it after E. coli TyrR). It has ACT and PAS regions, a sigma-54 interaction (AAA+) domain with predicted ATP-binding motifs at 235–242 and 299–308, and a C-terminal TyrR-type HTH (NCBIfam TIGR04381).

The primary papers come from the Ramos laboratory and are cached as abstracts only:

- [source: PMID:17217960 "Expression of the phhA promoter is mediated by the phhR gene product in the presence of L-phenylalanine or L-tyrosine"]. PhhR binds two upstream phhA sites, measured by ITC, [source: PMID:17217960 "binding stoichiometry is of a dimer per binding site"], and [source: PMID:17217960 "Both target sequences are sine qua non requirements for transcription"]. Activation uses sigma-70, not sigma-54.
- [source: PMID:19781550 "it is a dual regulatory protein"]. It activates further promoters: [source: PMID:19781550 "PhhR activates transcription from both the PP2827 and PP2078 promoters regardless of the absence or presence of aromatic amino acids"]. It represses others: [source: PMID:19781550 "PhhR represses transcription from its own promoter and the promoter of the paaY gene by steric hindrance"].
- [source: PMID:20050871 "PhhR is a global regulator responsible for the activation of genes essential for phenylalanine degradation"]. Also [source: PMID:20050871 "the PhhR regulon also includes genes involved in the biosynthesis of aromatic amino acids that are repressed in the presence of phenylalanine"].
- [source: PMID:22081386 "the specific regulator PhhR acts as an enhancer protein that binds to two distant upstream sites"]. Crp/cAMP co-binds at phhA.

The abstracts say "P. putida" without naming the strain. CollecTF anchored the IPI/IMP rows to the KT2440 genome (NC_002947.3), and the review treats them as KT2440 evidence on that basis.

[PMID:8939433](https://pubmed.ncbi.nlm.nih.gov/8939433/) is the P. aeruginosa ortholog paper. There, activation needed rpoN and so used a sigma-54 promoter. It is background only.

## Review decisions

- **Binding, activator and protein-DNA complex rows (CollecTF IPI/IMP):** ACCEPT. The sites sit upstream of the -35 element, so GO:0000976 is the right level and the core-promoter child is not warranted. The GO:0032993 rows follow the PcaR precedent: the DNA-containing promoter assembly meets the definition.
- **Negative regulation:** NEW, TAS to PMID:19781550. The cached text shows the authors' statement but not the assay, so there is an open full-text request, and no repressor MF is proposed.
- **ATP binding:** KEEP_AS_NON_CORE. The motifs are complete, but no ATP assay exists and sigma-70 activation may not need ATPase.
- **Nucleotide binding:** TOO_GENERAL beside ATP binding.
- **GO:0006351 DNA-templated transcription:** MARK_AS_OVER_ANNOTATED.
- **Cytoplasm:** KEEP_AS_NON_CORE. This is a prokaryote, so the term stays informative.

## Research availability

On 2026-12-23 UTC, `just deep-research PSEPK phhR --provider perplexity` failed. Perplexity is not available in this environment ("Provider 'perplexity' not available. Available: asta, openscientist, claude_code"). No provider report was created or substituted. The review rests on the primary abstracts above and PubMed metadata.
