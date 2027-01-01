# CRYN9 CRZ1 curation notes

- Seeded `CRZ1` from UniProt `J9VE33`; QuickGO returned 21 rows covering
  CRZ1's direct promoter binding, transcriptional activator activity,
  calcineurin signaling, regulated cytosol/nucleus localization, chromatin,
  fungal cell-wall regulation, protein binding and a host-transmigration
  phenotype.
- No provider `CRZ1-deep-research-*.md` file was present. This review used the
  fetched GOA/UniProt files plus the cached primary references seeded from GOA;
  no PAINT IBA row is available for C. neoformans H99 CRZ1, so the review rests
  on primary papers, UniProt, TreeGrafter and ARBA evidence.
- Lev et al. treated CNAG_00156 as a bona fide CRZ1 ortholog and showed by yeast
  two-hybrid that C. neoformans Cna1 and Crz1 interact
  [source: PMID:23251520 "demonstrating direct interaction between C. neoformans Cna1 and Crz1"]. Because Cna1 is the calcineurin catalytic phosphatase subunit and
  later work shows CRZ1 is a calcineurin substrate whose PMICIQ docking motif is
  needed for thermal-stress nuclear import, the bare `GO:0005515` row can be
  refined to `GO:0030346` protein phosphatase 2B binding. Cna1 is the catalytic
  subunit of calcineurin, which is protein phosphatase 2B, so the direct Cna1
  interaction identifies the calcineurin-specific child of `GO:0019903`.
- CRZ1-GFP localization in Lev et al. supports both a stress-induced nuclear
  pool and an unstressed cytosolic pool: cells at early exponential phase and
  room temperature showed Crz1-GFP distributed "between cytosol and nuclei",
  while higher temperatures gave primarily nuclear fluorescence and FK506 caused
  nuclear exclusion [source: PMID:23251520 "Within 1 hour of FK506 treatment, Crz1-GFP was completely excluded from nuclei"].
- Park et al. resolved the calcineurin connection mechanistically. CRZ1-FLAG
  mobility shifted with calcineurin activity and phosphatase treatment; in vitro
  human calcineurin dephosphorylated CRZ1-FLAG; CRZ1-mCherry translocated to
  the nucleus at 37 degrees Celsius in wild type but not in a cna1-null mutant;
  and induced CHS5 and CHS6 transcription at 37 degrees Celsius required both
  CNA1 and CRZ1 [source: PMID:27611567 "expression of the CHS5 and CHS6 genes is controlled by the calcineurin-Crz1 pathway"].
- Chow et al. showed that a PMICIQ calcineurin-docking motif is required for
  thermal-stress nuclear import, used RNA-seq of H99, cna1-null and crz1-null
  strains to identify calcineurin-CRZ1 activated genes, found CDRE-like motifs
  in their promoters, and used ChIP-PCR to show increased CRZ1 occupancy during
  thermal stress [source: PMID:28376087 "Crz1 binding to target gene promoters is increased upon thermal stress in a calcineurin-dependent fashion"]. The
  paper's Discussion also records that Lev et al. previously changed the PNIVTQ
  and PMICIQ candidates without observing a nuclear-targeting defect
  [source: PMID:28376087 "mutagenized the latter two motifs to PNIddQ and PMIddQ respectively"]. This review treats Chow et al.'s PMICIQ-deletion assay as the
  positive docking-motif evidence and Lev et al.'s Cna1 two-hybrid assay as the
  direct phosphatase-binding evidence.
- No `GO:0034605` cellular response to heat row was proposed. CRZ1 is clearly
  temperature regulated and contributes to calcineurin-dependent transcription
  under thermal stress, but the direct GO claims are already captured as
  calcineurin-mediated signaling, nuclear import, promoter binding and
  transcriptional activation; the remaining 37/39 degrees Celsius growth
  phenotypes are broad outputs with calcineurin-dependent, CRZ1-independent
  branches still unresolved.
- Adler et al. was abstract-only in the local cache; the abstract reports that
  CNAG_00156, then named SP1, showed "Pkc1-dependent phosphorylation, nuclear
  localization" during starvation [PMID:21487010]. Later work supports the
  CRZ1 name and the calcineurin axis without making this early nuclear
  localization result obsolete.
- The direct nucleus rows from Butts et al. and Xu et al. are condition-specific
  readouts of the same regulated localization. Butts et al. showed that
  toremifene blocks 37 degrees Celsius CRZ1 nuclear localization as part of its
  anti-calmodulin, anti-calcineurin mechanism [source: PMID:24520056 "Treatment with a subinhibitory concentration of toremifene"]. Xu et al. showed that glucosamine
  drives calcineurin-dependent CRZ1 nuclear localization for
  pheromone-independent filamentation [source: PMID:28898238 "glucosamine promoted the translocation of Crz1 from the cytoplasm to the nucleus"].
- Squizani et al. is abstract-only in the cache. Its abstract says CRZ1
  regulates urease activity and that calcium-calcineurin signaling positively
  controls transcription of calcium transporter genes and transmigration
  factors [source: PMID:29113016 "transcription of calcium transporter genes and factors related to transmigration"]. This was enough to keep UniProt's host
  traversal row as non-core, but not enough to treat blood-brain-barrier
  traversal as CRZ1's core function.
- Pianalto et al. directly assayed CRZ1 under caspofungin stress in the cached
  full text: Crz1-mCherry was cytosolic without drug and localized to the
  nucleus after 45 min in 15 ug/ml caspofungin. The paper later assayed Fks1
  and Rho1 localization in a separate experiment, but UniProt's EXP nucleus row
  citing PMID:31266771 is correctly referenced.
