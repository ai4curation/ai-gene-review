# RARB review notes

## Deep research attempts

- 2026-11-30: `just deep-research human RARB --provider perplexity` could not run because the local `deep-research-client` exposed only the `claude_code` provider.
- 2026-11-30: `just deep-research human RARB --provider claude-code` also failed immediately because the `deep-research-client` Claude Code provider was not logged in.

## Curation notes

- 2026-12-01: RARB was reviewed as the RAR-beta member of PTHR24085 together with RARG. The core function was kept at retinoic-acid nuclear receptor activity in a RAR/RXR complex because cached primary evidence shows the RARB promoter itself contains a proximal retinoic-acid response element and that retinoic acid transcriptionally up-regulates the RARB gene [source: PMID:2153268 "the retinoic acid receptor beta gene is transcriptionally up-regulated by retinoic acid"].
- The two GO:0005737 cytoplasm rows were scoped to UniProt isoform Beta-4 (P10826-3), because UniProt records nuclear localization for Beta-1 and Beta-2 but cytoplasmic localization for Beta-4 [source: file:human/RARB/RARB-uniprot.txt "SUBCELLULAR LOCATION: [Isoform Beta-4]: Cytoplasm."].
- RARB is not only a generic retinoid receptor: its disease section links the gene to MCOPS12 with microphthalmia/anophthalmia plus diaphragmatic, pulmonary and cardiac features [source: file:human/RARB/RARB-uniprot.txt "MCOPS12 patients manifest variable features, including diaphragmatic hernia, pulmonary hypoplasia, and cardiac abnormalities."]. The MCOPS12 primary papers and RARB promoter-hypermethylation literature were not cached in this first pass, so no new annotation was proposed from them.
