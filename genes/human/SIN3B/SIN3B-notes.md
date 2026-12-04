# SIN3B review notes

- Deep research: `just deep-research human SIN3B --provider perplexity` failed on 2026-12-04 because the installed deep-research client did not expose the Perplexity provider in this runtime. The review therefore uses the seeded GOA rows, the cached primary publications, the SIN3B UniProt record, Reactome event caches, and the PTHR12346 family metadata rather than a provider-generated synthesis.
- PANTHER family: PTHR12346 is a two-member human SIN3 family with SIN3B in `PTHR12346:SF1` and SIN3A in `PTHR12346:SF2`. `just paint-losses human SIN3B` reported no IRD or IKR losses on the O75182 lineage.
- Core function: SIN3B is a nuclear Sin3-HDAC scaffold and transcriptional corepressor, with direct support for a SIN3B complex containing HDAC1/2, PHF12 and MORF4L1 and for MYC-family transcription-factor binding.
- Localization rows: broad nucleus/chromatin rows were kept, while electronic mouse chromosome, sex-body, autosome and cytoplasm transfers were marked as over-annotations because the cached human SIN3B sources do not establish those narrow compartments.
- Binding rows: the generic `GO:0005515` rows were removed under the protein-binding policy except for the MYC row from PMID:24951594, where the cited paper supports refinement to RNA polymerase II-specific DNA-binding transcription factor binding.
