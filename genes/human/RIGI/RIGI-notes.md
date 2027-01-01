# RIGI (RIG-I, DDX58; UniProt O95786) review notes

## 2026-11-26 de novo review, co-review with Singleton-Merten syndrome 2

### Provenance of this session

- `just fetch-gene human RIGI`: 199 GOA rows (194 after seeding), 65 cited PMIDs, 42 Reactome TAS rows.
- Deep research: Falcon and Perplexity providers are not available in this environment (no credentials;
  `just deep-research-falcon human RIGI --fallback perplexity-lite` failed with "Provider 'perplexity' not available").
  Asta ran (`RIGI-deep-research-asta.md`, a retrieval list, used only as a recall checklist). An OpenScientist deep
  research job and an OpenScientist hypothesis job (Hel2i gate variants) were launched; see the end of this file for their state.
- Own literature search: PubMed queries `Singleton-Merten syndrome (DDX58 OR RIG-I OR RIGI)` (22 hits) and
  `(DDX58 OR RIG-I) AND gain-of-function AND variant AND (interferonopathy OR glaucoma OR aortic calcification OR lupus)` (14 hits),
  all read at abstract level and the mechanistic papers at full text where PMC had them.
- Every cited reference was read in the repository cache. 26 of the 65 GOA references are abstract-only; rows whose
  evidence could not be seen there are UNDECIDED or defer to the curator, never REMOVE.
- Reproducible structural and variant analysis: `RIGI-bioinformatics/RESULTS.md`.

### What RIG-I is and does

- Cytosolic pattern recognition receptor for RNA. Ligand: blunt-ended base-paired RNA with a 5'-triphosphate
  [source: PMID:19576794 "High affinity binding of RNA to RIG-I requires double-stranded RNA with a 5′-triphosphate"] or a
  5'-diphosphate [source: PMID:25119032 "Here, we show that a diphosphate at the 5′-end of blunt-ended, base-paired RNA is in fact sufficient to activate RIG-I."].
- Synthetic single-stranded 5'-triphosphate RNA does not activate it
  [source: PMID:19576794 "synthetic single-stranded 5' triphosphate oligoribonucleotides were unable to bind and activate RIG-I"].
- Signals through MAVS: [source: PMID:28469175 "In the cell-free assay, MAVS aggregation was dependent on RIG-I, as vRNA could not induce MAVS aggregation in Rig-i−/− cell lysate under the same condition."]
- CARD ubiquitination by TRIM25 is needed for antiviral signalling
  [source: PMID:17392790 "gene targeting demonstrates that TRIM25 is essential not only for RIG-I ubiquitination but also for RIG-I-mediated interferon- production and antiviral activity in response to RNA virus infection"];
  Riplet/RNF135 recognises RIG-I oligomerised on dsRNA
  [source: PMID:31006531 "RIPLET uses its dimeric structure and a bivalent binding mode to preferentially recognize and ubiquitinate RIG-I pre-oligomerized on dsRNA."].
- Autoinhibition: [source: PMID:17190814 "In resting cells, RIG-I is maintained as a monomer in an autoinhibited state, but during virus infection and RNA binding it undergoes a conformation shift that promotes self-association and CARD interactions with the IPS-1 adaptor"].
- The ATPase is a proofreading device, not a signal relay:
  [source: PMID:30270105 "ATP binding facilitates dsRNA engagement but, interestingly, makes RIG-I promiscuous, explaining the constitutive signaling by Singleton-Merten syndrome-linked mutants that bind ATP without hydrolysis."]
  and [source: PMID:30270105 "RIG-I translocates directionally from the dsRNA end into the stem region, and the 5'ppp end ... throttles ... translocation to provide a mechanism for threading and building a signaling-active oligomeric complex."].
- Indirect DNA sensing through RNA polymerase III:
  [source: PMID:19631370 "Here, we show that the cytosolic poly(dA-dT) DNA is converted into 5'-ppp RNA to induce IFN-beta through the RIG-I pathway."];
  human-specific dependence [source: PMID:19609254 "Altogether these results indicate that RIG-I and IPS-1 were critical for poly(dA-dT)-triggered type IFN induction in human cells, but were dispensable for these responses in murine immune cells."].
- Zinc site in the C-terminal domain [source: PMID:18243112 "The zinc coordination site is essential for RIG-I signaling and is also conserved in MDA5 and LGP2, suggesting related RD domains in all three enzymes."].
- Non-immune observations (single study): actin cytoskeleton, membrane ruffles, tight junctions, migration
  [source: PMID:19122199 "Here we report that retinoic acid-induced gene-I (RIG-I), an important viral RNA recognition molecule, is associated with the actin cytoskeleton and localizes predominantly to actin-enriched membrane ruffles in non-polarized epithelial cells."].

