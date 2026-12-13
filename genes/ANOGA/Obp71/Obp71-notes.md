# Obp71 review notes

Automated deep research was not available in this checkout: the Falcon provider
and the `perplexity-lite` fallback both failed because the installed
`deep-research-client` exposed only `claude_code` or could not run the requested
provider. This note records the manual database and literature review for
`Q5TYJ0`, the UniProtKB/Swiss-Prot `OBP71_ANOGA` entry.

## Evidence reviewed

- `just fetch-gene ANOGA Obp71` created the UniProt, GOA, and seeded review
  files for the two electronic GOA rows. The GOA set has no IBA row.
- UniProt curates Q5TYJ0 as a general odorant-binding protein with an
  N-terminal signal peptide, a predicted mature chain starting at residue 21,
  PBP/GOBP-family, PANTHER:PTHR21066, Pfam:PF01395 PBP_GOBP, and
  InterPro:IPR036728 cross-references
  [file:genes/ANOGA/Obp71/Obp71-uniprot.txt].
- The reviewed 228 aa model is longer and less canonical than a compact
  six-cysteine insect OBP: its predicted mature chain has an extended
  low-complexity/disordered segment from residues 50-131, and UniProt models
  only two by-similarity disulfide bonds in the C-terminal half
  [file:genes/ANOGA/Obp71/Obp71-uniprot.txt].
- Manoharan et al. performed a full comparative-genomics survey of mosquito OBP
  repertoires in *Anopheles gambiae*, *Aedes aegypti*, and *Culex
  quinquefasciatus* by using signal-peptide, PBP/GOBP-domain, and OBP-subfamily
  alignment evidence [PMID:23292137].
- Exact PubMed and Europe PMC searches on 2026-12-13 for `Obp71`, `OBP71`,
  `AGAP012867`, `AGAMI1_009627`, and `Q5TYJ0` found no direct *A. gambiae*
  Obp71 ligand-binding, expression, or localization papers.

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. Obp71 has a signal peptide and multiple
  specific insect OBP signatures, including the PBP/GOBP superfamily that
  generated this InterPro2GO row. The long low-complexity region and sparse
  disulfide model make this less canonical than a compact classic OBP, and no
  ligand assay was found, but the row states the inferred generic core function
  rather than a specific ligand profile.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts Obp71 to be
  secreted by similarity, and the sequence has a cleavable signal peptide and
  no transmembrane segment, consistent with a soluble extracellular OBP.

## PANTHER triage

Obp71 maps to PTHR21066, `ODORANT-BINDING PROTEIN 59A-RELATED`, subfamily
PTHR21066:SF9. The current seeded GOA set has no IBA row for Obp71 and only the
two electronic GOA rows, and the fetched PTHR21066 metadata did not list any GO
terms. The missing IBA is therefore a candidate PAINT coverage gap for review
of the Obp71/Obp59a-like branch, but ligand and expression evidence should be
checked before an odorant-binding IBD is added to this OBP subfamily.
