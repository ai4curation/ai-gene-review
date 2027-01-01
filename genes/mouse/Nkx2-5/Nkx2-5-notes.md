# Nkx2-5 (mouse, P42582, NKX25_MOUSE) — curation notes

## Provenance note

Automated deep research could not be run for this gene (falcon provider returned
HTTP 402, OpenAI provider returned HTTP 401). No `-deep-research-<provider>.md`
file exists. These notes were assembled manually from the cached publications in
`publications/` (most are abstract-only; full text available for PMIDs 11390666,
17350578, 18689573, 18722343, 19035347, 19166829, 19479054, 19546853, 19578358,
21379568, 21640717, 21931855, 22192413, 22560297, 23028370) and the UniProt record
`Nkx2-5-uniprot.txt`.

## Identity and domain architecture

- NK-2 class homeodomain transcription factor (also called Csx / Csx1), vertebrate
  ortholog of Drosophila *tinman*; belongs to PANTHER PTHR24340:SF28 (HOMEOBOX PROTEIN
  NKX-2.5) per UniProt cross-reference.
- Homeodomain binds NK2 elements (NKEs; e.g. TNAAGTG/TCCACTTTCC-type sites) in target
  promoters/enhancers; additional conserved motifs include the TN domain, the NK2-specific
  domain and a tyrosine-rich domain (YRD) required in vivo
  [source: PMID:16510504 "the YRD was absolutely essential for the function of Nkx2-5 in cardiogenesis during ES cell differentiation and in the developing embryo"].
- Binds DNA as monomer and homodimer
  [source: PMID:11042197 "the HD of Csx/Nkx2.5 binds as a monomer as well as a dimer to its DNA binding sites in the promoter of the atrial natriuretic factor (ANF) gene"].
- Nuclear; SUMOylation enhances activity
  [source: PMID:21931855 "we confirm that SUMOylation strongly enhances Nkx2-5 transcriptional activity"].

## Molecular function: cardiac transcription factor, activator and repressor

- Activator of cardiac structural/regulatory genes (Nppa/ANF, cardiac alpha-actin,
  Cx40, myocardin, Mef2c, Id2, miR-143/145), usually in combination with partner TFs:
  - GATA4 [source: PMID:9584153 "Coexpression of Csx and GATA4 synergistically activates ANF reporter gene expression"]
  - SRF [source: PMID:8887666 "SRF recruited Nkx-2.5 to the alpha-actin promoter"]
  - TBX5 [source: PMID:11572777 "Direct and cooperative transactivation of the ANF and cx40 promoters by Tbx5 and the homeodomain transcription factor Nkx2-5 was also demonstrated"]
  - TBX20 [source: PMID:14550786 "Tbx20 physically interacted with cardiac transcription factors Nkx2-5, GATA4, and GATA5, collaborating to synergistically activate cardiac gene expression"]
  - MEF2C [source: PMID:19035347 "Co-immunoprecipitation and mammalian two-hybrid experiments revealed a direct molecular interaction between Nkx2.5 and Mef2c"]
  - HAND2 [source: PMID:12392994 "HAND2 and the homeobox factor Nkx2.5 exhibit transcriptional synergy in the regulation of ANP"]
  - FOXH1 [source: PMID:15363409 "Mef2c is a direct target of Foxh1, which physically and functionally interacts with Nkx2-5 to mediate strong Smad-dependent activation of a TGFbeta response element in the Mef2c gene"]
  - Direct targets: myocardin [source: PMID:14645532 "Transient-cotransfection analysis showed that Nkx2.5 transactivates the myocardin promoter"]; miR-143/145 [source: PMID:19578358 "miR-145 and miR-143 were direct transcriptional targets of serum response factor, myocardin and Nkx2-5"]; Id2 [source: PMID:17604724 "A 1.2 kb fragment of the Id2 promoter proved sufficient for cooperative regulation by Nkx2-5 and Tbx5 in vitro"].
- Repressor functions (context-dependent): with TBX2 represses Nppa in the AV canal
  [source: PMID:12023302 "Tbx2 formed a complex with Nkx2.5 on the ANF TBE-NKE, and was able to repress ANF promoter activity"];
  represses the pacemaker program (Hcn4, Tbx3) at the atrium/SAN border
  [source: PMID:17234970 "Nkx2-5 suppresses pacemaker channel gene Hcn4 and T-box transcription factor gene Tbx3"];
  feedback repression of Bmp2/Smad1 in the second heart field
  [source: PMID:17350578 "feedback repression of Bmp2/Smad1 signaling by Nkx2-5 critically regulates SHF proliferation and outflow tract (OFT) morphology"].
