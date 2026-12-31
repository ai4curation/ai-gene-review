# APP - Amyloid Precursor Protein (Human) Notes

## Overview

Human APP (P05067) is the ortholog of mouse App. The biology is essentially identical - a type I transmembrane protein that undergoes regulated intramembrane proteolysis (RIP) to produce multiple bioactive fragments.

**Key difference from mouse**: Human APP is directly relevant to Alzheimer's disease pathology. The human Abeta sequence differs slightly from mouse, and human Abeta is more prone to aggregation. AD mouse models often use humanized APP.

## Splice Isoforms

| Isoform | UniProt | Length | Domains | Expression |
|---------|---------|--------|---------|------------|
| APP770 | P05067-1 | 770 AA | KPI + OX-2 | Peripheral, microglia |
| APP751 | P05067-8 | 751 AA | KPI only | Peripheral tissues |
| APP695 | P05067-4 | 695 AA | No KPI | Neuronal (predominant in brain) |
| L-APP677 | P05067-3 | 677 AA | No KPI | Leukocytes |
| APP305 | P05067-2 | 305 AA | Truncated | Limited data |

## Cleavage Products

Same as mouse - see mouse App notes for details:
- sAPPalpha (neuroprotective)
- sAPPbeta (soluble product of beta-secretase cleavage)
- Abeta40/42 (neurotoxic, AD pathogenic)
- AICD (nuclear signaling)
- N-APP (see retraction below)

## Familial AD Mutations

APP variants can change total peptide production, the distribution of peptide lengths or aggregation. Some variants cause prominent cerebral amyloid angiopathy.

| Mutation | Position | Effect |
|----------|----------|--------|
| Swedish | K670N/M671L | Increases total Abeta |
| London | V717I | Increases Abeta42/40 ratio |
| Flemish | A692G | Increases Abeta aggregation |
| Arctic | E693G | Increases protofibril formation |
| Iowa | D694N | Associated with cerebral amyloid angiopathy |

## Human APP sequence and dosage

Human and rodent amyloid-beta differ at positions 5, 10 and 13.
Many mouse models express human APP. Extra APP dosage in trisomy 21
contributes to amyloid accumulation.

- The original precursor sequence is indexed under Kang et al. in
  [file:human/APP/APP-uniprot.txt] (DOI 10.1038/325733a0).
- The Swedish substitution enhances beta-site cleavage
  [source: file:human/APP/APP-uniprot.txt "Swedish mutation; highly increases hydrolysis by BACE1 and amyloid-beta proteins production"].
- A673T reduces peptide production in the reported assay
  [source: PMID:22801501 "40% reduction in the formation of amyloidogenic peptides in vitro"].

## 2026-06-20 Second-Pass Review Notes

Second-pass cleanup separated normal APP biology from Alzheimer disease mechanism
context. The review description now emphasizes full-length APP receptor/adhesion
activity, regulated proteolytic processing, APP751/770 KPI-domain protease
inhibitor activity, and copper/metal-binding biology.

The UniProt entry describes three aspects of APP biology.

- Cell surface role [source: file:human/APP/APP-uniprot.txt "Functions as a cell surface receptor"] and neuronal development [source: file:human/APP/APP-uniprot.txt "neuronal adhesion and axonogenesis"].
- Synaptic contacts [source: file:human/APP/APP-uniprot.txt "promotes synaptogenesis"].
- Metal interactions of the precursor [source: file:human/APP/APP-uniprot.txt "Extracellular binding and reduction of copper"] and peptide [source: file:human/APP/APP-uniprot.txt "Amyloid-beta peptides are lipophilic metal chelators"].

Second-pass curation decisions:
- Added NEW review entries for GO:0098631 cell adhesion mediator activity,
  GO:0050839 cell adhesion molecule binding, and GO:0005507 copper ion binding
  so authored core-function terms are represented in the annotation block.
- Harmonized GO:1900272 negative regulation of long-term synaptic potentiation
  as KEEP_AS_NON_CORE. The evidence is credible for amyloid-beta cleavage-product
  effects on plasticity, but this is not the core evolved function of full-length
  APP.
