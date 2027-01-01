# RAD51C (O43502) — review notes

Human RAD51C / RAD51L2 / R51H3 / FANCO. RAD51 paralog. 376 aa, chr17q. RecA family, RAD51 subfamily (UniProt SIMILARITY).

## Core biology / provenance

- Only paralog shared by BOTH complexes: BCDX2 (RAD51B-RAD51C-RAD51D-XRCC2) and CX3 (RAD51C-XRCC3).
  [source: PMID:11751635 "the five paralogs exist in two distinct complexes in human cells: one contains RAD51B, RAD51C, RAD51D, and XRCC2 (defined as BCDX2), whereas the other consists of RAD51C with XRCC3"]
  [source: PMID:12966089 "These RAD51-like proteins form two different complexes, but only the RAD51L2 (RAD51C) protein is a part of both complexes."]

- BCDX2 binds ssDNA, ss gaps, nicks (early pre-RAD51 role):
  [source: PMID:11751635 "BCDX2 binds single-stranded DNA and single-stranded gaps in duplex DNA, in accord with the proposal that the paralogs play an early (pre-RAD51) role in recombinational repair. Moreover, BCDX2 complex binds specifically to nicks in duplex DNA."]

- Both complexes bind Holliday junctions and replication forks with high specificity; ring-shaped (four-way junction DNA binding; located at forks/junctions):
  [source: PMID:20207730 "We show that both complexes bind with exceptionally high specificity to the DNA junctions with little binding observed elsewhere on the DNAs."]
  [source: PMID:20207730 "revealed a multimeric ring structure whose subunits are arranged into a flat disc around a central channel"]

- BCDX2 = RAD51-filament mediator via coupled ATPases (cryo-EM, single molecule); RAD51 filament = supramolecular fiber:
  [source: PMID:37344587 "BCDX2 stimulates the nucleation and extension of RAD51 filaments-which are essential for recombinational DNA repair-in reactions that depend on the coupled ATPase activities of RAD51B and RAD51C"]
  [source: PMID:37344587 "BCDX2 promotes RAD51 filament nucleation and extension, in events dependent upon BCDX2′s high-affinity ssDNA binding state induced by the coupled RAD51B and RAD51C ATPases."]

- BCDX2 vs CX3 act at different HR stages:
  [source: PMID:23149936 "In response to DNA damage, the BCDX2 complex acts downstream of BRCA2 recruitment but upstream of Rad51 recruitment. In contrast, the CX3 complex acts downstream of Rad51 recruitment"]

- HJ processing / branch migration & resolution (RAD51C/CX3, late HR). NOTE: RAD51C itself has no nuclease domain; the resolvase activity lost on RAD51C depletion is now attributed to GEN1 — RAD51C contributes to processing but is not itself an endonuclease:
  [source: PMID:14716019 "extracts from cells carrying mutations in the recombination/repair genes RAD51C or XRCC3 have reduced levels of HJ resolvase activity ... depletion of RAD51C ... caused a loss of branch migration and resolution activity"]
  [source: PMID:23108668 "XRCC3 functions jointly with GEN1 later in the pathway at the stage of Holliday junction resolution."]

- Early + late function; recruitment requires ATM/NBS1/RPA; required for CHK2 activation (checkpoint signaling):
  [source: PMID:19451272 "RAD51C recruitment depends on ataxia telangiectasia mutated, NBS1, and replication protein A, indicating it functions after DNA end resection but before RAD51 assembly."]
  [source: PMID:19451272 "RAD51C is required for activation of the checkpoint kinase CHK2 and cell cycle arrest in response to DNA damage"]

- Gene conversion / HR-mediated DSB repair; nuclear localization; ATP-binding domain required:
  [source: PMID:12966089 "non-conservative mutation of the putative ATP-binding domain severely reduces its function"]
  [source: PMID:12966089 "a RAD51L2-deficient cell line was found to have significantly reduced homology-directed repair of a DNA double-strand break by gene conversion"]
  [source: PMID:12966089 "the protein is localized to the nucleus ... provisionally identify a C-terminal domain that acts as a nuclear localization signal"]

- Replication fork protection & restart (ATP-hydrolysis dependent); FANCO/BROVCA patient mutations fail to protect forks:
  [source: PMID:26354865 "RAD51C and XRCC3 promote the restart of stalled replication in an ATP hydrolysis dependent manner by disengaging RAD51 and other RAD51 paralogs from the halted forks"]
  [source: PMID:26354865 "RAD51 paralogs prevent degradation of stalled forks and promote the restart of halted replication to avoid replication fork collapse"]

- Mitochondrial genome maintenance (Rad51/Rad51C/Xrcc3 in mitochondria; mtDNA copy number):
  [source: PMID:20413593 "Rad51 and the related HR proteins Rad51C and Xrcc3 exist in human mitochondria ... Depletion of Rad51, Rad51C, or Xrcc3 results in a dramatic decrease in mtDNA copy number"]

- Regulates Rad51 stability (cytoplasmic/perinuclear pools; ubiquitin-mediated proteolysis of Rad51):
  [PMID:16215984; quoted from the paper, not in our copy: we are able to detect endogenous Rad51C and Xrcc3 in human cells ... Rad51C plays an important role in regulating this [Rad51 ubiquitin-proteasome degradation] process]

- Mitotic protection: RAD51B/RAD51C depletion → G2/M arrest; paralogs protect against mitotic defects/aneuploidy:
  [source: PMID:23108668 "inhibition of RAD51B or RAD51C induces G2/M cell cycle arrest in HeLa cells"]

