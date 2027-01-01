# CYP1A1 (cytochrome P450 1A1) — review notes

UniProtKB P04798 (CP1A1_HUMAN), 512 aa, HGNC:2595. AHR-inducible CYP1-family heme-thiolate
monooxygenase. EC=1.14.14.1 (main) and EC=4.2.1.152 (NADPH-independent hydroperoxide dehydratase,
UniProt second EC).

## Deep research status
`just deep-research human CYP1A1 --provider perplexity` was attempted twice and failed: once with a
uv dependency-resolution error (offline), once online with "Provider 'perplexity' not available.
Available: asta, openscientist, claude_code". No provider file was generated and none was fabricated.
The review is grounded in CYP1A1-uniprot.txt, the seeded GOA, cached `publications/PMID_*.md`, cached
`reactome/R-HSA-*.md`, and the existing human CYP1B1 and mouse Cyp1a1 reviews for consistency. PubMed
MCP was used to fetch metadata/abstracts for PMID:19965576 and PMID:22736759.

## Core biology (with provenance)
- P450 monooxygenase: [source: file:human/CYP1A1/CYP1A1-uniprot.txt "A cytochrome P450 monooxygenase involved in the metabolism of"]
  various endogenous substrates (fatty acids, steroid hormones, vitamins) plus xenobiotics; inserts one
  O atom using NADPH-cytochrome P450 reductase electrons.
- Estrogen hydroxylation: chiefly 2-OH of E2/E1. [source: PMID:11555828 "CYP1A2 showed the highest 2-hydroxylation activity,"]
  followed by CYP1A1; [source: PMID:15805301 "All CYP1A1 variants catalyzed the formation of 2-, 4-, 6alpha-,"]
  and 15alpha-hydroxylated estrogens, 2-OH the major product.
- PUFA oxidation: AA mainly (omega-1)-hydroxylated (19-OH-AA), minor epoxygenase; [source: PMID:15041462 "17,18-olefinic bond of EPA was epoxidized to 17(R),18(S)-EETeTr with nearly"]
  absolute regio/stereoselectivity. [PMID:15041462] also reports "The absence of omega-hydroxylation for
  both substrates" — so CYP1A1 is an omega-1, not omega, hydroxylase (relevant to GO:0102033 below).
- DHA/omega-3 epoxidation: [source: PMID:19965576 "respectively, was preferentially epoxidized."] (the last double
  bond, omega6 in AA or omega3 in EPA and DHA). UniProt records RHEA:52120 (19,20-epoxide) and RHEA:52124
  (diastereomer) for DHA with ECO:0000269|PubMed:19965576. According to PubMed, DOI 10.1194/jlr.M003061.
- AA epoxidation to EETs: [source: PMID:20972997 "P4502D6-, P4501A1-, and P4501B1-mediated conversion of AA into EETs and to"]
  DHETs; 8,9-/11,12-/14,15-EET.
- Retinol oxidation: [source: PMID:10681376 "CYP1A1 and CYP1B1 SUPERSOMES both exhibited exceptionally high"]
  activities; may contribute to extrahepatic retinoic-acid synthesis.
- Vitamin D 24-hydroxylation: CYP3A4 paper notes CYP1A1 had high 24-hydroxylase activity toward
  1-alpha-OH-vitamin D2 [PMID:15546903]. According to PubMed, DOI 10.1210/jc.2004-0966. KEEP_AS_NON_CORE
  (mouse review marked this over-annotated for lack of direct mouse data; the human IDA is direct, so
  this review differs and says so in the row reason).
- Xenobiotic metabolism: AHR target gene; CYP1A1 among enzymes tested for acetaminophen bioactivation
  [source: PMID:19219744 "using nine human recombinant CYP enzymes: CYP1A1, CYP1A2, CYP2A6, CYP2B6,"].
- Location: ER membrane (microsomal) primary; a bimodally targeted mitochondrial pool imported via
  TOMM40 (UniProt SUBCELLULAR LOCATION / SUBUNIT, by similarity to rat P00185).

## RHEA backing: RHEA:39779 (EPA epoxygenase) and RHEA:52120 (DHA epoxygenase)
Both are NoTermFound in `projects/RHEA/rhea2go.sssom.yaml`, with proposed names "eicosapentaenoate
epoxygenase activity" and "docosahexaenoate epoxygenase activity" (sibling of GO:0008392). UniProt carries
both reactions for CYP1A1 with ECO:0000269 experimental evidence:
- RHEA:39779 [file:human/CYP1A1/CYP1A1-uniprot.txt] Evidence=PubMed:15041462, PubMed:19965576; PhysiologicalDirection=left-to-right.
- RHEA:52120 [file:human/CYP1A1/CYP1A1-uniprot.txt] Evidence=PubMed:19965576; PhysiologicalDirection=left-to-right.

