# Atxn7l1 (Q9CZ05) Review Notes

## 2026-12-29: Batch 79 (`PANTHER:PTHR15117` — ATAXIN 7 RELATED) Curation

### Literature Search & Sequence Isoform Analysis
- **Gene / Accession**: Mouse `Atxn7l1` (synonym `Atxn7l4`, `MGI:3584458`, `NCBI GeneID:380753`, reviewed Swiss-Prot `UniProtKB:Q9CZ05`, 146 aa, `PE 2: Evidence at transcript level`; isoforms `Q9CZ05-1` 146 aa and `Q9CZ05-2` lacking residues 62–84).
- **Literature Search (2026-12-29)**: PubMed search for mouse `Atxn7l1`, `Atxn7l4`, `MGI:3584458`, and `Q9CZ05` (2026-12-29) returned zero functional, biochemical, genetic, or subcellular localization studies on mouse `Atxn7l1` in any GO aspect; the only cited publications on `Q9CZ05` are mouse genome and large-scale cDNA collection sequencing reports (`PMID:19468303`, `PMID:16141072`, `PMID:15489334`).
- **PANTHER 19.0 & Sequence Architecture (`interpro/panther/PTHR15117/PTHR15117-bioinformatics/survey.tsv`)**:
  - InterPro's HMM scan assigns `Q9CZ05` to `PANTHER:PTHR15117:SF9` (*ATAXIN-7-LIKE PROTEIN 1*) outside the 66-leaf PANTHER 19.0 reference tree (which includes full-length mammalian `SF9` orthologs such as rat `A0A8I6G9H2` at 855 aa and human `Q9ULK2` at 861 aa, while longer Ensembl transcripts at `ENSMUSG00000020564.18` also encode full-length SCA7-containing mouse isoforms).
  - By contrast, the reviewed 146-aa Swiss-Prot entry `Q9CZ05` terminates immediately C-terminal to the `SF9`-characteristic shifted `YHCCHC` Block I zinc-ligand motif (`Tyr91, His94, Cys102, Cys105, His117, Cys118`; note `Q9CZ05-2` deletes residues 62–84 just upstream of Block I) and **completely lacks** both the central `SCA7` domain (`IPR013243`) and Block III (`absent_cterm_truncation` in `survey.tsv`).

### Review of Existing GOA Annotations (3 `ND` Rows)
- All 3 GOA rows (`GO:0003674` `molecular_function`, `GO:0005575` `cellular_component`, `GO:0008150` `biological_process`, all `ND` via `GO_REF:0000015`) accurately reflect the complete absence of experimental literature on mouse `Atxn7l1` across MF, CC, and BP -> **`ACCEPT`** with `nd_case: TRUE_GAP`, paired with a top-level `BIOLOGY` `WHOLLY_DARK` `knowledge_gaps` entry and search provenance in this file.
