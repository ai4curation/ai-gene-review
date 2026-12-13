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
  N-terminal signal peptide, a predicted mature chain starting at residue 23,
  three inferred intramolecular disulfide bonds, and PBP/GOBP-family,
  PANTHER:PTHR21066, Pfam:PF22651 OBP47_like, and InterPro:IPR036728
  cross-references [file:genes/ANOGA/Obp67/Obp67-uniprot.txt].
- Manoharan et al. included AgamOBP67 while extending the OBP repertoires of
  *Anopheles gambiae*, *Aedes aegypti*, and *Culex quinquefasciatus* by
  comparative genomics; they retained new candidate sequences after checking for
  a signal peptide, a PBP/GOBP domain, or alignment with Atypical/PlusC
  subfamilies [PMID:23292137].
- An exact PubMed search on 2026-12-13 for `Obp67`, `OBP67`, `AGAP012659`, or
  `Q5TXN1` found no direct *A. gambiae* Obp67 ligand-binding, expression, or
  localization papers beyond the Manoharan et al. comparative-genomics paper.

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. Obp67 has a signal peptide and multiple
  specific insect OBP signatures, including the PBP/GOBP superfamily that
  generated this InterPro2GO row. No ligand assay was found, but the row states
  the inferred generic core function rather than a specific ligand profile.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts Obp67 to be
  secreted by similarity, and the sequence has a cleavable signal peptide and
  no transmembrane segment, consistent with a soluble extracellular OBP.

## PANTHER triage

Obp67 maps to PTHR21066, `ODORANT-BINDING PROTEIN 59A-RELATED`, subfamily
PTHR21066:SF3. A transient `just fetch-gene ANOGA Obp67` PANTHER extract listed
*A. gambiae* Obp67 and OBP47 as the only reviewed local PTHR21066:SF3 members.
The current seeded GOA set has no IBA row for Obp67 and only the two electronic
GOA rows, so the missing IBA is a candidate PAINT coverage gap for review of the
Obp67/OBP47 branch. Ligand and expression evidence should be checked before an
odorant-binding IBD is added to this mosquito OBP subfamily.
