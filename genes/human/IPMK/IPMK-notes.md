# IPMK notes

- Automated deep research gap: `just deep-research-perplexity-lite human IPMK` failed because only the `claude_code` provider is available in this environment. This review was curated manually from the fetched UniProt, GOA, PANTHER, Reactome and publication caches.
- Core function: PMID:12027805 reports that human IPMK phosphorylates Ins(1,4,5)P3 at positions 3 and 6 up to Ins(1,3,4,5,6)P5 and is predominantly nuclear; PMID:12223481 shows the recombinant human enzyme prefers Ins(1,3,4,6)P4 and makes Ins(1,3,4,5,6)P5.
- Human Protein Atlas v26 reports this IPMK ICC/IF cell-expression summary: "Mainly localized to the nucleoplasm. In addition localized to the basal body."
- PIP2 activity: PMID:28882892 has an abstract-only structural study rationalizing both Ins(1,4,5)P3 3-kinase and PtdIns(4,5)P2 3-kinase activities. PMID:30420721 has full text and compares wild-type human IPMK PIP2 micelle kinetics with engineered deletion mutants. The PIP2 rows are kept as genuine but non-core.
- Necroptosis: PMID:29883610 shows IPMK knockout blocks MLKL-dependent necroptosis and that kinase-dead IPMK fails to restore necroptosis; this is retained as a non-core pathway role through synthesis of highly phosphorylated soluble inositol phosphates.
- Cytoplasm IBA: human IPMK is predominantly nuclear, so the PANTHER cytoplasm IBA from a mixed node is marked over-propagated for this paralog.
- Open localization question: the Human Protein Atlas reports basal-body staining for IPMK, but the cached evidence reviewed here supports a nuclear/nucleoplasmic soluble-inositol-phosphate kinase as the established core location and leaves the basal-body pool as a question for endogenous validation and functional follow-up.
