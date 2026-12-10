# ROB1 curation notes

- Target: *Candida albicans* SC5314 UniProt A0A1D8PFP2; gene `ROB1`;
  ordered locus `CAALFM_C113620WA`; ORF19 systematic name `orf19.4998`.
- `just fetch-gene CANAL ROB1` on 2026-12-10 seeded 19 current GOA
  rows from CGD, InterPro, UniProt-SubCell, ARBA and the GOC logical
  inference pipeline.
- The fetched ROB1 GOA seed has no PAINT IBA rows, so this review rests
  on C. albicans experimental evidence and domain-based InterPro/PROSITE
  inference.
- Nobile et al. 2012 named `ROB1` for `Regulator Of Biofilms` after
  identifying `orf19.4998` in a deletion screen for C. albicans
  biofilm-defective transcriptional regulators. The same paper showed
  that the in vitro rob1/rob1 biofilm defect was reversed by wild-type
  ROB1 addback, that rob1/rob1 failed in rat venous-catheter and
  denture biofilm models, that Rob1 bound promoter chromatin during
  biofilm formation, that Rob1 ChIP-chip peaks yielded a statistically
  significant motif, and that Rob1 both activated and repressed
  biofilm-relevant direct targets.
- Homann et al. 2009 screened C. albicans transcription-regulator
  knockout mutants and reported that deleting `ORF19.4998` caused
  smooth colonies with almost no invasion under all conditions tested.
- Vandeputte et al. 2011 included `ORF19.4998`/`ROB1` in a Zn2-Cys6
  transcription-factor mutant collection. The cached main text reports
  that Supplementary File S1 contains phenotypes for each mutant. The
  manually checked PLOS Supplementary File S1 for Vandeputte et al.
  2011 lists the ROB1/ORF19.4998 Phenotype row as "ROB1 mutant have a
  smooth phenotype on YPDA serum and at 42°C." This supports a broad
  solid-medium colony-morphology phenotype but not a narrower liquid
  serum true-hypha phenotype.
- Lin et al. 2013 independently confirmed that rob1/rob1 mutants are
  defective in conventional C. albicans biofilm assays and in
  pheromone-stimulated biofilm formation.
- Wakade et al. 2023 constructed a clean rob1 deletion mutant,
  fluorescently labeled it and used mouse-ear intravital imaging to
  identify Rob1, Efg1 and Brg1 as the three core positive regulators of
  C. albicans filament initiation in infected tissue.
