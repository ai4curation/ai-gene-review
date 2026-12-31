# Atxn7l2 (Q8C8K6) Review Notes

## 2026-12-29: Batch 79 (`PANTHER:PTHR15117` — ATAXIN 7 RELATED) Curation

### Summary & Sequence Architecture
- **Gene / Accession**: Mouse `Atxn7l2` (`MGI:1919772`, `NCBI GeneID:72522`, unreviewed TrEMBL `UniProtKB:Q8C8K6`, 696 aa, `PE 2: Evidence at transcript level`).
- **PANTHER 19.0 Clade (`interpro/panther/PTHR15117/PTHR15117-bioinformatics/survey.tsv`)**:
  - One-to-one mouse ortholog of human `ATXN7L2` (`Q5T6C5`) in `PANTHER:PTHR15117:SF5` (*ATAXIN-7-LIKE PROTEIN 2*, leaf `PTN000387813`).
  - Soluble disordered architecture (`max_KD19 = 0.926`, `max_polyQ = 1`), retaining the N-terminal `CHCCHC` Block I motif (`Cys14, His17, Cys25, Cys28, His40, Cys41`) and central `SCA7` CCCH zinc-coordinating tetrad (`Cys217, Cys228, Cys234, His237`; `UniProt FT:DOMAIN 204..271`), while sharing the conserved mammalian `SF5` substitutions at the `SCA7` nucleosome-binding elbow (`Gly247-Arg248-Ala249`, `GRA`) and C-terminal Block III (`Cys375, His376, Cys388, Ser411, His420` = `CHCSH`, losing `Cys545` -> `Ser411`).

### Existing GOA Annotations & Mouse Phenotype Literature
- `Atxn7l2-goa.tsv` has **0 GO annotations**.
- Tchio et al. 2025 [source: PMID:40612388 "The research resource identification initiative (RII) number for GPR61 KO is MMRRC_047960-UCD, AMIGO1 is MMRRC:046579-UCD, and ATXN7L2 is MMRRC:043412-UCD."] queried public International Mouse Phenotyping Consortium (IMPC) CRISPR-Cas9 C57BL/6N global knockout phenotypes for `Atxn7l2` (`MMRRC:043412-UCD`) at 9 weeks (open-field) and 14 weeks (DEXA), reporting: [source: PMID:40612388 "In the ATXN7L2 knockout mice, there was a significant reduction in body weight without a corresponding change in activity levels (Fig. S5)."]
- Because a reduced whole-body DEXA weight in a global knockout screen is a broad organismal phenotype whose cellular/molecular mechanism (energy intake, adipogenesis, growth axis, or developmental effect) is completely unknown, we do **not** over-annotate a `NEW` biological-process GO term (`proposed_new_terms: []`, per `AGENTS.md` conservative `NEW` policy against indirect/organismal phenotypes) and record `Atxn7l2` as `WHOLLY_DARK` (`gap_kind: [BIOLOGY]`).
