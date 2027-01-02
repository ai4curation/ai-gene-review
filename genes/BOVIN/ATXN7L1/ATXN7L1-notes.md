# ATXN7L1 (Q3T136, Bos taurus) Review Notes

## 2026-12-29: Batch 79 (`PANTHER:PTHR15117` — ATAXIN 7 RELATED) Curation

### Summary & Sequence Architecture
- **Gene / Accession**: Bovine `ATXN7L1` (synonym `ATXN7L4`, `VGNC:26343`, `NCBI GeneID:534448`, reviewed Swiss-Prot `UniProtKB:Q3T136`, 145 aa, `PE 2: Evidence at transcript level`).
- **Literature Search (2026-12-29)**: PubMed search for bovine `ATXN7L1`, `ATXN7L4`, `VGNC:26343`, and `Q3T136` returned zero experimental publications; `ATXN7L1-uniprot.txt` cites only two 2005 pooled-EST / MGC cDNA submissions (`DN286973`, `BC102142`) with zero PubMed IDs and zero GO annotations in `ATXN7L1-goa.tsv`.
- **PANTHER 19.0 & Isoform Context (`interpro/panther/PTHR15117/PTHR15117-bioinformatics/survey.tsv`)**:
  - Assigned by InterPro HMM scan to `PANTHER:PTHR15117:SF9` (*ATAXIN-7-LIKE PROTEIN 1*) outside the PANTHER 19.0 reference tree, whereas the PANTHER 19.0 reference tree includes a 730-aa bovine Ensembl TrEMBL protein (`PTN007643678`, `UniProtKB:F1N344`, `ENSBTAG00000002037.6`) that begins downstream of Block I (`truncated_nterm`) and contains the central `SCA7` CCCH domain (`173,184,190,193`), `GRK` elbow (`203-205`), and Cys545-substituted `CHCVH` Block III (`331..376`).
  - Conversely, the 145-aa reviewed Swiss-Prot entry `Q3T136` (homologous to 146-aa mouse `Q9CZ05`) contains the N-terminal `SF9` shifted `YHCCHC` Block I zinc-ligand motif (`Tyr91, His94, Cys102, Cys105, His117, Cys118`) and terminates at residue 145 before the `SCA7` and Block III regions (`absent_cterm_truncation`).
- Recorded as `WHOLLY_DARK` (`gap_kind: [BIOLOGY]`, `existing_annotations: []`, `core_functions: []`, `proposed_new_terms: []`).
