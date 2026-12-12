# RRAGC notes

## Manual literature notes

`just deep-research human RRAGC --provider perplexity` was unavailable in this
checkout, so the review used the cached GOA, UniProt, PAINT, Reactome and
PubMed records directly.

- RRAGC is one of the RagC/D partners in RagA/B-RagC/D heterodimers.
  PMID:11073942 reports that "Rag A was associated with both Rag C and Rag D."
- RagC/D is the GDP-bound branch in the active Rag heterodimer. PMID:24095279
  reports that "RagC/D must be GDP bound for the interaction to occur" and
  identifies FLCN-FNIP as a RagC/D GAP.
- Human RagA/C structure shows the same active nucleotide state. PMID:31601708
  reports that only the RagA/B-GTP plus RagC/D-GDP state permits mTORC1
  association.
- RagC participates in MiT/TFE transcription-factor recruitment to mTORC1.
  PMID:32612235 reports that "Rag GTPases are required for TFEB
  phosphorylation"; PMID:36608670 reports that amino acids recruit TFE3 and
  MITF to the lysosome through Rag GTPases.

## Curation notes

- RRAGC carries the FNIP-folliculin RagC/D GAP complex as a direct complex row;
  this was kept because FLCN-FNIP is the GAP complex for RagC/D and interacts
  with Rag heterodimers.
- The `molecular adaptor activity` rows were refined to
  `enzyme-substrate adaptor activity`, matching the more specific TFEB/TFE3
  substrate-recruitment evidence.
- The HPA/ARBA nucleoplasm rows could not be verified from a cached
  nucleoplasm-specific source, so both are left undecided rather than supported
  by broad nucleus text or UniProt's GO cross-reference.
- Two UniProt rows cite PMID:27222292, a clinical MBNL1 variant paper unrelated
  to RRAGC in its abstract. The RRAGC terms are biologically supported by other
  Rag papers, but the PMID was recorded as a source defect on those rows.
