# TLE4 manual review notes

Falcon and Perplexity were unavailable for this family, so TLE4 was reviewed from the cached references plus the UniProtKB, PANTHER, and Reactome records.

TLE4 is a full-length Groucho/TLE corepressor in the same PAINT-supported clade as TLE1-3. The PAINT `PTN000850324` IBD node supports transcription corepressor activity, transcription regulator complex, nucleus, and negative regulation of canonical Wnt signaling for TLE4 as for the other long TLE paralogs. UniProtKB summarizes its interaction with LEF1, TCF7, TCF7L1, TCF7L2, PAX-family, ZNF703, and SIX-family transcription factors and its nuclear localization.

PMID:24676634 is only abstract-cached in this checkout. Its title and abstract establish altered PAX2 interaction with repressor proteins, but not a detailed TLE4 mechanism accessible enough to refine beyond the generic IPI. The review therefore removes only the bare `GO:0005515` row as uninformative, while the broader DNA-binding transcription factor binding IEA is supported by the curated UniProtKB subunit statement.

The sperm-nucleus proteomics HDA row supports the broad nucleus term as a peripheral observation. The Wnt Reactome rows support nuclear TCF/LEF promoter participation but not direct `nucleoplasm`, and the PMID:28296634 beta-catenin-TCF row is treated as an over-specific complex claim because Groucho/TLE is an OFF-state Wnt corepressor, not a stable beta-catenin-TCF activation-complex component.

Manual HPA subcellular lookup on 2026-12-08: the Human Protein Atlas TLE4 subcellular page reported `Localized to the Nucleoplasm (supported)`, summarized `Mainly localized to the nucleoplasm. In addition localized to the mitochondria`, and listed antibody HPA065357 staining as `Nucleoplasm` in BJ fibroblast, SH-SY5Y and KOLF2.1J cells.
