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
  residues 23, 41, 138, 142, 185, 199, 208, and 217. Mapping the classic
  spacing pattern onto these residues suggests that Cys41, Cys138, Cys142,
  Cys185, Cys199, and Cys208 are the canonical C1-C6 positions, with the
  unusual insertion falling in the C1-C2 loop and Cys217 left as an extra
  C-terminal cysteine. The two UniProt-modeled disulfides, Cys138-Cys199 and
  Cys185-Cys208, correspond to canonical C2-C5 and C4-C6 bonds and are
  therefore consistent with an otherwise classic OBP core
  [file:genes/ANOGA/Obp71/Obp71-uniprot.txt].
- UniProt flags the older EAL42442.3 cross-reference as `ALT_SEQ` with a
  `SEQUENCE CAUTION` for an erroneous gene-model prediction. The current Q5TYJ0
  sequence is version 4 and is therefore treated here as an updated sequence
  rather than as an unresolved gene-model issue.
- Manoharan et al. performed a full comparative-genomics survey of mosquito OBP
  repertoires in *Anopheles gambiae*, *Aedes aegypti*, and *Culex
  quinquefasciatus* by using signal-peptide, PBP/GOBP-domain, and OBP-subfamily
  alignment evidence. The survey names AgamOBP29, CquiOBP55, and AaegOBP83 as
  homologs of Drosophila OBP59a with unusually long sequences, showing that the
  OBP59a-related mosquito branch has a published long-sequence context. An
  exact PubMed search for `AgamOBP29` on 2026-12-13 found no direct records,
  and `Q5TYJ0`, `AGAP012867`, `AgamOBP71`, and `OBP71` were not recoverable as
  the `AgamOBP29` locus in the cached full text, so the review treats Q5TYJ0 as
  an OBP59a-related PTHR21066:SF9 member without equating it to Manoharan's
  AgamOBP29 entry [PMID:23292137].
- Exact PubMed and Europe PMC searches on 2026-12-13 for `Obp71`, `OBP71`,
  `AgamOBP71`, `AgamOBP-71`, `AGAP012867`, `AGAMI1_009627`, and `Q5TYJ0`,
  including searches combined with `two-domain` and `PlusC`, found no direct
  *A. gambiae* Obp71 ligand-binding, expression, or localization papers.
- Exact PubMed and Europe PMC searches on 2026-12-13 showed that this query
  shape can recover positive mosquito OBP literature: `AgamOBP1` returned 20
  PubMed records and 78 Europe PMC records.
- Sun et al. functionally characterized D. melanogaster Obp59a, the protein
  that names Obp71's PANTHER subfamily PTHR21066:SF9, as a small soluble OBP
  needed in antennal hygroreception. Obp59a mutants were normal in the
  attractant and repellent odorant-response behaviors Sun et al. tested, so
  that paper argues against treating the PTHR21066:SF9 branch as a single
  odorant-transport specialization [PMID:30230472].

## GOA row decisions

- GO:0005549 odorant binding: ACCEPT. Obp71 has a signal peptide and multiple
  specific insect OBP signatures, including the PBP/GOBP superfamily that
  generated this InterPro2GO row. The long low-complexity/disordered insertion
  makes the 228-residue precursor longer than a compact classic OBP, and no
  Obp71 ligand assay was found, but the row states the inferred generic core
  function rather than a specific ligand profile or an in vivo transport role
  demonstrated for this branch.
- GO:0005576 extracellular region: ACCEPT. UniProt predicts Obp71 to be
  secreted by similarity, and the sequence has a cleavable signal peptide and
  no transmembrane segment, consistent with a soluble extracellular OBP.
- No BP row was proposed from UniProt's `Olfaction`, `Sensory transduction`, or
  `Transport` keywords because none of them is row-local evidence that Obp71
  itself participates in a measured olfactory process.
- D7 salivary proteins were considered as a candidate source of OBP-like
  confusion because the Manoharan comparative-genomics study uses D7 proteins as
  OBP-family outgroups, but Q5TYJ0 carries PBP/GOBP and OBP59a-related
  signatures rather than a D7 salivary-protein domain assignment.

## PANTHER triage

Obp71 maps to PTHR21066, `ODORANT-BINDING PROTEIN 59A-RELATED`, subfamily
PTHR21066:SF9, a subfamily named for Drosophila Obp59a. Manoharan et al.
described a long-sequence mosquito OBP59a-homologous group around AgamOBP29,
CquiOBP55, and AaegOBP83; `Q5TYJ0`/`AGAP012867` is not recoverable as
`AgamOBP29` in the cached Manoharan text or in an exact PubMed search, so this
review treats Obp71 as an OBP59a-related PANTHER SF9 member without equating it
to AgamOBP29. Sun et al. experimentally placed D. melanogaster Obp59a in
antennal hygroreception and showed that Obp59a mutants retained normal
attractant and repellent odor responses, so Obp59a is useful clade context but
is not direct evidence for A. gambiae Obp71. The current seeded GOA set still
has no IBA row for Obp71 and only the two electronic GOA rows. The missing IBA
is therefore a candidate PAINT coverage gap for review of the Obp71/Obp59a
branch, but ligand and expression evidence should be checked before an
odorant-binding IBD is added to this OBP subfamily.