### Disease: Singleton-Merten syndrome 2 (MONDO:0014575) is a gain of function

- First report: [source: PMID:25620203 "Functional assays revealed that DDX58 alterations confer constitutive activation and thus lead to increased interferon (IFN) activity and IFN-stimulated gene expression."] (p.Glu373Ala, p.Cys268Phe).
- Mechanism of the ATPase-site class:
  [source: PMID:26609812 "Collectively, we find that SMS mutations phenocopy the structure-derived E373Q mutation in motif II, which is designed to trap RIG-I in an ATP-bound state."];
  [source: PMID:26609812 "Biochemical studies and cryo-electron microscopy identify a 60S ribosomal expansion segment as a dominant self-RNA that is stably bound by ATPase deficient RIG-I."];
  [source: PMID:30047865 "The structure of RIG-I C268F in complex with double-stranded RNA reveals that C268F helps induce a structural conformation in RIG-I that is similar to that induced by ATP."].
- Mechanism of the Hel2i gate class:
  [source: PMID:35580046 "We showed that the mutations cause a loosened latch-gate engagement in apo RIG-I, which in turn gradually dampens its self RNA (Cap2 moiety:m7G cap and N1-2-2'-O-methylation RNA) proofreading ability, leading to increased immunopathy."];
  p.Gln517His with classic severe disease [source: PMID:30574673 "RESULTS: We demonstrate a DDX58 autosomal dominant gain-of-function mutation, with constitutive upregulation of type I interferon."];
  p.Glu510Val [source: PMID:33495304 "Evaluating the blood interferon signature and cutaneous scRNA sequencing data from Family A, we have uncovered a striking cell type and tissue specific response."];
  p.Asp550Tyr [source: PMID:41467011 "The D550Y mutation disrupts RIG-I autoinhibitory conformation, which leads to RIG-I activation and upregulation of IFN-I signaling."];
  p.Asp550Ala [source: PMID:38752537 "This study presented a novel DDX58 variant (c.1649A>C [p.Asp550Ala]) in a family with childhood glaucoma."].
- CARD2 latch: [source: PMID:36261300 "The DDX58 R109C variant is a gain-of-function mutation, elevating type I IFN signaling due to reduced autoinhibition, which leads to RIG-I hyperactivation, increased RIG-I K63 ubiquitination, and MAVS aggregation."]
  Caution from the local analysis: 14 alleles in gnomAD v4 and a ClinVar VUS, so not a penetrant Mendelian allele.
- Self RNA ligands: [source: PMID:42459549 "Subsequent native RNA immunoprecipitation confirmed a prominent and specific interaction between RIG-IC268F and Y-RNAs, a family of four structurally similar non-coding RNAs."];
  [source: PMID:41171879 "Sequencing of RIG-I E373A-bound RNA from kidney-derived cells identified short noncoding Y-RNA."].
- Animal models: [source: PMID:33119735 "We report the spontaneous development of psoriasis-like skin lesions as an SMS-like symptom in transgenic mice harboring one of the RIG-I SMS variants, E373A."];
  [source: PMID:41171879 "We observed that mice expressing the RIG-I patient variant E373A spontaneously developed lupus-like nephritis."].
- Tissue mechanism for glaucoma (single study, abstract only): interferon-beta reduces trabecular meshwork cell viability through autophagy (PMID:38752537).
- Constraint (computed, `RIGI-bioinformatics/RESULTS.md`): pLI about 0, loss-of-function observed/expected 0.90. Heterozygous loss of RIG-I is
  tolerated, so the dominant disease cannot be haploinsufficiency. No dominant-negative mechanism is supported: disease alleles increase, not block, signalling.

### Structural placement of variants (computed; see RESULTS.md)

- Two classes. ATPase site: Cys268 (P-loop, 3.8 A from nucleotide) and Glu373 (DECH motif II, 3.1 A from the gamma-phosphate mimic, 100 percent conserved).
  Hel2i gate: Glu510, Gln517, Asp550, more than 30 A from the nucleotide, on the surface that faces RNA in the active state and CARD2 in the duck apo
  structure 4A2W; Arg109 is on the CARD2 side of the same interface.
- PDB 6GPG is the C268F protein and 9KU4 the E373A protein (checked residue by residue). Both are in the closed helicase arrangement without nucleotide,
  but so is one nucleotide-free wild-type crystal form (5F9F), so the closure is consistent with, not proof of, a variant-specific effect.
- Numbering: literature numbering equals UniProt O95786-1 numbering; no residue mapping needed.

### Annotation decisions worth recording