- Coregulators: HIPK corepressors [source: PMID:9748262 "HIPKs localize to nuclear speckles and potentiate the repressor activities of NK homeoproteins"];
  JARID2/JMJ [source: PMID:15542826 "JMJ represses ANF gene expression by inhibiting transcriptional activities of Nkx2.5 and GATA4"];
  CAMTA2 coactivator [source: PMID:16678093 "activates the ANF gene, at least in part, by associating with the cardiac homeodomain protein Nkx2-5"];
  WHSC1/NSD2 H3K36 methyltransferase [source: PMID:19483677 "Nkx2-5 in embryonic hearts, regulating the expression of their target genes"];
  UTX/UTY [source: PMID:22192413 "UTX is recruited to cardiac-specific enhancers by associating with core cardiac transcription factors"].
- Genome-wide binding in cardiomyocytes [source: PMID:21379568 "We present a systems biology study integrating mRNA profiles with DNA-binding events of key cardiac transcription factors (Gata4, Mef2a, Nkx2.5, and Srf)"].

## Biological roles (mouse genetics)

- Null embryos: heart tube forms but looping is not initiated, death ~E9-10, loss of
  Mlc2v (ventricular differentiation marker)
  [source: PMID:7628699 "looping morphogenesis, a critical determinant of heart form, was not initiated at the linear heart tube stage"]
  [source: PMID:7628699 "the myosin light-chain 2V gene (MLC2V) was not expressed in mutant hearts"];
  commitment to cardiac lineage itself is not lost
  [source: PMID:7628699 "Commitment to the cardiac muscle lineage, expression of most myofilament genes and myofibrillogenesis were not compromised"].
- Required for later cardiomyocyte differentiation (ES chimeras)
  [source: PMID:10021345 "Csx/Nkx2.5 is required for later differentiation of cardiac myocytes"].
- Yolk sac vascular and hematopoietic defects in nulls
  [source: PMID:10021345 "Moreover, there were severe defects in vascular formation and hematopoiesis in the mutant yolk sac"]
  — most likely secondary to cardiac failure (Nkx2-5 is not a yolk sac vascular/blood regulator).
- Ventricle formation with Hand2 and Mef2c (double mutants lack ventricle)
  [source: PMID:11784028 "Complete ventricular dysgenesis was observed in Nkx2.5(-/-)dHAND(-/-) mutants"]
  [source: PMID:19035347 "ventricular hypoplasia is the result of defective ventricular cell differentiation"].
- Second heart field: Nkx2-5/Bmp2/Smad1 negative feedback
  [source: PMID:17350578 "Smad1 deletion in Nkx2-5 mutants rescued SHF proliferation and OFT development"].
- Left/right asymmetric eHand expression
  [source: PMID:9192865 "In hearts of embryos lacking the homeobox gene Nkx2-5, which do not loop, left-sided eHand expression was abolished"].
- Conduction system: dosage-dependent; AV node primordium absent in nulls; Purkinje
  fibre formation requires Nkx2-5 cell-autonomously; Tbx5/Nkx2-5/Id2 pathway
  [source: PMID:15085192 "We show in KO mice that the number of cells in the cardiac conduction system is directly related to Nkx2-5 gene dosage"]
  [source: PMID:17250822 "the formation of the peripheral conduction system is time- and dose-dependent on the transcription factor Nkx2.5 that is cell-autonomously required for the postnatal differentiation of Purkinje fibers"]
  [source: PMID:17604724 "compound haploinsufficiency of Tbx5 and Nkx2-5 or Tbx5 and Id2 prevented embryonic specification of the ventricular conduction system"].
- Ventricular-restricted KO: AV block, trabecular overgrowth (Bmp10)
  [source: PMID:15109497 "At birth, mutant mice display a hypoplastic atrioventricular (AV) node and then develop selective dropout of these conduction cells"].
- Perinatal/postnatal requirement: Scn5a (Nav1.5), Ryr2 expression, conduction and
  contraction [source: PMID:18689573 "Nkx2-5 function is critical not only during cardiac development but also in perinatal hearts, by regulating expression of several important gene products involved in conduction and contraction"]
  [source: PMID:19546853 "Nkx2-5 is necessary for proper conduction and contraction after 2 weeks of age"].
- Adult cardiomyocyte survival [source: PMID:11889119 "expression of wild type Csx/Nkx2-5 protected cardiomyocytes from doxorubicin-induced apoptotic death"].
- SAN: Nkx2-5 must be excluded from SAN (Shox2 represses it)
  [source: PMID:21640717 "tissue specific overexpression of Nkx2.5 in the heart leads to severe hypoplasia of the SAN and the venous valves"].
- Pulmonary myocardium identity [source: PMID:17823370 "When Nkx2-5 protein level was lowered in a hypomorphic model, the pulmonary myocardium switched to a Cx40-negative, Hcn4-positive phenotype"].
- Proepicardium [source: PMID:18722343 "Nkx2-5 knockout resulted in abnormal proepicardial development and decreased expression of Wt1"].
- Cardiomyocyte proliferation [source: PMID:20713518 "transgenic overexpression of Nkx2.5 leads to increased cardiomyocyte proliferation and increased ventricular mass"].

