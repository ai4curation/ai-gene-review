# SRP68 (Q9UHB9) review notes

## Identity / overview
SRP68 is the 68 kDa subunit of the signal recognition particle (SRP), a cytosolic ribonucleoprotein
(7SL RNA + 6 proteins: SRP9, SRP14, SRP19, SRP54, SRP68, SRP72). SRP68 and SRP72 form the
heterodimeric "S-domain" component that binds the large/S-domain of 7SL RNA and remodels the RNA
into the conformation required for SRP function and for SRP receptor docking.

- UniProt FUNCTION: "Component of the signal recognition particle (SRP) complex, a ribonucleoprotein
  complex that mediates the cotranslational targeting of secretory and membrane proteins to the
  endoplasmic reticulum (ER)" [file:human/SRP68/SRP68-uniprot.txt].
- SUBUNIT: "Heterodimer with SRP72"; "Within the SRP complex, interacts (via C-terminus) with SRP72
  (via N-terminus)" [file:human/SRP68/SRP68-uniprot.txt].
- DOMAIN: "The N-terminus is required for RNA-binding." Region 52-252 = RNA-binding; region 588-610 =
  required for interaction with SRP72 [file:human/SRP68/SRP68-uniprot.txt].

## Key functional evidence
- RNA remodeling / 7SL (7S) RNA binding: PMID:24700861 "SRP RNA remodeling by SRP68 explains its role
  in protein translocation" (crystal structure of SRP68-RBD with SRP19 + 7SL RNA). IMP for 7S RNA
  binding from PMID:27899666.
- SRP68-SRP72 heterodimer and ribosome interaction: PMID:27899666, PMID:28369529 (X-ray structures).
- Cryo-EM of SRP-RNC-SR: PMID:34020957 "Receptor compaction and GTPase rearrangement drive SRP-mediated
  cotranslational protein translocation into the ER" (FUNCTION evidence; not in local cache).
- Nucleolar pool: PMID:10618370 "Signal recognition particle components in the nucleolus" — SRP proteins
  including SRP68 traffic through the nucleolus during SRP assembly. UniProt records nucleolus + cytoplasm.
- ER association: PMID:28369529 (SUBCELLULAR LOCATION: Endoplasmic reticulum). MUTAGEN F590L "Diminished
  localization to endoplasmic reticulum" reflects SRP72-dependent ER targeting.

## Annotation review decisions
- Core MF: SRP/7SL (7S) RNA binding (GO:0008312) + signal recognition particle binding (GO:0005047).
  Core CC: signal recognition particle, ER targeting (GO:0005786) / SRP (GO:0048500).
  Core BP: SRP-dependent cotranslational protein targeting to membrane (GO:0006614) and the
  signal-sequence-recognition child (GO:0006617).
- GO:0030942 "endoplasmic reticulum signal sequence receptor activity" (IEA/InterPro): the SRP receptor
  (signal-sequence-receptor) activity is a property of the SRP receptor (SRPR/SRPRB), not of SRP68 itself,
  which is a 7SL-RNA-binding scaffold subunit. The InterPro mapping over-extends. MARK_AS_OVER_ANNOTATED.
  (Some sources also use SSR for the TRAP complex; not SRP68.)
- GO:0009410 "response to xenobiotic stimulus" (IDA, PMID:18089836): SRP68/SRP72 were pulled out as
  binding targets of the anticancer drug TAS-103 on drug-immobilized affinity beads; this is an
  affinity-capture observation, peripheral to SRP68's core SRP function. KEEP_AS_NON_CORE.
- GO:0005730 nucleolus: real (PMID:10618370) but reflects SRP assembly trafficking, not the core ER
  targeting site of action. KEEP_AS_NON_CORE.
- protein binding (GO:0005515) IPI rows: many are SRP72 (O76094) or SRP19 (P09132) captures — i.e. the
  informative interactions are already captured by GO:0005047/GO:0019904; CFTR (P13569) captures are from
  CFTR-interactome screens. Bare protein binding kept as KEEP_AS_NON_CORE per guidelines.
- GO:0043022 ribosome binding (contributes_to, IMP PMID:27899666): SRP68/72 contribute to SRP-ribosome
  interaction; supported. KEEP as supporting (not the single core MF but valid).

## Disease
Biallelic SRP68 variants -> severe congenital neutropenia (SCN10) [PMID:32273475]. Not a GO BP per se.
</content>

## Falcon deep-research findings (incorporated 2026-06)
- Reconstituted human SRP shows the SRP68/72 heterodimer binds the 80S ribosome with ultrasensitive, avidity-driven nanomolar affinity dominated by the SRP72 C-terminus [source: PMID:30649417 "Ultrasensitive binding of SRP68/72 indicates avidity by multiple binding sites that are dominated by the C-terminus of SRP72"]. Added to ribosome binding (GO:0043022) supported_by.
- SRP54 binds the ribosome via a two-step mechanism while SRP RNA alone does not bind the ribosome [source: PMID:30649417 "SRP RNA does not bind to the ribosome, while SRP binds with nanomolar affinity involving a two-step mechanism of the key-player SRP54"].
- A modern nucleolar phase of SRP assembly: SRP proteins (incl. SRP68) associate with scores of nucleolar/ribosome-biogenesis factors and require an intact nucleolus for proper localization; some SRP proteins are in Cajal bodies [source: PMID:38858088 "an intact organelle is required for their proper localization"]. Added to nucleolus (GO:0005730) supported_by.
- SRP and ribosomes are assembled in the same condensate (nucleolus), suggesting coordinated biogenesis [source: PMID:38858088 "the SRP and ribosomes are assembled in the same biomolecular condensate: the nucleolus"].
- Disease: biallelic germline SRP68 loss-of-function variants cause severe congenital neutropenia, with patient granulopoiesis defects, ER stress (spliced XBP1) and p53-pathway activation [PMID:32273475 (Haematologica 2021; abstract not in PubMed, verified by title/journal and the MeSH terms Neutropenia and Congenital Bone Marrow Failure Syndromes)]. Reference added (already cited in description).
- SRP68 remains best classified as a non-enzymatic RNA-binding S-domain scaffold; SRP54 is the signal-sequence/receptor GTPase subunit (consistent with existing review framing).

## 2026-11-06 ORGANELLES ER batch 4 (endoplasmic reticulum rows)

- Rows: GO:0005783 IEA (GO_REF:0000044, SL-0095 curated from PMID:28369529), EXP (PMID:28369529), TAS (PMID:10618370).
- PMID:28369529 (full text): [source: PMID:28369529 "Both wild-type SRP72 and SRP68 showed uniform coincidence with an ER marker"]; F590L loses ER co-localization. PMID:10618370: GFP-SRP68 [source: PMID:10618370 "SRP68 also accumulated in the ER, consistent with its affinity for the ER-bound SRP receptor."]. Both are tagged/overexpressed constructs, consistent with the textbook SRP cycle.
- Outcome: all three stay ACCEPT (core, recruited pool where the targeting hand-over happens; AMBRA1 precedent). No TM or signal peptide, so root only.
