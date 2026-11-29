# CRYN9 CRZ1 curation notes

- Seeded `CRZ1` from UniProt `J9VE33`; QuickGO returned 21 rows covering
  CRZ1's direct promoter binding, transcriptional activator activity,
  calcineurin signaling, regulated cytosol/nucleus localization, chromatin,
  fungal cell-wall regulation, protein binding and a host-transmigration
  phenotype.
- No provider `CRZ1-deep-research-*.md` file was present. This review used the
  fetched GOA/UniProt files plus the cached primary references seeded from GOA;
  the only manual upstream concern recorded is the UniProt nucleus row citing
  Pianalto et al. 2019.
- Lev et al. treated CNAG_00156 as a bona fide CRZ1 ortholog and showed by yeast
  two-hybrid that C. neoformans Cna1 and Crz1 interact
  [PMID:23251520, "demonstrating direct interaction between C. neoformans Cna1
  and Crz1"]. The bare `GO:0005515` row should still be removed under the
  project protein-binding policy; the interaction is contextual support for
  calcineurin-mediated signaling instead.
- CRZ1-GFP localization in Lev et al. supports both a stress-induced nuclear
  pool and an unstressed cytosolic pool: cells at early exponential phase and
  room temperature showed Crz1-GFP distributed "between cytosol and nuclei",
  while higher temperatures gave primarily nuclear fluorescence and FK506 caused
  nuclear exclusion [PMID:23251520, "Within 1 hour of FK506 treatment,
  Crz1-GFP was completely excluded from nuclei"].
- Park et al. resolved the calcineurin connection mechanistically. CRZ1-FLAG
  mobility shifted with calcineurin activity and phosphatase treatment; in vitro
  human calcineurin dephosphorylated CRZ1-FLAG; CRZ1-mCherry translocated to
  the nucleus at 37 degrees Celsius in wild type but not in a cna1-null mutant;
  and induced CHS5 and CHS6 transcription at 37 degrees Celsius required both
  CNA1 and CRZ1 [PMID:27611567, "expression of the CHS5 and CHS6 genes is
  controlled by the calcineurin-Crz1 pathway"].
- Chow et al. showed that a PMICIQ calcineurin-docking motif is required for
  thermal-stress nuclear import, used RNA-seq of H99, cna1-null and crz1-null
  strains to identify calcineurin-CRZ1 activated genes, found CDRE-like motifs
  in their promoters, and used ChIP-PCR to show increased CRZ1 occupancy during
  thermal stress [PMID:28376087, "Crz1 binding to target gene promoters is
  increased upon thermal stress in a calcineurin-dependent fashion"].
- Adler et al. was abstract-only in the local cache; the abstract reports that
  CNAG_00156, then named SP1, showed "Pkc1-dependent phosphorylation, nuclear
  localization" during starvation [PMID:21487010]. Later work supports the
  CRZ1 name and the calcineurin axis without making this early nuclear
  localization result obsolete.
- The direct nucleus rows from Butts et al. and Xu et al. are condition-specific
  readouts of the same regulated localization. Butts et al. showed that
  toremifene blocks 37 degrees Celsius CRZ1 nuclear localization as part of its
  anti-calmodulin, anti-calcineurin mechanism [PMID:24520056, "Treatment with a
  subinhibitory concentration of toremifene"]. Xu et al. showed that glucosamine
  drives calcineurin-dependent CRZ1 nuclear localization for
  pheromone-independent filamentation [PMID:28898238, "glucosamine promoted the
  translocation of Crz1 from the cytoplasm to the nucleus"].
- Squizani et al. is abstract-only in the cache. Its abstract says CRZ1
  regulates urease activity and that calcium-calcineurin signaling positively
  controls transcription of calcium transporter genes and transmigration
  factors [PMID:29113016, "transcription of calcium transporter genes and
  factors related to transmigration"]. This was enough to keep UniProt's host
  traversal row as non-core, but not enough to treat blood-brain-barrier
  traversal as CRZ1's core function.
- The Pianalto et al. caspofungin-tolerance paper was already cached on `main`
  and has full text. It discusses CRZ1 as the known calcineurin-regulated
  transcription factor in C. neoformans, but the localization experiment
  created in that paper assayed the beta-1,3-glucan-synthase components Fks1
  and Rho1 rather than CRZ1 [PMID:31266771, "the Fks1 catalytic subunit and the
  Rho1 regulatory subunit"]. The term in UniProt's EXP nucleus row is correct,
  but that row should be checked for a reference mismatch.