## Extracardiac roles

- Spleen (Pbx1/Nkx2-5/p15 module; Nkx2-5 marks splenic mesenchymal progenitors; Tlx1
  is a parallel spleen regulator)
  [source: PMID:22560297 "This study establishes that a Pbx/Nkx2-5/p15 regulatory module is essential for spleen development"].
- Pharynx (redundant with Nkx2-6)
  [source: PMID:11390666 "These results demonstrated a critical role of the NK-2 homeobox genes in the differentiation, proliferation, and survival of pharyngeal endodermal cells"].
- Thyroid bud [source: PMID:16418214 "Our results indicate that Nkx2-5(-/-) embryos exhibit thyroid bud hypoplasia, providing evidence that NKX2-5 plays a role in thyroid organogenesis"].
- Overexpression in C2C12 myoblasts inhibits myotube formation and induces neuron-like
  cells [source: PMID:15653675 "overexpression of NKX2.5 in C2C12 cells and primary cultures of human fetal myoblasts led to differentiation of myoblasts into neuron-like cells"]
  — artificial gain-of-function, not a physiological role.

## Curation decisions summary

- Core: sequence-specific RNA pol II TF activity (GO:0000981 / GO:0000978), positive and
  negative regulation of Pol II transcription, nucleus; heart development (looping,
  ventricle formation, cardiomyocyte differentiation, conduction system) and spleen development.
- Generic terms (DNA binding, sequence-specific DNA binding, chromatin binding,
  GO:0003700, GO:0001216, positive regulation of DNA-templated transcription) modified to
  the Pol II-specific children.
- `protein binding` IPI rows modified to TF binding (GO:0061629) or coregulator binding
  (GO:0001221/GO:0001222/GO:0001223) depending on the partner.
- Marked as over-annotated: vasculogenesis, hemopoiesis (yolk sac secondary to heart
  failure), apoptotic process involved in heart morphogenesis, tongue development (expression
  only), skeletal myotube/neuron differentiation (C2C12 overexpression), positive regulation of
  sodium ion transport and negative regulation of canonical Wnt signaling (indirect expression
  effects), cytosol, protein-containing complex, tissue development.
- No GO-CAM model in `gocams/index.tsv` includes Nkx2-5 (P42582).

## 2026-10-12 Ortholog/family audit (human NKX2-5, DROME tin)

- GOA refresh (`just fetch-gene mouse Nkx2-5`): 214 rows fetched; review already covered all 206 distinct (term, evidence, reference) keys; no new or stale rows.
- PANTHER: mouse and human PTHR24340:SF28 (NKX-2.5); fly tin PTHR24340:SF41. Core MF agrees across all three (GO:0000981 and GO:0000978 accepted; GO:0061629 partner-TF binding core in mouse and human).
- Contradictions resolved:
  - GO:0003162 atrioventricular node development: mouse IMP KEEP_AS_NON_CORE vs human ACCEPT (in a human core function). Changed mouse to ACCEPT and added to the conduction-system core function [source: PMID:15085192 "Null mutant embryos appear to lack the primordium of the atrioventricular node"].
  - GO:0060413 atrial septum morphogenesis: mouse IEA/ISO KEEP_AS_NON_CORE vs human IMP ACCEPT (core). Changed mouse rows to ACCEPT and added to the same core function [source: PMID:9651244 "These data indicate that NKX2-5 is important for regulation of septation during cardiac morphogenesis"].
  - GO:0048536 spleen development: mouse ACCEPT (with a core function) vs human KEEP_AS_NON_CORE. Changed human IMP/ISS rows to ACCEPT and added a matching spleen core function to human [source: PMID:22560297 "This study establishes that a Pbx/Nkx2-5/p15 regulatory module is essential for spleen development"] (the same paper reports the human P236H asplenia allele).
  - GO:0030154 cell differentiation (shared IBA, PTN000678271): mouse KEEP_AS_NON_CORE vs human ACCEPT. Changed human IBA and ISS rows to KEEP_AS_NON_CORE (too general; the specific core process is cardiac muscle cell differentiation).
- Stylistic differences left as-is: the mouse review MODIFYs parent MF terms (GO:0003700 -> GO:0000981; GO:0043565, GO:0000976, GO:0003677, GO:0003682 -> GO:0000978) where human ACCEPTs them. Both reviews treat the same function as core, so there is no disagreement about the biology. Finer heart-development BPs (septum secundum, ventricular septum, cardiac muscle cell development, embryonic heart tube development) are ACCEPT in human and KEEP_AS_NON_CORE in mouse; this granularity choice was not harmonised.
- Fly tin accepts the cell differentiation IBA; flagged, not edited.