Both proposed as top-level `proposed_new_terms` (proposed_parent GO:0016705, the superclass shared by
GO:0008392 arachidonate epoxygenase [via GO:0008391] and GO:0071614 linoleic acid epoxygenase; GO:0016712
noted as the more specific flavoprotein-donor superclass). RHEA:39779/52120 mapped as **narrowMatch**
because each proposed term names a general per-substrate epoxygenase (like GO:0008392, which carries no
single RHEA) and the RHEA is one regioisomer; stated in each justification. Backed in core_functions via
`proposed_molecular_function` (molecular_function unset), directly_involved_in GO:0006631 (ACCEPTed).

No NEW annotation rows were created for CYP1A1 (conservative): the EPA/DHA epoxygenase MF rows do not
exist in GOA and no suitable existing term was MODIFYable to them (the only broad class EXP row,
GO:0016712, is the correct catalytic class for the whole enzyme and is ACCEPTed, not re-pointed to a
single substrate).

## Gap check (go-ontology go-edit.obo, origin/master 1fa35227b, 2026-12-08; stanza-aware regex search)
- `RHEA:39779`: 0 hits. `RHEA:52120`: 0 hits. (Also 0 for RHEA:39780/39783/52121/52124/52172/52176/51080-92.)
- `name:` matching "epoxygenase": GO:0008392 arachidonate epoxygenase, GO:0008404 (14,15), GO:0008405
  (11,12), GO:0106301 (5,6), GO:0106302 (8,9) arachidonate; GO:0071614 linoleic acid epoxygenase;
  GO:0019373 epoxygenase P450 pathway (a BP). No eicosapentaenoate/EPA or docosahexaenoate/DHA epoxygenase.
- Any stanza matching "eicosapentaen|docosahexaen|EPA|DHA|17,18-epoxy|19,20-epoxy": no fatty-acid
  epoxygenase term; only unrelated hits (e.g. GO:0034016 polyenoic fatty acid isomerase).
- is_a check for proposed parent: GO:0008392 -> GO:0008391 arachidonate monooxygenase -> GO:0004497 +
  GO:0016705; GO:0071614 -> GO:0004497 + GO:0016705. Shared superclass GO:0016705 chosen as proposed_parent;
  GO:0016712 (is_a GO:0004497 + GO:0016705; EC:1.14.14.1 narrowMatch) is the precise CYP superclass noted.
- Positive control: a search for `name: .*epoxygenase` returns GO:0008392 and GO:0071614, so the search
  reads the file correctly.

## Annotation review summary (129 rows)
Core (4 core_functions): GO:0016712 catalytic class (xenobiotic metabolism); GO:0101021 estrogen
2-hydroxylase (estrogen metabolism); proposed EPA epoxygenase and DHA epoxygenase (fatty acid metabolism).
Key decisions:
- Catalytic generics refined to GO:0016712: GO:0004497, GO:0016705, GO:0016491 (MODIFY). GO:0016679
  (oxidoreductase on diphenols) REMOVE (wrong chemistry, over-propagated). GO:0008395 steroid hydroxylase
  (IBA+IEA) MODIFY -> GO:0101021 + GO:0101020 (with propagation_review on the IBA).
- GO:0102033 long-chain fatty acid omega-hydroxylase MODIFY -> GO:0120319 omega-1 hydroxylase: CYP1A1 is
  an omega-1 (19-OH), not omega (20-OH), hydroxylase [PMID:15041462 absence of omega-hydroxylation]; the
  omega-1 term is also separately IDA-annotated. Not REMOVE (defer to curator; same paper supports omega-1).
- Estrogen/PUFA/retinol/vitamin D substrate activities: KEEP_AS_NON_CORE (genuine human EXP/IDA, secondary).
- GO:0005515 bare protein binding (IPI x2): REMOVE (protein-binding policy).
- mitochondrion/mito inner membrane: KEEP_AS_NON_CORE per root-organelle policy (real bimodal pool; not
  refined away). ER membrane ACCEPT (core).
- Response-to-X terms (GO_REF:0000107 rat ortholog transfers): classic AHR inducers (TCDD, 3-MC, Aroclor,
  food, vitamin A, genistein, xenobiotic) KEEP_AS_NON_CORE; non-specific stress/exposure (hypoxia,
  nematode, herbicide, iron(III), LPS, immobilization, arsenic, hyperoxia, copper, diphenyl ether)
  MARK_AS_OVER_ANNOTATED. Developmental terms (liver/eye/digestive-tract development, hepatocyte
  differentiation, parturition) REMOVE as over-propagations. GO:1900087 G1/S KEEP_AS_NON_CORE (rat IEP:
  CYP1A1 limits AHR activation by metabolising ligand).
Counts recorded in the YAML. No source_defects asserted (the apparent UniProt mis-citation of PMID:19965576,
an epoxidation-characterisation paper, as evidence for antiport-unrelated DHA reactions is not relevant here;
it correctly supports the DHA epoxidation reactions).
