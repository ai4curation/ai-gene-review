# ABCA1 review notes

Deep research status: `just deep-research-falcon human ABCA1 --fallback perplexity-lite` was launched after `just fetch-gene human ABCA1` and `just fetch-gene-pmids human ABCA1`; it timed out after 180 seconds without writing a provider artifact. This note records the local evidence used for the first-pass GO review.

## Core functional picture

ABCA1 is a multipass ABCA-family transporter whose defining function is ATP-coupled lipid movement at the plasma membrane/endosomal system. UniProt summarizes the molecular role as phospholipid translocation coupled to ATP hydrolysis [source: file:human/ABCA1/ABCA1-uniprot.txt "Catalyzes the translocation of specific phospholipids"] and apolipoprotein-dependent HDL biogenesis [source: file:human/ABCA1/ABCA1-uniprot.txt "transfer to apolipoproteins"]. Direct reconstitution assays support phosphatidylcholine, phosphatidylserine, and sphingomyelin transport [source: PMID:24097981 "ABCA1 actively exported or flipped phosphatidylcholine, phosphatidylserine, and sphingomyelin"] and show lipid-stimulated ATPase activity [source: PMID:24097981 "The same phospholipids stimulated the ATPase activity of these ABCA transporters"].

ABCA1-dependent HDL formation is tied to apoA-I and other exchangeable apolipoproteins. Tangier-disease studies show that loss or inhibition of ABC1 reduces apolipoprotein-mediated lipid efflux [source: PMID:10525055 "Blocking the expression or activity of ABC1 reduces apolipoprotein-mediated lipid efflux"] and place the protein at the plasma membrane [source: PMID:10525055 "The protein is incorporated into the plasma membrane"]. ApoA-I extracellular-loop mutants impair cholesterol efflux and apoA-I interaction [source: PMID:12084722 "apoA-I-stimulated cholesterol efflux"] [source: PMID:12084722 "direct interaction with apolipoprotein A-I"]. A later structural/mechanistic study supports extracellular phospholipid extraction/export [source: PMID:35974019 "ABCA1 extracts lipid from the outer face of the plasma membrane"].

ABCA1 is also strongly tied to cholesterol efflux and apolipoprotein E lipidation. The original Tangier/familial HDL-deficiency genetics paper named ABC1/CERP for intracellular cholesterol transport [source: PMID:10431236 "intracellular cholesterol transport"] [source: PMID:10431236 "cholesterol efflux regulatory protein"]. ApoE can bind ABCA1 and induce cholesterol efflux, generating nascent apoE/cholesterol/phospholipid particles [source: PMID:14754908 "apoE3-mediated cholesterol efflux"] [source: PMID:14754908 "nascent apoE3/cholesterol/phospholipid complexes"]. This supports Alzheimer-relevant ABCA1 placement in APOE lipidation and lipid homeostasis modules.

## Annotation review decisions

Accept as core: ABC transporter/ATP binding and hydrolysis terms, ATPase-coupled transmembrane/lipid-carrier activity, floppase/phospholipid transfer terms, cholesterol transport/efflux/homeostasis, apoA-I/apolipoprotein binding or receptor activity, HDL assembly/reverse cholesterol transport, and direct plasma-membrane/endosomal membrane localizations.

Keep as non-core: experimentally plausible context terms such as apoA-I-triggered Cdc42/GPCR signaling, inflammatory/cytokine or LPS response, endothelial shear/LDL/nutrient response, ER/Golgi/perinuclear trafficking, lysosome or platelet dense-granule phenotypes, protein secretion/signal release, and phagocytic vesicle/membrane raft localization. These are credible ABCA1 biology but not the primary molecular function.

Mark as over-annotated: generic `protein binding`, broad signaling-receptor or ATPase-binding annotations, and other partner-binding labels that do not capture ABCA1's informative activity.

Modify: broad or misleading transport labels should be redirected to lipid-specific terms, especially cholesterol transport/transfer or phospholipid translocation/ATPase-coupled intramembrane lipid carrier activity.

## 2026-06-20 second-pass audit

The second-pass audit confirmed the existing ABCA1 review and manual reference metadata. No annotation action changes were needed: ABCA1 remains curated as an ATP-driven phospholipid/cholesterol transporter that enables apolipoprotein-dependent lipid efflux, HDL biogenesis, and APOE lipidation, with inflammatory, signaling, vesicle, secretion, trafficking, and generic binding annotations kept non-core or over-annotated unless they directly reflect lipid-transport biology.

## 2026-11-13 ORGANELLES Golgi batch 1 (Golgi apparatus rows)

Row: GO:0005794 Golgi apparatus, IEA GO_REF:0000107 (Ensembl projection from mouse Abca1 P41233 / ENSMUSP00000030010), located_in. No Golgi sub-compartment rows.

Checks:
- Donor: QuickGO shows mouse P41233 Golgi apparatus IDA PMID:10878804 (MGI). That paper is abstract-only in the cache and the abstract does not mention the Golgi; it reports "the acquisition of phagocytic behaviour by ABC1 transfectants" [PMID:10878804], so the localization assay could not be read. (P41233 also carries an ISO from human O95477.)
- Human UniProt lists only cell membrane and endosome (curated, ECO:0000269); no Golgi line.
- Own-gene evidence: stably transduced wild-type HA-ABCA1 in HEK293H cells. "A minor intracellular HA-ABCA1 expression was found in the Golgi-apparatus" and the Golgi marker was giantin ("To label the Golgi-apparatus and endosomes, double-labeling was performed using rabbit anti-Giantin") [PMID:20025763]; brefeldin A lowered surface ABCA1 by about 60% in the same paper.

Outcome: KEEP_AS_NON_CORE stays (rule 7: direct evidence on the gene, wild-type transit pool, as for ABCA4). Close alternative MARK_AS_OVER_ANNOTATED (overexpressed protein, transit not residence); endogenous ABCA1 imaged with a Golgi marker in macrophages or hepatocytes would settle it. No Golgi membrane row: topology does not force a sub-compartment on a transit pool. Added references PMID:20025763 and PMID:10878804.

## 2026-11-23 ORGANELLES endosome batch 1

- Endosome rows (IDA PMID:24097981; IEA GO_REF:0000044 mapping the UniProt "Endosome {ECO:0000269|PubMed:24097981}" item): ACCEPT -> KEEP_AS_NON_CORE on both.
- Lines read: PMID:24097981 (full text) shows transfected 1D4-tagged ABCA1 in COS7 cells at "the plasma membrane and intracellular endosomes" with only calnexin as a marker; PMID:20025763 (full text) shows stably expressed HA-ABCA1 in HEK293H colocalising "rarely" with EEA1; PMID:14747463 (abstract only) puts adenoviral ABCA1-GFP in endosomes shuttling between late endosomes and the cell surface in human fibroblasts.
- Verdict: a real wild-type recycling pool of a plasma-membrane transporter, but every line is tagged or overexpressed and the floppase/apoA-I lipidation activity is shown in proteoliposomes and at the plasma membrane, so non-core. The retroendocytic efflux model is the reason ACCEPT is the close alternative.
- No stage row: EEA1 (early) in HEK293H versus late endosomes in fibroblasts disagree, and neither is on endogenous protein.
- Removed GO:0005768 endosome from both core_functions.locations (activity not shown there).
