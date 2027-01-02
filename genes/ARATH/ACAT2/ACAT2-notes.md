# ACAT2 (At5g48230, Q8S4Y1) notes

## Identity

- UniProt Q8S4Y1 (ACCT2_ARATH), UniProt name ACCT2; TAIR standard symbol ACAT2 (the record's
  `DR TAIR; AT5G48230; ACAT2.` line), hence folder `genes/ARATH/ACAT2`. Other names in the
  literature: AACT2 (Jin et al. 2012), ACT2/AACT2 (Ahumada et al. 2008), AAT1 (EMBL submission),
  EMB1276 (embryo-defective screen).
- 403 aa, class II (biosynthetic) thiolase; PANTHER PTHR18919:SF161 ("ACETYL-COA
  ACETYLTRANSFERASE 2"). Catalytic Cys97 (acyl-enzyme), His359/Cys389 (base) by similarity.
- Isoform 2 (Q8S4Y1-2) differs only at the N-terminus (MAHTSESVNPR -> MNVDES).
- C-terminus ...GGGGASALVLELL: no PTS1 and no C-terminal extension. The paralog ACAT1/AACT1
  (At5g47720, Q9FIK7; PTHR18919:SF157) ends ...SEKTIGYSAL, a 10-residue extension ending in the
  PTS1-like SAL> that Ahumada et al. showed targets AACT1 to peroxisomes. In the PANTHER 19 tree the
  two genes split at a Brassicales-Malvales duplication (PTN008566388); 80% identity.

## Literature search (2026-12-19)

Europe PMC REST queries:
1. `(At5g48230 OR "acetoacetyl-CoA thiolase 2" OR AACT2 OR ACAT2 OR EMB1276) AND (Arabidopsis)` -> 127 hits,
   mostly transcriptomics of other species. Arabidopsis primary papers: Jin et al. 2012
   (PMID:22332816), Ahumada et al. 2008 (PMID:32688858; Funct Plant Biol 35:1100, retro-indexed),
   Carrie et al. 2007 (PMID:17120136).
2. `"acetoacetyl-CoA thiolase" AND Arabidopsis` -> 267 hits; no further Arabidopsis ACAT2 primary paper.
3. `AACT2 AND Arabidopsis` -> 38 hits; adds nothing on the protein itself.
Proteomics rows (Reumann 2007, Marmagne 2007, McBride 2017) come from GOA. Tzafrir et al. 2004
(PMID:15266054) is the EMB screen (emb1276). Carrie 2007 full text is paywalled (Springer); read the
abstract only. Jin 2012 and Ahumada 2008 are abstract-only in the cache.

## Activity (Arabidopsis protein)

- [source: PMID:22332816 "Two AACT-encoding genes, At5g47720 (AACT1) and At5g48230 (AACT2), were functionally identified in the Arabidopsis genome by direct enzymological assays and functional expression in yeast."]
  UniProt records Km 1.3 mM for acetyl-CoA and Vmax 11.3 umol/min/mg for AACT2 (vs Km 2.9 mM,
  Vmax 1.9 for AACT1) from this paper (ECO:0000269), physiological direction condensation.
- The IGI row (with SGD ERG10) is the yeast functional-expression experiment.

## Genetics

- [source: PMID:22332816 "Characterization of T-DNA insertion mutant alleles at each AACT locus established that AACT2 function is required for embryogenesis and for normal male gamete transmission."]
- [source: PMID:22332816 "In contrast, plants lacking AACT1 function are completely viable and show no apparent growth phenotypes"]
- RNAi: pleiotropic (dwarf, reduced apical dominance, sterility); [source: PMID:22332816 "male sterility is caused by loss of the pollen coat and premature degeneration of the tapetal cells"];
  [source: PMID:22332816 "Biochemical analyses established that the roots of AACT2 RNAi plants show quantitative and qualitative alterations in phytosterol profiles."];
  [source: PMID:22332816 "These phenotypes and biochemical alterations are reversed when AACT2 RNAi plants are grown in the presence of mevalonate"].
  Mevalonate rescue places the defect upstream of mevalonate, i.e. the enzyme's own step.
- The pollen germination and pollen tube growth IMP rows presumably come from the transmission
  analysis in the full text (not visible to me). They are consistent with the mevalonate pathway
  being required in the male gametophyte (HMGS fkp1 null pollen fail at tube elongation; hmg1 hmg2
  male gametophytes are lethal).

## Localisation

- Carrie et al. 2007 (GFP fusions in Arabidopsis cells): [source: PMID:17120136 "Arabidopsis also has two genes encoding a total of five different putative ACATs. One isoform is targeted to peroxisomes as a fusion with GFP, while the others display no targeting in vivo as GFP fusions, or import into isolated mitochondria."]
  and [source: PMID:17120136 "cytosolic ACAT2 clearly co-expresses with genes of the cytosolic mevalonate biosynthesis pathway"].
  The abstract calls ACAT2 cytosolic; the single peroxisomal isoform is, by Ahumada 2008 and by
  sequence, an ACAT1 (At5g47720) product with the C-terminal SAL> extension.
- Ahumada et al. 2008 (GFP, transient): [source: PMID:32688858 "While AACT1 is found in peroxisomes, AACT2 localises in the cytosol and the nucleus."]
  [source: PMID:32688858 "The peroxisomal localisation of AACT1 depends on the presence of a C-terminal peroxisomal targeting sequence (PTS1) motif (Ser-Ala-Leu) not previously found in other organisms."]
  The nuclear signal of a transiently overexpressed ~68 kDa fusion is not interpretable without a
  functional test; I do not add a nucleus row.
- Reumann et al. 2007 leaf peroxisome proteome (full text cached): detected At5g48230 [source: PMID:17951448 "one of two Arabidopsis homologs of acetoacetyl-CoA thiolase (ACAT2, EC 2.3.1.9, At5g48230, which is 80% identical with ACAT1, At5g47720"]
  and argued that cytosolic assignments can be wrong [source: PMID:17951448 "Biochemically isolated cytosolic fractions, however, generally contain a significant portion of soluble proteins deriving from lysed peroxisomes."].
  But ACAT2 has no PTS1 or PTS2, the two GFP studies both put it in the cytosol, and an 80%-identical
  PTS1-bearing paralog is peroxisomal, so shared peptides or a minor contaminant cannot be excluded.
  Whether ACAT2 can piggy-back into peroxisomes with ACAT1 is untested.
- UniProt lists "Cytoplasm" and "Peroxisome" for both ACCT1 and ACCT2, each citing Carrie 2007. For
  ACCT2 the peroxisome statement looks like the paralog's result attached to both entries (query to
  UniProt, recorded as a source defect with requested_change CHECK, confidence PROBABLE; I have not
  read the Carrie full text).