- PALB2-scaffolded HR complex (PALB2-BRCA2-RAD51C-RAD51):
  [source: PMID:24141787 "RAD51C is part of a novel protein complex that contains PALB2 and BRCA2"]

- SWSAP1 interaction (HR repair):
  "hSWS1·SWSAP1 is an evolutionarily conserved complex required for efficient homologous recombination repair" (PMID:21965664)

## Disease (UniProt)
- FANCO (Fanconi anemia complementation group O), biallelic; MIM:613390. His-258 variant characterized [PMID:20400963, PMID:24141787].
- BROVCA3 (familial breast-ovarian cancer 3), monoallelic; MIM:613399 [PMID:20400964, PMID:21990120, PMID:24141787].

## Structure/features (UniProt)
- ATP BINDING 125..132 (Walker A). MUTAGEN K131A abolishes function/HJ resolution. Phospho-Ser20. NLS motif 366..370.
- 7 cryo-EM structures (BCDX2). RecA_ATP-bd IPR020588; Rad51_C IPR013632; PANTHER PTHR46239 RAD51C.

## Curation decisions summary
- protein binding (GO:0005515, IPI ×15): MARK_AS_OVER_ANNOTATED (uninformative per guidelines; real interactors captured in complexes/core functions).
- crossover junction DNA endonuclease activity (GO:0008821, contributes_to, IBA+IMP): MARK_AS_OVER_ANNOTATED — RAD51C is a RecA-fold ATPase mediator, not a nuclease; resolvase activity reassigned to GEN1.
- Meiotic terms (GO:0000707, GO:0007131), telomere (GO:0000722), sister chromatid cohesion (GO:0007062), G2/M (GO:0010971), mitochondrion, perinuclear: KEEP_AS_NON_CORE.
- Core: HR mediator / RAD51 filament assembly (BCDX2), fork protection/restart, junction binding + late HR (CX3).

## 2026-10-06 update: BCDX2 vs CX3 (trigger PMID:42682019)
Targeted update alongside the new XRCC3 review (`genes/human/XRCC3/`).
- Correction: core function 2 previously attributed ATP-hydrolysis-dependent fork restart to a
  BCDX2-scoped core function. The review states fork protection involves both complexes
  [source: PMID:42682019 "both the BCDX2 and CX3 complexes participate in fork protection during replication stress"],
  while restart is CX3-specific [source: PMID:42682019 "only the CX3 complex participates in restarting stalled/collapsed replication forks"],
  consistent with the primary data [source: PMID:26354865 "Interestingly, unlike RAD51C and XRCC3, XRCC2 was dispensable for replication restart"].
  Restart moved to the CX3 core function (added GO:0031297 there); description edited accordingly.
- New assemblies: RAD51C bridges XRCC3 and RAD51D-XRCC2 in X3CDX2, which caps RAD51 filaments
  [source: PMID:41196948 "the XRCC3 complex stably caps the 5' termini of RAD51 filaments to promote homologous pairing"];
  independently DX2-CX3 / BCDX2-CX3 supercomplex [PMID:41772053]. No GO complex term exists for
  X3CDX2 (added as a suggested question).
- No annotation actions were changed. The legacy MARK_AS_OVER_ANNOTATED actions on GO:0005515 were
  left as-is (outside the scope of this targeted update).

## 2026-10-10 revision (PR #4409 review)
- All 14 GO:0005515 protein binding rows changed from MARK_AS_OVER_ANNOTATED to REMOVE, for
  consistency with the RAD51B, RAD51D and XRCC3 reviews: the generic term is uninformative, and the
  problem is lack of functional content, not a claim that exceeds the evidence. Removal does not
  dispute the interactions, which are captured by GO:0033063 / GO:0033065 and the core functions.
  This supersedes the note above that the legacy actions were left as-is.
- Completed the truncated PMID:41196948 quote ("...to promote homologous pairing").

## 2026-10-20 ORGANELLES batch 1 (mitochondrion rows)

- GO:0005739 rows: IEA GO_REF:0000044 ACCEPT (reason reworded and records the check: UniProt line is ECO:0000269 to
  PMID:20413593); IDA GO_REF:0000052 (HPA) ACCEPT; IDA PMID:20413593 ACCEPT. Actions unchanged.
- Added NEW GO:0042645 mitochondrial nucleoid, **IDA** PMID:29158291 (cached in this batch):
  [source: PMID:29158291 "Using subfractionation and mtDNA immunoprecipitation (mtDNA-IP), we find that RAD51C/XRCC3 is an integral part of the mitochondrial nucleoid that binds to mtDNA control regions within the D-loop"];
  [source: PMID:29158291 "Interestingly, substantial amounts of RAD51, RAD51C, and XRCC3 were still present in the nucleoid fraction even after salt extraction"];
  [source: PMID:29158291 "mitochondrial levels of RAD51C/XRCC3 and RAD51 were severely reduced upon mtDNA depletion, suggesting that RAD51C/XRCC3 is a new member of the mitochondrial nucleoid"].
- PMID:20413593's protease-protection result ("Rad51 in the mitochondrial fraction is largely resistant to proteinase
  K treatment") is for RAD51 only, so it is not used for RAD51C.
- core_functions locations unchanged: the mitochondrial/nucleoid pool is a genuine second location, but the core role
  is nuclear HR. (Observation: the mitochondrion rows are ACCEPT although the reviewer describes them as non-core;
  left as is for consistency across the three rows, outside this batch's scope.)
