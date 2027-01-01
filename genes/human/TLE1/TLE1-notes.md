# TLE1 manual review notes

Falcon and Perplexity were unavailable for this family, so the review was assembled from the cached GOA-seeded references, the UniProtKB record, the PTHR10814 PAINT snapshot, and the cached Reactome events.

TLE1 is one of the full-length human Groucho/TLE transcriptional corepressors. The PTHR10814 PAINT node `PTN000850324` places nucleus, transcription regulator complex, transcription corepressor activity, and negative regulation of canonical Wnt signaling pathway on the ancestral metazoan Groucho/TLE node inherited by human TLE1-4 and the more divergent TLE6. For TLE1 the placement is consistent with direct human work: PMID:10748198 reports that TLE proteins, including TLE1, associate with the FOXA2/HNF3beta C-terminal domain and repress FOXA2-mediated transactivation; PMID:9751710 reports direct TLE1 interactions with AML1/RUNX1 and LEF-1 and inhibition of LEF-1/beta-catenin transcription; PMID:8687460 reports the HES1 WRPW-motif interaction.

The generic `GO:0005515 protein binding` IPI rows were treated as non-informative even when the interaction itself is real. Rows with FOXA2, RUNX1/LEF1, HES1, FOXG1, SIRT1, histone H4, and NOD2 point to transcription-factor or chromatin regulatory complexes and can be represented more informatively by `GO:0140297 DNA-binding transcription factor binding`, `GO:0042802 identical protein binding`, or by pathway/process rows. Large interactome-only partners were left as bare protein-binding removals.

The Wnt/TCF Reactome events are good support for a nuclear Wnt promoter corepressor role, but several GOA TAS rows assert the more specific `nucleoplasm` location from those events. The event summaries place TLE at TCF/LEF-bound Wnt promoters and do not themselves distinguish nucleoplasm from the broader nucleus, so the review accepts the Wnt corepressor biology without treating every Reactome event as direct nucleoplasm evidence.

Manual HPA subcellular lookup on 2026-12-08: the Human Protein Atlas TLE1 subcellular page reported `Localized to the Nucleoplasm (supported)`, summarized `Localized to the nucleoplasm`, and listed antibody HPA071396 staining as `Nucleoplasm` in A-549 cells.

PMID:22952044 establishes a peripheral anoikis role in mammary epithelial and breast cancer cells: TLE1 promotes anoikis resistance and Bit1 causes cytoplasmic translocation and degradation of nuclear TLE1 during anoikis. That supports a contextual anti-anoikis process, not a generic positive-regulation-of-gene-expression core role.
