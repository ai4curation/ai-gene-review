# Obp66 review notes

Automated deep research was not available in this checkout: the Falcon provider
exited immediately because `agentapi` was absent, and the `perplexity-lite`
fallback exited because the installed `deep-research-client` exposed only
`claude_code`. This note records the manual database and literature review for
`A0NBD9`, the UniProtKB/Swiss-Prot `OBP66_ANOGA` entry.

## Evidence reviewed

- `just fetch-gene ANOGA Obp66` created the UniProt, GOA and seeded review
  files for the two electronic GOA rows. The GOA set has no IBA row.
- UniProt curates A0NBD9 as a general odorant-binding protein with an
  N-terminal signal peptide, a predicted mature chain starting at residue 29,
  three inferred intramolecular disulfide bonds, and PBP/GOBP-family,
  PANTHER:PTHR21066, Pfam:PF22651 and InterPro:IPR036728 cross-references
  [file:genes/ANOGA/Obp66/Obp66-uniprot.txt].
- Manoharan et al. added AgamOBP66 while extending the OBP repertoires of
  *Anopheles gambiae*, *Aedes aegypti*, and *Culex quinquefasciatus* by
  comparative genomics; they retained new candidate sequences after checking for
  a signal peptide, a PBP/GOBP domain, or alignment with Atypical/PlusC
  subfamilies [PMID:23292137].
- An exact PubMed search on 2026-12-12 for `Obp66`, `OBP66`, `AGAP007283`, or
  `A0NBD9` found no direct A. gambiae Obp66 ligand-binding, expression, or
  localization papers.

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. Obp66 has a signal peptide and multiple
  specific insect OBP signatures, including the PBP/GOBP superfamily that
  generated this InterPro2GO row. No ligand assay was found, but the row states
  the inferred core function rather than a specific ligand profile.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts Obp66 to be
  secreted by similarity, and the sequence has a cleavable signal peptide and
  no transmembrane segment, consistent with a soluble extracellular OBP.

## PANTHER triage

Obp66 maps to PTHR21066, `ODORANT-BINDING PROTEIN 59A-RELATED`, subfamily
PTHR21066:SF15. A transient `just fetch-gene ANOGA Obp66` PANTHER extract
listed A. gambiae Obp68 and Obp66 as the only local PTHR21066:SF15 members, and
PTHR21066 metadata did not carry any GO terms. The missing IBA row is therefore
a candidate PAINT coverage gap for review of the Obp68/Obp66 branch, but ligand
and expression evidence should be checked before a PAINT IBD is added to this
divergent mosquito OBP subfamily.
