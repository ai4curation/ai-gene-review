# cheY (PP_4340, Q88EW2) notes

## 2026-11-03 re-review
- Deep research: `just deep-research PSEPK cheY --provider perplexity` failed (provider 'perplexity' not available); `just mod-description-deep-research` skipped (no MOD provider configured for PSEPK). Existing falcon report used; every falcon quote was checked as a verbatim substring.
- UniProt quotes now cite the local flat file (file:PSEPK/cheY/cheY-uniprot.txt). ARBA-only, imported (ECO:0000313), DE-name and DR GO lines are not used as support.
- Earlier version had paraphrased supporting_text attributed to abstract-only PMIDs 36287825 and 25100612, and a non-verbatim falcon quote; all replaced.
- Evidence: P. putida CheA transfers phosphate to CheY in vitro [source: PMID:40197389 "The addition of CheY to phosphorylated CheA led to a labeling of CheY and a reduction in the phospholabeling of CheA"]; CheY co-purifies with CheA [source: PMID:40197389 "the response regulator CheY and the phosphatase CheZ (two proteins known to be associated with CheA) also showed high Log2(fold change) values"]. PROSITE REC domain 2-119 and 4-aspartylphosphate Asp52 (PROSITE-ProRule).
- Added NEW GO:0000156 phosphorelay response regulator activity (IC, PMID:40197389; locus tag of the assayed CheY not stated in the text, so not IDA) and NEW GO:0006935 chemotaxis (IC; cluster with cheA2, whose mutant is non-chemotactic [source: PMID:30761113 "mutation of cheA2 abolished chemotaxis"]). No KT2440 cheY mutant exists (knowledge gap; see suggested experiments).
- GO:0000160 ACCEPT; GO:0005737 ACCEPT (no cytosol row; UniProt location is ARBA-only so support is falcon synthesis plus the He 2025 description). Status COMPLETE.


## Taxon/module audit, 2026-11-06

The target remains PP_4340/Q88EW2, supported by REC architecture and cheYZA neighborhood. Official supplement names CheY as a pull-down hit but gives no accession or CheY expression construct/primers. Keep inherited IC rows; do not upgrade this exact target to IDA. Motor-switch participation is well grounded by family mechanism, while direct docking to KT2440 FliN is unmeasured and the 2024 Salmonella structure cautions against assuming universal FliN contact.

Source anchor: [source: PMID:40197389 "The addition of CheY to phosphorylated CheA led to a labeling of CheY and a reduction in the phospholabeling of CheA"]

All existing annotations were reassessed. Machine annotation fields, inherited NEW rows, UniProt/GOA files and provider reports were preserved. No new annotation rows were added; unchanged actions reflect retained biological judgments, not skipped review. Existing provider/manual research was consulted; this focused audit creates no provider-authored report. Current ontology definitions and primary literature take precedence over module completeness.

## 2026-12-17 calibration evidence audit

All four annotation decisions are retained: phosphorelay signaling and cytoplasm are ACCEPT; response-regulator activity and chemotaxis remain the inherited NEW/IC proposals. CheY is a receiver-only chemotaxis output, not a DNA-binding TF. No DNA target or transcriptional sign is assigned.

The retained [PMID:36287825](https://pmc.ncbi.nlm.nih.gov/articles/PMC10656745/) cache now contains full text. It explicitly names PP_4340 and reports CheA identification in a photocrosslinked CheY sample. This independently establishes the locus and the native interaction context. Abundant crosslinking hits and the McpQ hit are not a verified direct-target inventory. The independent 2025 paper [PMID:40197389](https://pmc.ncbi.nlm.nih.gov/articles/PMC11978298/) supports CheA-to-CheY phosphate transfer, but its CheY construct remains unresolved. Its authors are not the same group as the 2022 paper; shared surname He does not establish common provenance. Its FliM/FliN passage describes background mechanism rather than PP_4340 motor-binding experiments. No IDA upgrade is made.

[PMID:38095456](https://pmc.ncbi.nlm.nih.gov/articles/PMC10807428/) includes a P. putida cheY mutant with impaired chemotaxis, swimming assays and microscopy. Its main text does not name KT2440/KT2442 or PP_4340. Supplementary Table S1, needed to resolve strain and allele identity, remained inaccessible. The older categorical no-mutant claim above is therefore superseded by an unresolved identity question; it is not grounds for a PP_4340-specific IMP annotation. No plasmid-transfer function is assigned to CheY.

The current provider report cites the correct 2022 and 2015 DOIs and contains neither of the wrong PMIDs previously attributed to it in the YAML. Those unsupported source-error accusations are withdrawn from the curated assessments. This corrects the review, not the preserved provider artifact. FEBA retrieval was attempted but no local or downloadable source was available; no fitness inference follows.
