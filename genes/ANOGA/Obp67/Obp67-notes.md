# Obp67 review notes

Automated deep research was not available in this checkout: the Falcon provider
and the `perplexity-lite` fallback both exited immediately because the installed
`deep-research-client` exposed only `claude_code`. This note records the manual
database and literature review for `Q5TXN1`, the UniProtKB/Swiss-Prot
`OBP67_ANOGA` entry.

## Evidence reviewed

- `just fetch-gene ANOGA Obp67` created the UniProt, GOA, and seeded review
  files for the two electronic GOA rows. The GOA set has no IBA row.
- UniProt curates Q5TXN1 as a general odorant-binding protein with an
  N-terminal signal peptide and a predicted 23-204 mature chain. Its
  by-similarity disulfides pair Cys57-Cys85, Cys81-Cys147, and Cys128-Cys157,
  leaving six additional mature-chain cysteines at 31, 42, 43, 166, 177, and
  188. Together with the PANTHER:PTHR21066, Pfam:PF22651 OBP47_like, and
  InterPro:IPR036728 cross-references, this supports an OBP47-like and
  PlusC-like PBP/GOBP protein rather than a simple classic OBP
  [file:genes/ANOGA/Obp67/Obp67-uniprot.txt].
- Manoharan et al. included AgamOBP67 while extending the OBP repertoires of
  *Anopheles gambiae*, *Aedes aegypti*, and *Culex quinquefasciatus* by
  comparative genomics; they retained new candidate sequences after checking for
  a signal peptide, a PBP/GOBP domain, or alignment with Atypical/PlusC
  subfamilies [PMID:23292137].
- Exact PubMed and Europe PMC searches on 2026-12-13 showed that this query
  shape can recover positive mosquito OBP literature: `AgamOBP1` returned 20
  PubMed records and 78 Europe PMC records. Exact searches for `Obp67`,
  `OBP67`, `AgamOBP67`, `AGAP012659`, `AGAMI1_013915`, or `Q5TXN1` found no
  direct *A. gambiae* Obp67 ligand-binding, expression, or localization paper:
  Europe PMC found only Pelletier and Leal's *Culex quinquefasciatus* OBP survey
  for `AgamOBP67`, where AgamOBP67 is used only as a comparative homolog.
- No biological-process row was proposed from the UniProt keywords `Olfaction`,
  `Sensory transduction`, and `Transport`; those keyword mappings are not direct
  evidence that Obp67 itself acts in olfaction, and the literature search did
  not find endogenous expression data or process evidence for this specific
  *A. gambiae* gene.

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. Obp67 has a signal peptide and multiple
  specific insect OBP signatures, including the PBP/GOBP superfamily that
  generated this InterPro2GO row. No ligand assay was found, but the row states
  the inferred generic core function rather than a specific ligand profile.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts Obp67 to be
  secreted by similarity, and the sequence has a cleavable signal peptide and
  no transmembrane segment, consistent with a soluble extracellular OBP.

## PANTHER triage

Obp67 maps to PTHR21066:SF3 in the reviewed UniProt record, within the
PTHR21066 `ODORANT-BINDING PROTEIN 59A-RELATED` family. The current seeded GOA
set has no IBA row for Obp67 and only the two electronic GOA rows. That absence
is a candidate PAINT coverage gap for review of the PTHR21066:SF3/IP02236P node,
but ligand and expression evidence should be checked before an odorant-binding
IBD is added to this mosquito OBP subfamily.