- Plasma membrane (Marmagne 2007, washed PM proteome) and plastid (McBride 2017, membrane
  co-fractionation with SUBAcon labels) are single high-throughput hits: MARK_AS_OVER_ANNOTATED per
  projects/ARATH/organelle-audit.md rule 3. Chloroplast ISM (AtSubP): no transit peptide
  (N-terminus MAHTSESVNPRDVCIVGVARTPMG), cytosolic by GFP: REMOVE (rule 2).

## Phylogeny (ACAT2-phylo.yaml)

- GO:0003985 IBA from the family root PTN000432378 (LUCA); ACAT2 is itself a seed. Sound.
- GO:0016125 sterol metabolic process IBA from PTN000432235 (Eukaryota), seeded by AT5G48230 and
  yeast ERG10; opisthokont mitochondrial ACAT1 branch stopped by IRD PTN000432237. Sound for ACAT2.
- No PAINT loss on the path. The Viridiplantae IRD PTN002498141 stops the eukaryote-level
  mitochondrion IBD on the plant branch, consistent with Carrie 2007 (no mitochondrial import).

## Decisions (summary)

- MF GO:0003985 (IBA, IDA, IEA, IGI): ACCEPT.
- BP sterol metabolic process (IBA, IMP): ACCEPT. Pollen germination/tube growth (IMP): KEEP_AS_NON_CORE.
- CC cytoplasm EXP: MODIFY -> cytosol (the GFP assay resolves cytosol); cytoplasm IEA: TOO_GENERAL.
- CC peroxisome (EXP, HDA, IEA): MARK_AS_OVER_ANNOTATED (one action for the term group).
- NEW: cytosol (IDA, Ahumada 2008); GO:0019287 involved_in (IMP, Jin 2012 mevalonate rescue).
