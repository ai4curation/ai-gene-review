# HTR4 review notes

## 2026-12-23 review (AI, aminergic GPCR batch)

Sources read:
- `HTR4-uniprot.txt` (Q13639): function, subunit (isoform-specific partners), subcellular location, isoforms,
  tissue specificity, domain.
- Cached publications, abstract-only unless noted: PMID:9276448, PMID:9351641, PMID:9603189 (cloning of splice
  variants), PMID:10821780, PMID:16102731, PMID:35714614 (structures), PMID:15925089, PMID:22448645, PMID:35337837;
  full text PMID:28298427, PMID:33481771, PMID:39083597.
- QuickGO: mouse Htr4 (P97288) source annotations behind the ISS/IEA rows (PMID:33299969, PMID:32060357,
  PMID:29706583, PMID:15466885; not read).
- Reactome R-HSA-379044, R-HSA-744886, R-HSA-744887 cached at HEAD; R-HSA-390931 not cached.

Key findings:
- Core: Gs-coupled serotonin receptor [source: PMID:9603189 "The four splice variants transiently expressed in COS-7 cells displayed an identical 5-HT4 pharmacological profile and showed a similar ability to stimulate adenylyl cyclase activity in the presence of 5-HT."]. GO has no Gs-coupled serotonin receptor term, so GO:0004993 is the core MF.
- HTR4 also forms a Gi1 complex in vitro [PMID:35714614]; the IBA adenylate cyclase-inhibiting pathway row is kept
  non-core rather than overruled.
- Gut roles (motility, mucus, barrier) kept non-core.

Source defects:
- PMID:33481771 (full text read): 5-HT4 antagonist and transit experiments are in rat colon/rats, yet three UniProt
  rows sit on human HTR4 (serotonin receptor activity IDA, large intestinal transit IDA, plasma membrane IC). Recorded
  WRONG_GENE_PRODUCT, PROBABLE, CHECK, candidate rat Htr4 Q62758. The IDA serotonin receptor activity row MODIFY to
  GO:0004993.
- PMID:22448645 (5-HT7 glycosylation, abstract-only) behind a plasma membrane IDA on HTR4: queried (SUSPECTED, CHECK).

Other decisions: cytoplasm IDA (prostate cancer IHC) marked over-annotated; system process and membrane TOO_GENERAL;
InterPro2GO regulation of appetite marked over-annotated.

Limits: no deep-research file; PANTHER tree unavailable; most papers abstract-only.
