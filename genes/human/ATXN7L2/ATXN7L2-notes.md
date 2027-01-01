# ATXN7L2 (Q5T6C5) Review Notes

## 2026-12-29: Batch 79 (`PANTHER:PTHR15117` — ATAXIN 7 RELATED) Curation

### Summary & Family Placement
- **Gene / Accession**: Human `ATXN7L2` (`HGNC:28713`, `UniProtKB:Q5T6C5`, 722 aa, `PE 1: Evidence at protein level`).
- **PANTHER 19.0 Clade**: `PANTHER:PTHR15117:SF5` (*ATAXIN-7-LIKE PROTEIN 2*, leaf `PTN002495511` under clade root `PANTHER:PTN004468563`, Euteleostomi).
- **Non-circular motif architecture (`interpro/panther/PTHR15117/PTHR15117-bioinformatics/survey.tsv`)**:
  - Soluble intrinsically disordered scaffold (`max_KD19 = 1.032`), lacking any N-terminal polyglutamine tract (`max_polyQ = 1`).
  - **Block I** (`Cys72, His75, Cys83, Cys86, His98, Cys99` = `CHCCHC`): intact 5-ligand zinc-binding motif (`intact_CHCC_HC`), conserved across 17/19 `SF5` leaves.
  - **Block II `SCA7` domain** (`UniProt FT:DOMAIN 230..297`; `Cys243, Cys254, Cys260, His263` = `CCCH`, `Cys243-Gly244-Val245` hook): retains the tetrahedral Zn(2+)-coordinating tetrad, **but substitutes the second basic residue of the alpha1-alpha2 nucleosome-binding elbow** (`O15265` `Gly377-Arg378-Arg379` -> `Gly273-Arg274-Ala275`, `GRA`, conserved across all 14 mammalian and chicken `SF5` leaves).
  - **Block III** (`Cys401, His402, Cys414, Ser437, His446` = `CHCSH`): loses the third cysteine ligand (`O15265` `Cys545` -> `Ser437` in `Q5T6C5`, substituted to Ser/Ala across all 19 `SF5` leaves) of the C-terminal `ATXN7` SAGA-core-anchoring CCCH module.

### Existing GOA Annotations & PAINT Propagation
- `ATXN7L2-goa.tsv` has **0 GO annotations** (`DR   PAN-GO; Q5T6C5; 0 GO annotations based on evolutionary models.`; `DR   Pharos; Q5T6C5; Tdark.`).
- In `PTHR15117-paint.tsv`, PAINT placed `GO:0030674` (`protein-macromolecule adaptor activity`) at the Eumetazoa family root `PTN001031559` from human `ATXN7` (`O15265`), though PAN-GO/GOA did not emit an IBA onto `Q5T6C5`; `PTHR15117-review.yaml` marks that root IBD `NEEDS_PRUNING` with `ADD_IRD` at `PANTHER:PTN004468563` for `PTHR15117:SF5` (while leaving `PTHR15117:SF9` unpruned as an open experimental question).

### Audit of External Provider Deep Research (`ATXN7L2-deep-research-affinage.md`)
- Affinage (`faith_pct: 100.0`, `n_discoveries: 2`, `citation_count: 2`) reports zero molecular activity, localization, pathway, partner, or complex groundings.
- However, two source defects/limitations require recording in `references[].reference_review` (`relevance: LOW`, `correctness: LOW_QUALITY`) and `source_defects`:
  1. **Duplicate preprint/published counting (`dated_findings`)**: Affinage counts both the peer-reviewed `GPR61` chronotype study [source: PMID:40612388 "In the ATXN7L2 knockout mice, there was a significant reduction in body weight without a corresponding change in activity levels (Fig. S5)."] and its own 2024 bioRxiv preprint (`PMID:39651283`) as two separate discoveries, explicitly calling the preprint a `"replication of the peer-reviewed finding in the preprint version of the same study"`.
  2. **Ortholog phenotype & bystander-locus conflation (`mechanistic_narrative`)**: `PMID:40612388` investigates an intronic morningness GWAS variant (`rs12044778`) inside `GPR61` (which shows `HuGE = 45`, whereas human `ATXN7L2` itself has low human genetic support, `HuGE = 1–3`, and colocalizes only as a cerebellar cis-eQTL of `rs12044778`), and looks up public IMPC mouse knockout phenotypes (`MMRRC:043412-UCD`) for mouse `Atxn7l2`. Moreover, the Discussion of `PMID:40612388` conflates `ATXN7L2` with `ATXN7` by claiming `ATXN7L2` has `"associations with neurodegenerative processes, most notably through its link to spinocerebellar ataxia type 7 (SCA7)"` (citing an `ATXN7` paper). Neither human `ATXN7L2` molecular function, cellular component, nor direct human biological process is established.
- Recorded as `WHOLLY_DARK` (`gap_kind: [BIOLOGY]`, single description-only `core_functions` summary entry without GO term assertions, `proposed_new_terms: []`).
