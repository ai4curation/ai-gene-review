# AEBP1 curation notes

## 2026-12-09

- PTHR11532:SF48 is an inactive M14 carboxypeptidase-like branch. PAINT places IKR losses for `GO:0004181`, `GO:0006518` and `GO:0016485` at `PTN002609584`; the human UniProt entry also cautions that AEBP1 lacks the active-site and zinc-binding residues, so the NOT IBA rows are retained and the InterPro zinc/protease projections are removed.
- Human isoform 1 is a secreted extracellular-matrix protein: PMID:29606302 identified biallelic AEBP1 variants in a classic-like Ehlers-Danlos syndrome cohort, showed collagen disorganization, and reported direct collagen I/III/V binding by the discoidin-like F5/8C domain.
- The shorter isoform 2 lacks the signal peptide and ECM region and has the older DNA-binding/transcription-repressor activity supported by PMID:15654748. The IBA transcription rows are scoped to the AEBP1 branch, seeded by human AEBP1 and mouse Aebp1.
- Several high-throughput BHF-UCL rows place AEBP1 in extracellular-region or extracellular-matrix compartments. Those are consistent with the dedicated AEBP1 collagen paper and with UniProt's isoform-1 subcellular summary; the exosome detection is treated as peripheral.
- The broader PTHR11532 family is a set of individual peptidases or carboxypeptidase-like proteins, not a multi-step module, and no production GO-CAM in `gocams/index.tsv` covers AEBP1.