- Harmonized broad GO:0051247 positive regulation of protein metabolic process
  and GO:0070555 response to interleukin-1 as MARK_AS_OVER_ANNOTATED.
- Added knowledge-gap questions and suggested experiments focused on evolved
  in-vivo APP isoform, fragment, adhesion, trophic-signaling, metal-binding, and
  intracellular-domain biology.

## 2026-10-23 — GO:0008285 IDA row cites an islet amyloid polypeptide paper

The `involved_in GO:0008285 negative regulation of cell population proliferation` IDA row cites
[source: PMID:22944668 "Antimicrobial activity of human islet amyloid polypeptides"]. Its abstract (the only
text cached) is about bacterial membrane disruption by hIAPP (amylin) aggregates and does not mention
APP, amyloid-beta or cell proliferation. Following the rule against overruling curators on incomplete
evidence, the row is now UNDECIDED rather than ACCEPT or REMOVE. A `source_defects` entry asks UniProt
to check whether the row belongs to IAPP (P10997) or cites the wrong paper. The DONKEY40 re-review
(PR #5309) found the problem through the horse and donkey APP rows propagated from this annotation.

## 2026-12-31 — Product assignments and retraction

Checked precursor coordinates against [file:human/APP/APP-uniprot.txt]. APP751
is P05067-8. P05067-6 is APP714. In APP770 coordinates, sAPPalpha ends
at 687 and sAPPbeta at 671. Amyloid-beta 40 starts at 672, whereas P3(40)
starts at 688. Both end at 711. The C-terminal intracellular fragments are
PRO_0000000097 through PRO_0000000099.

The authors retracted the original paper [PMID:19225519]. Their
notice [PMID:38110576] preserves evidence that APP and DR6 participate in
a shared pruning pathway but specifically disputes the binding model and
the requirement for beta-secretase. Neither isolated N-APP nor sAPPbeta
can be assigned that causal role on this evidence.

## 2026-12-31 — Vascular amyloid and evidence scope

The ClinGen entry concerns APP-related cerebral amyloid angiopathy. In
APP770 numbering, the Dutch E693Q and Iowa D694N substitutions correspond
to E22Q and D23N in amyloid-beta [file:human/APP/APP-uniprot.txt]. The Iowa
fibril model [PMID:25543257] addresses peptide packing. Vascular deposition
is a disease phenotype, separate from a normal molecular function.

- Copper-dependent association across cell surfaces [PMID:25122912] and
  self-assembly of released peptide [PMID:22179788] involve different products.
  The latter study detected oligomers ranging from dimers to 50-mers.
- The GO-CAM for GDPD5 (693b3c0900002985) places soluble APP-alpha in an
  inhibitor role. The SORL1 model (67086be200002981) and the APP processing
  module provide trafficking and cleavage context. APP supplies the substrate
  for secretases. No new processing activity is inferred from cleavage.
- The interaction map [PMID:32814053] combines yeast two-hybrid screening
  with literature evidence. Each GOA partner remains searchable. Excluding
  generic protein binding from the functional summary leaves the interaction
  records intact.
- The antimicrobial activity paper [PMID:20209079] tests peptides starting at
  residue 1. Seven GOA rows instead name P3(40). These remain open queries.
  The three negated colocalization records also remain product-specific.
- The refresh yielded 833 rows and 827 distinct review keys after grouping by
  term, evidence, reference, qualifier, negation and interacting partners.
  The calreticulin association [PMID:23585889] covers both the precursor
  accession and the amyloid-beta 40 chain. Superseded records are retired.

## 2026-12-31 Pairwise binding evidence

The earlier exclusion of generic binding from the functional summary does
not settle individual interaction annotations. Of 465 current binding
contexts, 407 retain non-core binding, 10 have a more specific replacement
and 48 remain undecided. A physical association in an assay may involve a
fragment and need not imply a physiological role for intact APP.

I checked [IntAct MITAB records](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier%3AP05067?format=tab27)
by subject accession, PMID and exact partner, including isoforms. The
amyloid-beta 40 chain has its own accession P05067-PRO_0000000093. The
IntAct identifiers in the review locate individual assays. Publication titles
and abstracts provide context for screens and cannot identify every pair.

All 335 partners from PMID:32814053 have validated two-hybrid records
(MI:1356). Table S2 and the IntAct construct features distinguish interactions
affected by substitutions at positions 670–671. Three pairs show interaction
only in the gain-of-binding records. Their unqualified annotations remain
open. Multiple stages of the screen count as one line of evidence.
Coisolation, proximity and cleavage alone also leave binding unresolved
unless independent evidence supports the same pair.

The inherited antimicrobial quotations concern longer peptides. They
provide context for the P3(40) questions. Likewise, the apoE passage in
PMID:9211985 leaves the apoA-I interaction unresolved.

## 2026-12-31 Evidence review following PR 11314

Wang and colleagues examined mouse neuromuscular junctions using antibody
Y188. Figure 1B–C in [PMID:19726636](https://pmc.ncbi.nlm.nih.gov/articles/PMC2757256/)
shows APP enrichment at receptor clusters and reduced signal after deletion
from either motor neurons or muscle. I checked the full article through
NCBI BioC. The local abstract covers the genetic evidence. This is ortholog
support for synaptic localization. The MGI citation to the ASIC study still
needs an assay check.

Copper-dependent trans association of purified APP and synaptic
differentiation in mixed cultures (PMID:25122912) connect the binding event
to adhesion. A single core entry describes this mechanism. The E1 copper
site explains the InterPro assignment. The transition-metal row now proposes
copper binding as a refinement. Extracellular copper binding by itself cannot
establish control of cytoplasmic copper. The FPR2 response (PMID:11316806)
and amyloid fibril assembly remain peptide observations outside the core.

The extracellular and endosomal assignments distinguish released products
from membrane precursor. Source checks flag uncertain reaction links
separately. Apolipoprotein binding remains partner-specific because an
apoE assay cannot resolve binding to each other apolipoprotein.

The inherited Falcon excerpt [source: file:human/APP/APP-deep-research-falcon.md "cell adhesion"]
describes the process. Binding is supported by the dimerization experiments.
The apoA-I study [PMID:11297421] describes a peptide complex without naming
its length in the abstract. The human, rat and rabbit apoA-I assignments
specify amyloid-beta 40. The abstract of PMID:9211985 instead details apoE
assays, so those three apoA-I pairs remain open.

### Metal specificity and product assignments

The [zinc ion binding term](https://www.ebi.ac.uk/QuickGO/term/GO:0008270)
falls under transition metal ion binding through the is_a hierarchy. The two InterPro signatures cover the copper-binding domain. Independent
evidence for zinc comes from UniProt P05067, reference 41, and the Zn(2+)
features at positions 183, 186 and 187. The zinc-binding study by Bush et al.
[J Biol Chem 268, 16109–16112 (1993)](https://europepmc.org/article/MED/8344894)
reports saturable binding in its abstract. The two metal-specific terms
preserve distinct observations about the same precursor.

Retain UNDECIDED for the seven P3(40) rows. The evidence for antimicrobial
effects of the longer peptides does not resolve activity of the shorter chain.
The source checks name both candidates, PRO_0000000093 and PRO_0000000092,
because each assay needs its own product assignment.

### Inherited bibliographic headers

These cached citation lines include publication dates. They are preserved
here for provenance only. The review uses the corresponding reference IDs,
assay locators and results for evidence. The titles for PMID:16286452 and
PMID:25543257 contain double quotes that the Markdown marker cannot encode.
Their complete headers were checked directly against the cached text.

- [source: PMID:11278849 "2001 Feb 20. beta -Amyloid peptide-induced apoptosis regulated by a novel protein containing a g protein activation module."]
- [source: PMID:11724784 "Nov 27. Jun NH2-terminal kinase (JNK) interacting protein 1 (JIP1) binds the cytoplasmic domain of the Alzheimer's beta-amyloid precursor protein (APP)."]
- [source: PMID:11877420 "2002 Mar 4. Tyrosine phosphorylation of the beta-amyloid precursor protein cytoplasmic tail promotes interaction with Shc."]
- [source: PMID:16027166 "2005 Jul 18. BRI2 interacts with amyloid precursor protein (APP) and regulates amyloid beta (Abeta) production."]
- [PMID:16286452] Nov 10. Gerstmann-Sträussler-Scheinker disease amyloid protein polymerizes according to the "dock-and-lock" model.
- [source: PMID:17112520 "Epub 2006 Nov 9. Aluminum inhibits proteolytic degradation of amyloid beta peptide by cathepsin D: a potential link between aluminum accumulation and neuritic plaque deposition."]
- [source: PMID:20828565 "Epub 2010 Sep 7. An aminopeptidase from Streptomyces sp."]
- [source: PMID:24284412 "2013 Nov 27. Amyloid beta a4 precursor protein-binding family B member 1 (FE65) interactomics revealed synaptic vesicle glycoprotein 2A (SV2A) and sarcoplasmic/endoplasmic reticulum calcium ATPase 2 (SERCA2) as new binding proteins in the human brain."]
- [source: PMID:25241761 "Oct 9. Using an in situ proximity ligation assay to systematically profile endogenous protein-protein interactions in a pathway network."]
- [source: PMID:25959826 "2015 May 7. Quantitative interaction proteomics of neurodegenerative disease proteins."]
- [source: PMID:26496610 "Oct 22. A human interactome in three quantitative dimensions organized by stoichiometries and abundances."]
- [source: PMID:33961781 "2021 May 6. Dual proteome-scale networks reveal cell-specific remodeling of the human interactome."]
- [source: PMID:35063084 "2022 Jan 20. Tau interactome maps synaptic and mitochondrial processes associated with neurodegeneration."]
- [source: PMID:35922511 "Aug 3. A physical wiring diagram for the human immune system."]
- [source: PMID:40205054 "Apr 9. Multimodal cell maps as a foundation for structural and functional genomics."]
- [source: PMID:11756426 "Dec 27. Amyloid beta binds trimers as well as monomers of the 75-kDa neurotrophin receptor and activates receptor signaling."]
- [source: PMID:15615705 "2004 Dec 21. CLAC binds to amyloid beta peptides through the positively charged amino acid cluster within the collagenous domain 1 and inhibits formation of amyloid fibrils."]
- [source: PMID:24931469 "2014 Jun 12. Molecular basis of substrate recognition and degradation by human presequence protease."]
- [source: PMID:25643321 "Feb 2. Structural basis for amyloidogenic peptide recognition by sorLA."]
- [source: PMID:25897080 "2015 Apr 20. Sequential Amyloid-β Degradation by the Matrix Metalloproteases MMP-2 and MMP-9."]
- [source: PMID:26618561 "Epub 2015 Dec 15. Direct High Affinity Interaction between Aβ42 and GSK3α Stimulates Hyperphosphorylation of Tau."]
- [source: PMID:18805418 "Epub 2008 Sep 19. In vitro perturbation of aggregation processes in beta-amyloid peptides: a spectroscopic study."]
- [source: PMID:19549187 "2009 Jun 22. Quenched hydrogen/deuterium exchange NMR characterization of amyloid-beta peptide aggregates formed in the presence of Cu2+ or Zn2+."]
- [source: PMID:19754881 "2009 Sep 15. The thioflavin T fluorescence assay for amyloid fibril detection can be biased by the presence of exogenous compounds."]
- [source: PMID:20573181 "2010 Jun 22. Progressive accumulation of amyloid-beta oligomers in Alzheimer's disease and in amyloid precursor protein transgenic mice is accompanied by selective alterations in synaptic scaffold proteins."]
- [source: PMID:21205198 "2011 Jan 17. Lysophosphatidylcholine modulates fibril formation of amyloid beta peptide."]
- [source: PMID:21320494 "2011 Feb 12. Lipid matrix plays a role in Abeta fibril kinetics and morphology."]
- [source: PMID:22200570 "2011 Dec 23. Effect of N-homocysteinylation on physicochemical and cytotoxic properties of amyloid β-peptide."]
- [source: PMID:22584060 "Epub 2012 May 11. Dimeric structure of transmembrane domain of amyloid precursor protein in micellar environment."]
- [source: PMID:23103738 "Epub 2012 Oct 24. A comparative analysis of the aggregation behavior of amyloid-β peptide variants."]
- [source: PMID:23353684 "2013 Jan 23. Protease-activated alpha-2-macroglobulin can inhibit amyloid formation via two distinct mechanisms."]
- [source: PMID:23416305 "2013 Feb 15. Interaction between soluble Aβ-(1-40) monomer and Aβ-(1-42) fibrils probed by paramagnetic relaxation enhancement."]
- [source: PMID:23603391 "2013 Apr 18. NMR characterization of the interaction of GroEL with amyloid β as a model ligand."]
- [source: PMID:23907009 "Epub 2013 Jul 29. Isobavachalcone and bavachinin from Psoraleae Fructus modulate Aβ42 aggregation process through different mechanisms in vitro."]
- [source: PMID:28882996 "Sep 7. Fibril structure of amyloid-β(1-42) by cryo-electron microscopy."]
- [PMID:25543257] Dec 24. Modeling an in-register, parallel "iowa" aβ fibril structure using solid-state NMR data from labeled samples with rosetta.
- [source: PMID:22500019 "2012 Apr 12. Amyloid β (Aβ) peptide directly activates amylin-3 receptor subtype by triggering multiple intracellular signaling pathways."]
- [source: PMID:19660551 "2009 Aug 4. Biochemical and immunohistochemical analysis of an Alzheimer's disease mouse model reveals the presence of multiple cerebral Abeta assembly forms throughout life."]
- [source: PMID:18602473 "2008 Jun 17. Aggregation and catabolism of disease-associated intra-Abeta mutations: reduced proteolysis of AbetaA21G by neprilysin."]
- [source: PMID:14527950 "2003 Oct 3. Generation of the beta-amyloid peptide and the amyloid precursor protein C-terminal fragment gamma are potentiated by FE65L1."]
- [source: PMID:29961672 "2018 Dec 21. miR-15b reduces amyloid-β accumulation in SH-SY5Y cell line through targetting NF-κB signaling and BACE1."]
- [source: PMID:26006083 "2015 May 26. The multidrug resistance pump ABCB1 is a substrate for the ubiquitin ligase NEDD4-1."]
- [source: PMID:16636059 "2006 Apr 24. Neprilysin-sensitive synapse-associated amyloid-beta peptide oligomers impair neuronal plasticity and cognitive function."]
- [source: PMID:23525105 "2013 Mar 22. Transcriptional regulation of insulin-degrading enzyme modulates mitochondrial amyloid β (Aβ) peptide catabolism and functionality."]
- [source: PMID:20974225 "Epub 2010 Oct 23. Activation of nicotinic α(7) acetylcholine receptor enhances long term potentation in wild type mice but not in APP(swe)/PS1ΔE9 mice."]
- [source: PMID:25620700 "2015 Jan 22. A genome-wide gene-expression analysis and database in transgenic mice during development of amyloid or tau pathology."]
- [source: PMID:18353773 "2008 Mar 19. A novel sorting nexin modulates endocytic trafficking and alpha-secretase cleavage of the amyloid precursor protein."]
- [source: PMID:20427278 "2010 Apr 28. The novel membrane protein TMEM59 modulates complex glycosylation, cell surface expression, and secretion of the amyloid precursor protein."]
- [source: PMID:18468999 "2008 May 9. Regulation of FE65 nuclear translocation and function by amyloid beta-protein precursor in osmotically stressed cells."]
- [source: PMID:12805363 "2003 Jun 12. Autosomal recessive hypercholesterolemia protein interacts with and regulates the cell surface level of Alzheimer's amyloid beta precursor protein."]
- [source: PMID:18509662 "2008 May 29. Close association of water channel AQP1 with amyloid-beta deposition in Alzheimer disease brains."]