- 56 bare `protein binding` IPI rows REMOVE (uninformative, interaction not disputed); 11 UNDECIDED where the cached text does not show the interaction. That is 67 `GO:0005515` rows in all; the 57th REMOVE in the file is the `GO:0005525` GTP-binding row below, not a protein-binding row.
- GO:0005525 GTP binding (IMP, PMID:21233210): REMOVE with a `WRONG_GENE_PRODUCT` source defect at PROBABLE/CHECK. The GTP dependence in that paper is ARL16's
  [source: PMID:21233210 "ARL16 (T37N) and ARL16Δ45–54, which were restricted to the GTP-disassociated form, did not interact with RIG-I and also lost the inhibitory function."].
- GO:0003724 RNA helicase activity (IMP and EC2GO): MARK_AS_OVER_ANNOTATED. The IMP paper measures ATPase, not unwinding
  [source: PMID:19211564 "Point mutants to RIG-I motif V (motif V*) retained RNA-dependent ATP hydrolysis activity."]. Same conclusion as the IFIH1 review.
- GO:0003690 double-stranded DNA binding (IEA from mouse): MARK_AS_OVER_ANNOTATED; DNA sensing is indirect through RNA polymerase III.
- ssRNA binding (IBA, IEA, IMP): KEEP_AS_NON_CORE.
- Cytokine rows from PMID:24409285 rest on ligand choice (poly(I:C)LL), with no RIG-I perturbation. They split by verdict: GM-CSF (`GO:0032725`), interleukin-8 (`GO:0032757`) and the generic gene-expression row (`GO:0010628`) are MARK_AS_OVER_ANNOTATED; interleukin-6 (`GO:0032755`) is KEEP_AS_NON_CORE, and only because PMID:21957149 knocks RIG-I down.
- One NEW annotation proposed: `GO:0010494` cytoplasmic stress granule, a location rather than a function. RIG-I already carries its defining activity terms (GO:0038187, GO:0003725, GO:0016887, GO:0039529, GO:0140374), so no new function is proposed.

### Family, GO-CAM and module work in the same change

- PANTHER PTHR14074 family review: `interpro/panther/PTHR14074/PTHR14074-review.yaml`.
- GO-CAM reviews for the eight models containing RIG-I (see `gocams/index.tsv`).
- Module `modules/rig_i_signaling.yaml` updated with the RIG-I annotons.

### Curation backlog (not knowledge gaps)

- The variant in the anifrolumab case report PMID:40913606 is not in the abstract; add it to `RIGI-bioinformatics/variants.yaml` when the full text is available.
- ClinVar lists p.Leu639Pro and p.Glu330Lys as likely pathogenic from single submitters with no publication; not used as disease evidence.
- MAVS, TRIM25, RNF135, DHX58 have no gene review in this repository yet.

### 2026-12-18 -- corrections after review of PR 7281

- The two lines above were wrong until today and are corrected in place; recording the corrections here as well, since the journal is where the provenance belongs.
  - "57 bare `protein binding` IPI rows REMOVE" was off by one. There are 67 `GO:0005515` rows: 56 REMOVE and 11 UNDECIDED. The 57th REMOVE in the file is `GO:0005525` GTP binding, which the same note already describes two bullets down -- so the figure double-counted that row as a protein-binding one.
  - "No NEW annotations proposed" predated the `GO:0010494` cytoplasmic stress granule row and was not updated when that row was added. The claim it was defending is still true and is now stated as such: no new *function* is proposed, only a location.
- `GO:0032757` positive regulation of interleukin-8 production moved from KEEP_AS_NON_CORE to MARK_AS_OVER_ANNOTATED. It is IDA from PMID:24409285 with attribution resting only on the poly(I:C)LL ligand, which is the same position as the GM-CSF row from the same experiment, already marked over-annotated. Interleukin-6 is separable because PMID:21957149 knocks RIG-I down; no cached publication perturbs RIG-I and measures interleukin-8. Tallies become 81 ACCEPT / 57 REMOVE / 23 KEEP_AS_NON_CORE / 12 UNDECIDED / 9 MARK_AS_OVER_ANNOTATED / 8 TOO_GENERAL / 4 MODIFY / 1 NEW.
- Both `GO:0003727` synthesis rows (IBA `GO_REF:0000033`, IEA `GO_REF:0000120`) now cite the positive half of their own argument. They had carried only the PMID:19576794 sentence that synthetic single-stranded 5'-triphosphate RNA "were unable to bind and activate RIG-I" -- counter-evidence -- while the reason asserted that RIG-I can bind single-stranded RNA in vitro. The PMID:19211564 motif IV/V/VI result that shows the positive half was on the IMP row only and is now on all three.
