# TACR2 manual notes

- Falcon and Perplexity deep research were unavailable in this runtime, so this
  review was done manually from cached PMIDs, UniProt, Reactome and the existing
  PTHR46925 family review.
- TACR2/NK2R is the neurokinin-A/substance-K-preferring member of the human
  tachykinin receptor family. The direct 2022 cryo-EM study (PMID:35882833)
  resolved the human NKA-bound NK2R-Gq complex and paired structure with calcium-
  mobilization assays, so it supports both the substance-K receptor activity and
  Gq/PLC/calcium signaling.
- PMID:37968728 showed that NK1R and NK2R reach the cell surface in HEK293
  expression assays, directly co-immunoprecipitate, and that NK2R can negatively
  modulate substance-P-stimulated NK1R signaling and A549 cell migration.
- Human isolated ileum, colon and urinary-bladder pharmacology in PMID:10862829
  supports a peripheral, non-core NK2R role in positively regulating smooth-muscle
  contraction. The broader `muscle contraction` TAS row from PMID:2173708 is an
  over-annotation because that cloning paper names NKA as a mediator in airway
  and gastrointestinal tissues, but the receptor regulates rather than executes
  contraction.
- The direct human sperm evidence in PMID:17437961 and the PTHR46925 family review
  support non-core sperm-midpiece and sperm-motility annotations for TACR2. The
  abstract available in the cache does not spell out which of NK1R/NK2R/NK3R was
  assigned to sperm head versus flagellum, so the head/flagellum IDA rows remain
  `UNDECIDED` pending full-text checking.
- Rat and mouse Compara transfers were kept as non-core when a fetched donor
  abstract showed an NK2R-mediated tissue or cellular output, including
  cholinergic release, colonic ion transport and uterine contraction. Prolactin
  secretion, operant conditioning and assay-context rows with unread donors
  remained over-annotated as downstream physiology rather than reusable NK2R
  processes.

## 2026-12-07 Ensembl Compara donor receipts

These receipts document the transferred donor row behind each Ensembl Compara
process row checked during the over-annotation sweep. The donor PMIDs are from
QuickGO lookups of the rat or mouse ortholog on 2026-12-07; fetched donor
abstracts that directly supported NK2R-mediated tissue or cellular outputs were
kept as non-core, while the remaining receipts support row-specific
over-annotation calls without claiming the unread donor mechanisms.

- GO:0014057 positive regulation of acetylcholine secretion, neurotransmission: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:12747940.
- GO:0033685 negative regulation of luteinizing hormone secretion: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:9376629.
- GO:0035106 operant conditioning: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:17324063.
- GO:0043117 positive regulation of vascular permeability: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:9374705.
- GO:0043270 positive regulation of monoatomic ion transport: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:11275010.
- GO:0051602 response to electrical stimulus: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:18440496.
- GO:0070459 prolactin secretion: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:9376629.
- GO:0070472 regulation of uterine smooth muscle contraction: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from mouse Tacr2/P30549; the corresponding experimental donor row cites PMID:15647454.
- GO:0070474 positive regulation of uterine smooth muscle contraction: QuickGO donor check on 2026-12-07 found that the human TACR2 Ensembl `GO_REF:0000107` row was transferred from rat Tacr2/P16610; the corresponding experimental donor row cites PMID:12390879.
