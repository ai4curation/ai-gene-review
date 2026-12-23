# E2F3 notes

## 2026-12-12 annotation review

- Provider deep research was unavailable in this runtime, so this review used cached PMID files, Reactome event summaries, the UniProt flat file, `E2F3-phylo.yaml`, PTHR12081 PAINT context, and the completed E2F1/E2F7/E2F8 reviews as family context.
- Core function: canonical DP-dependent nuclear/chromatin E2F transcriptional activator. The early E2F2/E2F3 cloning paper directly supports E2F-site DNA binding, RB1 binding and E2F-responsive transcriptional activation, while the E2F/DP paper supports DP-family heterodimerization and activator activity.
- Accepted the four PTHR12081 root IBAs for `GO:0000978`, `GO:0000981`, `GO:0006357` and `GO:0090575`; `E2F3-phylo.yaml` places E2F3 on the canonical branch below the root, and E2F3 is itself a seed for the Pol II transcription-factor, Pol II transcription-regulation and Pol II transcription-regulator-complex rows.
- Kept the UniProt and Reactome nuclear/nucleoplasm rows that had cached support. The HPA `GO_REF:0000052` nucleoplasm row and the TFDP3 protein-import row remained `UNDECIDED` because their exact assays were not present in the cached source text.
- Refined generic DNA-binding and transcription-factor rows to the Pol II-specific E2F terms where the row evidence supported that specificity, and marked root parents such as `DNA binding`, `transcription regulator complex` and `regulation of DNA-templated transcription` as too general.
- Treated HELLS as a real E2F3 co-regulator from PMID:22157815 but removed the bare `GO:0005515` HELLS protein-binding row as uninformative. The RB1 rows were refined to `GO:0001222` transcription corepressor binding with E2F3 `CC:SUBUNIT` support, while remaining non-RB generic interaction rows from inaccessible or supplemental interaction evidence were removed under the protein-binding policy rather than treated as evidence for a more specific E2F3 activity.
- Marked the adipocyte-proliferation transfers and the miR-210 pulmonary-artery smooth-muscle apoptosis row `MARK_AS_OVER_ANNOTATED`: both reflect context-specific or miRNA-mediated phenotypes, not a direct core E2F3 process.
