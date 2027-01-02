# HMGS (At4g11820, P54873) notes

## Identity

- UniProt P54873 (HMCS_ARATH), TAIR standard symbol HMGS; synonyms FKP1 (FLAKY POLLEN1), MVA1,
  EMB2778. Folder `genes/ARATH/HMGS`.
- 461 aa, eukaryotic HMG-CoA synthase (NCBIfam TIGR01833, InterPro IPR010122), PANTHER
  PTHR43323:SF2. Catalytic Glu83, Cys117 (acyl-enzyme) and His247 by PROSITE rule.
- Isoform 2 (P54873-2) lacks residues 1-55, the start of the N-terminal HMG-CoA synthase domain;
  its activity is unknown.
- Single-copy gene [source: PMID:20484369 "FKP1 is a single-copy gene in the Arabidopsis genome and encodes 3-hydroxy-3-methylglutaryl-coenzyme A synthase (HMG-CoA synthase), an enzyme of the mevalonate (MVA) pathway involved in biosynthesis of isoprenoids such as sterols."].
  Plants have no ketogenic (mitochondrial HMGCS2-type) synthase; the PANTHER mitochondrion node is on
  the vertebrate branch.

## Literature search (2026-12-19)

Europe PMC REST queries:
1. `(At4g11820 OR FKP1 OR "FLAKY POLLEN1" OR MVA1 OR EMB2778) AND Arabidopsis` -> 27 hits; primary:
   Ishiguro et al. 2010 (PMID:20484369). Others are reviews or other species.
2. `"HMG-CoA synthase" AND Arabidopsis` -> 244 hits; Arabidopsis-relevant primary papers: Montamat
   et al. 1995 (PMID:8566777, cDNA, activity), Wang et al. 2012 (PMID:21645203, B. juncea HMGS1
   overexpressed in Arabidopsis), Liao et al. 2020 JXB (PMID:31557302, F-244 inhibitor and
   BjHMGS1 overexpressors in Arabidopsis).
3. `"HMG-CoA synthase" AND "Brassica juncea" AND localization` -> Nagegowda et al. 2005
   (PMID:15770484, BjHMGS1 GFP and fractionation: cytosolic). Ortholog evidence only.
4. Lange et al. 2015 (PMID:26282236, Plant Physiol) overexpressed each MVA-pathway gene in
   Arabidopsis; the AtHMGS result is cited in PMID:31557302 but not stated in the abstract, so it is
   not used.
No direct localization study of the Arabidopsis protein was found.

## Activity

- Montamat et al. 1995 cloned the cDNA by complementation of a yeast bap1 (amino acid uptake)
  mutant, not an erg13 mutant [source: PMID:8566777 "The deduced aa sequence exhibited strong similarities with mammalian 3-hydroxy-3-methylglutaryl-coenzyme A synthase (HMGS) sequences."];
  [source: PMID:8566777 "complementation studies and measurements of enzymatic activities clearly showed that the At HMGS is devoid of AACT activity."].
  UniProt records the HMGS reaction with ECO:0000269 from this paper. No kinetic parameters for the
  Arabidopsis enzyme are recorded.
- Inhibitor F-244 (hymeglusin) binds the catalytic Cys117, conserved in AtHMGS [source: PMID:31557302 "As Cys117 is conserved between BjHMGS1 and Arabidopsis HMGS"];
  F-244 reduces stigmasterol in Arabidopsis roots [source: PMID:31557302 "Our results revealed that the inhibition of primary root growth caused by F-244 was a consequence of reduced stigmasterol, auxin, and cytokinin levels."].
  The inhibitor is not gene-specific evidence but fits HMGS being the only synthase.
- Overexpression work in Arabidopsis used the Brassica juncea enzyme (BjHMGS1), not AtHMGS
  (PMID:21645203, PMID:31557302); it shows the HMGS step can raise sterol output.

## Genetics

- fkp1-1 (promoter T-DNA, tapetum knock-down): [source: PMID:20484369 "Electron microscopy showed that the mutation affected the development of tapetum-specific lipid-containing organelles (elaioplast and tapetosome), causing the deficient formation of fkp1-1 pollen coats."]
- [source: PMID:20484369 "Null alleles of fkp1 were male-gametophyte lethal upon pollen tube elongation, whereas female gametophytes were normal."]
- These are downstream consequences of loss of mevalonate-pathway flux in tapetum and pollen; GOA has
  no process rows for them and I add none (participation test: the enzyme's work is HMG-CoA
  synthesis, not pollen coat assembly).

## Localization

- GOA rows: mitochondrion (ISM, AtSubP) and plasmodesma (HDA, Fernandez-Calvino 2011 proteome).
- No targeting sequence: the N-terminus MAKNVGILAMDIYFPPTC... is the start of the conserved synthase
  domain, as in the cytosolic yeast and animal HMGCS1 enzymes.
- Ortholog: [source: PMID:15770484 "Further, subcellular fractionation of total proteins from transgenic plants expressing GFP-BjHMGS1 derived from Agrobacterium-mediated transformation confirmed that BjHMGS1 is a cytosolic enzyme."]
- Plasmodesmal proteome explicitly contains cytoplasmic contaminants [source: PMID:21533090 "still has a significant number (35%) of putative cytoplasmic contaminants, probably reflecting the sensitivity of the proteomic detection system."].
- I do not add a NEW cytosol row: the evidence is on the B. juncea ortholog, not on this protein.

## Phylogeny (HMGS-phylo.yaml)

- GO:0004421 and GO:0006084 IBAs from the family root PTN000222418 (Archaea-Eukaryota). All seeds are
  opisthokont (common ancestor PTN000222421) and HMGS is outside the seed clade, with no duplication
  on the path. The activity is nevertheless shown for the Arabidopsis protein itself (PMID:8566777),
  so the IBA is sound for this member.

## Decisions (summary)

- MF GO:0004421 (IBA, IEA, ISS): ACCEPT.
- BP acetyl-CoA metabolic process (IBA, IEA): KEEP_AS_NON_CORE (substrate-level view; entailed by
  GO:0019287), as in the yeast, S. pombe and human HMGCS reviews.
- BP isoprenoid biosynthetic process (IEA): ACCEPT (pathway-level); GO:0019287 (TAS): ACCEPT, core.
- MF acyltransferase activity (IEA, thiolase-like fold): TOO_GENERAL.
- CC mitochondrion (ISM): REMOVE. Plasmodesma (HDA): MARK_AS_OVER_ANNOTATED.
