# CLRN3 curation notes

## Evidence triage

- `just fetch-gene human CLRN3 --uniprot-id Q8NCR9` seeded a non-empty four-row GOA file.
- Falcon/Perplexity deep research was unavailable for this workstream. I reviewed the cached CLRN3 UniProt record, GOA rows, CLRN1's existing review, and the cached PTHR31548 family files; no curated auditory, retinal, vestibular or stereociliary primary literature for human CLRN3 was present.
- PubMed ESearch on 2026-12-09 for CLRN3 OR Clrn3 OR TMEM12 returned 8 PubMed hits; the titles were bovine sperm, bovine granulosa, cancer-signature, hepatocyte-surface, and Parkinson disease association or proteomics papers, not CLRN3 auditory, vestibular, retinal or stereociliary functional studies.
- The focused PubMed Title/Abstract query `(CLRN3 OR Clrn3 OR TMEM12) AND (hearing OR auditory OR vestibular OR retina OR stereocilia OR stereocilium OR hair bundle)` returned 0 hits on 2026-12-09.
- The exact MGI Quick Search hit was marker MGI:2142022; MGI listed four mouse Clrn3 alleles, including null/knockout alleles from IMPC, KOMP-Regeneron and EUCOMM, but no curated Clrn3 phenotype or GO annotation naming an auditory, vestibular, retinal or stereociliary function.
- CLRN3 shares the clarin-family four-pass architecture, but the human reviewed-protein slice places it in PTHR31548:SF3, separate from CLRN1/SF4 and CLRN2/SF5. ARBA00033578 appears to project the IPR026748 hearing signal across all three paralog groups, whereas the PAINT hearing IBD is confined to the CLRN1 node.
- PMID:32814053 is abstract-only in the cache. UniProt records the CLRN3-HTT interaction with nine IntAct experiments, but the row is removed as bare generic protein binding without inferring a neurodegenerative-disease process.
- PMID:19056867 is also abstract-only in the cache and describes a large urinary-exosome proteomics survey without exposing the CLRN3-specific supplemental hit. The exosome HDA row is therefore left `UNDECIDED`.
