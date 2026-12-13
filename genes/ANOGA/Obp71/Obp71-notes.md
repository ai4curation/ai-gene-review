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
- The 228-residue precursor is longer than a compact classic insect OBP because
  its predicted mature chain has an extended low-complexity/disordered segment
  from residues 50-131 before the C-terminal PBP/GOBP core. A
  `sequence-read residues` check confirmed eight mature-chain cysteines at
  residues 23, 41, 138, 142, 185, 199, 208, and 217, including six cysteines
  in the C-terminal core at 138, 142, 185, 199, 208, and 217; the two
  UniProt-modeled disulfides, Cys138-Cys199 and Cys185-Cys208, are consistent
  with canonical OBP core bonds rather than showing a reduced cysteine
  complement [file:genes/ANOGA/Obp71/Obp71-uniprot.txt].
- UniProt flags the older EAL42442.3 cross-reference as `ALT_SEQ` with a
  `SEQUENCE CAUTION` for an erroneous gene-model prediction. The current Q5TYJ0
  sequence is version 4 and is therefore treated here as an updated sequence
  rather than as an unresolved gene-model issue.
- Manoharan et al. performed a full comparative-genomics survey of mosquito OBP
  repertoires in *Anopheles gambiae*, *Aedes aegypti*, and *Culex
  quinquefasciatus* by using signal-peptide, PBP/GOBP-domain, and OBP-subfamily
  alignment evidence [PMID:23292137].
- Exact PubMed and Europe PMC searches on 2026-12-13 for `Obp71`, `OBP71`,
  `AgamOBP71`, `AgamOBP-71`, `AGAP012867`, `AGAMI1_009627`, and `Q5TYJ0`,
  including searches combined with `two-domain` and `PlusC`, found no direct
  *A. gambiae* Obp71 ligand-binding, expression, or localization papers.
- Sun et al. functionally characterized D. melanogaster Obp59a, the protein
  that names Obp71's PANTHER subfamily PTHR21066:SF9, as a small soluble OBP
  needed in antennal hygroreception [PMID:30230472].

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. Obp71 has a signal peptide and multiple
  specific insect OBP signatures, including the PBP/GOBP superfamily that
  generated this InterPro2GO row. The long low-complexity/disordered insertion
  makes the 228-residue precursor longer than a compact classic OBP, and no
  Obp71 ligand assay was found, but the row states the inferred generic core
  function rather than a specific ligand profile.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts Obp71 to be
  secreted by similarity, and the sequence has a cleavable signal peptide and
  no transmembrane segment, consistent with a soluble extracellular OBP.

## PANTHER triage

Obp71 maps to PTHR21066, `ODORANT-BINDING PROTEIN 59A-RELATED`, subfamily
PTHR21066:SF9, a subfamily named for Drosophila Obp59a. Sun et al.
experimentally placed D. melanogaster Obp59a in antennal hygroreception rather
than in a direct odorant-binding assay, so Obp59a is useful clade context but is
not direct evidence for A. gambiae Obp71. The current seeded GOA set still has
no IBA row for Obp71 and only the two electronic GOA rows. The missing IBA is
therefore a candidate PAINT coverage gap for review of the Obp71/Obp59a branch,
but ligand and expression evidence should be checked before an odorant-binding
IBD is added to this OBP subfamily.
