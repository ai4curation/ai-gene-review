# pucL curation notes

## 2026-08-19

- Q88F12 has exact OHCU-decarboxylase support from the curated family
  signatures: the NCBIfam HMM TIGR03164 (UHCUDC) and InterPro family IPR017580
  [source: file:PSEPK/pucL/pucL-uniprot.txt "NCBIfam; TIGR03164; UHCUDC; 1."] [source: file:PSEPK/pucL/pucL-uniprot.txt "InterPro; IPR017580; OHCU_decarboxylase-1."]. The reaction itself (RHEA:26301, EC 4.1.1.97) is
  stated in the UniProt record but only with ARBA evidence, so it records the
  chemistry and is not counted as support; PMID:26349049 establishes the
  decarboxylation of OHCU to allantoin as the pathway's third step
  independently.
- GO:0019628 and GO:0051997 are core. GO:0000255 is retained as non-core
  product-level context because PucL forms allantoin but is specifically the
  terminal OHCU-decarboxylation step of urate catabolism
  [source: file:PSEPK/pucL/pucL-uniprot.txt "Purine metabolism; urate degradation; (S)-allantoin from urate: step 3/3"].
- The OpenScientist report independently recovers the exact OHCU-decarboxylase
  role and explicitly says the target lacks a direct experimental study. Its
  homolog-derived cytoplasmic, homodimeric, and His73 claims remain hypotheses.
  More importantly, its pathway-completeness section overlooks the
  COG3748/IPR010389 Q88F11/PP_4289 candidate and incorrectly declares the urate
  entry step a divergent, unannotated hole. That conclusion was rejected rather
  than propagated into this review or module.

## 2026-12-22

- Correction to the 2026-08-19 entry above, which is what this bullet replaces:
  it claimed PAINT IBD support from node PTN000044713 for Q88F12. That is wrong
  and the review had already dropped it. The GOA row's WITH/FROM node is
  PANTHER:PTN002881665, which appears nowhere in
  `interpro/panther/PTHR43466/PTHR43466-paint.tsv`; PTN000044713 does carry an
  IBD for GO:0051997 in that file, but it was seeded from mouse and zebrafish
  genes and nothing in the repository places Q88F12 below it. The family-level
  support that does hold is the NCBIfam and InterPro signature match, which is
  what the entry now cites.
- The same pass removed the ARBA-only UniProt quotes from `supported_by` on the
  GO:0000255, GO:0051997 and GO:0019628 rows and from `core_functions`: each
  row's own `reason` had already said those lines were not support, so quoting
  them contradicted the review. The chemistry they state is kept in `reason`
  and in `references[].findings`.
