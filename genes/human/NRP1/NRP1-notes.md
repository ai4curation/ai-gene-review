# NRP1 (Neuropilin-1) curation notes

UniProt: O14786 (NRP1_HUMAN). 923 aa single-pass type I transmembrane protein.
Domain architecture (from UniProt FT): signal peptide 1-21; extracellular 22-856
(two CUB/a domains, two coagulation-factor-V/VIII/b domains, one MAM/c domain);
transmembrane 857-879; short cytoplasmic tail 880-923 ending in a class I PDZ
motif (SEA/-SEA C-terminus). **No kinase domain and no other catalytic domain.**

## Core biology

NRP1 is a non-catalytic cell-surface **co-receptor**. It has two canonical ligand
systems and a cytoplasmic adaptor function:

1. **VEGF co-receptor.** NRP1 binds the heparin-binding VEGF-A165 isoform (and
   PLGF-2, VEGF-B) through its b1/b2 domains and presents/enhances ligand to the
   signalling receptor tyrosine kinase VEGFR2 (KDR), potentiating VEGF-driven
   angiogenesis, arteriogenesis and endothelial migration. It is not itself a
   signalling VEGF receptor tyrosine kinase.
   [source: PMID:9529250 "This isoform-specific VEGF receptor (VEGF165R) is identical to human neuropilin-1"]
   [source: PMID:9529250 "neuropilin-1 enhances the binding of VEGF165 to KDR"]
   [source: PMID:16763549 "Neuropilin-1 (NRP1) is a co-receptor for vascular endothelial growth factor (VEGF) that enhances the angiogenic signals cooperatively with VEGFR2"]
   [source: PMID:21653826 "VEGF binding to NRP1 has specific effects on endothelial cell signaling and is important for endothelial cell migration and angiogenesis mediated via complex formation between NRP1 and KDR"]

2. **Class 3 semaphorin co-receptor.** NRP1 is the ligand-binding component of the
   SEMA3A receptor complex; signalling is transduced by plexin-A partners. This
   underlies growth-cone collapse and axon/neuronal guidance.
   [source: PMID:9288753 "Sema III binds with high affinity to the transmembrane protein neuropilin, and that antibodies to neuropilin block the ability of Sema III to repel sensory axons"]
   [source: PMID:24401374 "Neuropilin 1 (NRP1) is a receptor for class 3 semaphorins and vascular endothelial growth factor (VEGF) A and is essential for cardiovascular development"]

3. **Cytoplasmic-tail adaptor functions.** The C-terminal PDZ motif binds
   GIPC1/synectin; the tail is required for VEGFR2 endosomal trafficking and
   arteriogenic ERK signalling, for integrin alpha5beta1 trafficking and
   fibronectin adhesion, for focal-adhesion turnover, p130Cas phosphorylation,
   ABL1 activation and ECM-induced CDC42 activation / filopodia in tip cells.
   [source: PMID:23639442 "the NRP1 cytoplasmic domain promotes VEGFR2 trafficking in a PDZ-dependent manner to regulate arteriogenic ERK signaling"]
   [source: PMID:19175293 "specifically promotes alpha5beta1-integrin-mediated EC adhesion to fibronectin that is crucial for vascular development"]
   [source: PMID:24863063 "NRP1 formed a complex with ABL1 that was responsible for FN-dependent PXN activation and actin remodeling"]
   [source: PMID:26051942 "NRP1 is dispensable for the genetic specification of tip cells but essential for CDC42 activation"]

4. **Non-canonical pools.** A subcellular mitochondrial pool interacts with the
   inner-membrane transporter ABCB8/MITOSUR, limiting iron accumulation and
   oxidative stress in endothelial homeostasis.
   [source: PMID:30623799 "a subcellular pool of NRP1 localizes in mitochondria and interacts with the mitochondrial transporter ATP-binding cassette B8"]

5. **Soluble isoforms.** sNRP1 (isoform 2, VEGF165-binding ectodomain only) is
   secreted and acts as a VEGF165 antagonist.
   [source: PMID:10688880 "a 644-aa soluble NRP1 (sNRP1) isoform containing just the a/CUB and b/coagulation factor homology extracellular domains"]

6. **Exploited by pathogens.** NRP1 recognises C-end rule (CendR) R/KXXR/K motifs;
   the furin-cleaved SARS-CoV-2 spike S1 CendR motif binds NRP1, which acts as a
   host entry factor. Its ectodomain is also an H. pylori HtrA protease substrate.
   [source: PMID:33082294 "NRP1 thus serves as a host factor for SARS-CoV-2 infection"]

## Annotation-review decisions (key points)

- **GO:0005021 vascular endothelial growth factor receptor activity (TAS/NAS/ISS/IBA/IEA).**
  `GO:0005021` is `is_a GO:0004714` transmembrane receptor protein tyrosine kinase
  activity (verified in local GO sqlite via OLS/runoak ancestors). Through that
  parent every annotation entails PTK activity, which is false for a kinase-less
  neuropilin. NRP1 genuinely participates in VEGF signalling, but as a
  **co-receptor** that binds VEGF and presents it to VEGFR2, not as the signalling
  kinase. Action **MODIFY** on every row to `GO:0015026` coreceptor activity (NRP1
  already carries `GO:0015026` by TAS PMID:21245381, and `GO:0038085` VEGF binding
  by IPI). This is a lateral correction, not a refinement. The receptor-kinase
  inheritance project (open PR) proposes reparenting such ligand-named receptor
  terms off the kinase class; judged against the current ontology the term is
  inaccurate.
- The `GO:0005021` **IEA** row (GO_REF:0000120) draws partly on the InterPro2GO
  mapping `IPR014648` (Neuropilin) -> `GO:0005021`. Recorded as a `source_defects`
  entry against INTERPRO: the Neuropilin family has no kinase domain, so mapping it
  to a PTK-entailing term over-annotates.
- **GO:0017154 semaphorin receptor activity** and **GO:0038085 VEGF binding** are
  accurate and core -> ACCEPT. `GO:0019838 growth factor binding` rows MODIFY ->
  `GO:0038085` (specific, row evidence is VEGF). `GO:0019955 cytokine binding`
  (NAS) MODIFY -> `GO:0038085`.
- **GO:0005096 GTPase activator activity (IMP PMID:26051942)**: NRP1 has no
  catalytic GAP domain; the paper shows NRP1 is required *upstream* for ECM-induced
  CDC42 *activation* (GTP loading), which is the opposite of GAP (GTP hydrolysis)
  catalysis. MARK_AS_OVER_ANNOTATED; the regulatory role is captured by
  `GO:0032489 regulation of Cdc42 protein signal transduction`.
- **GO:0097102 endothelial tip cell fate specification (ISS)**: Fantin 2015
  explicitly shows NRP1 is dispensable for tip-cell genetic identity; its role is
  filopodia formation via CDC42, not fate specification. MARK_AS_OVER_ANNOTATED.
- **GO:0005883 neurofilament (IEA)**, **GO:0019901 protein kinase binding (IEA)**,
  **GO:0045211 postsynaptic membrane (IEA, NRP1)**: electronic ortholog transfers
  with no human support and no clear mechanistic basis -> MARK_AS_OVER_ANNOTATED.
- **GO:0005737 cytoplasm (EXP/IEA)**: per the eukaryote cytoplasm policy, never
  core; `GO:0005829 cytosol` is asserted elsewhere, so TOO_GENERAL.
- **GO:0005515 protein binding (IPI x many)**: REMOVE per the protein-binding
  policy (uninformative); the partners VEGFA, KDR, ITGA5/alpha5beta1, FLNA, ABL1,
  SARS-CoV-2 spike are captured by informative MF/BP terms and core functions.
- IBA rows kept (ACCEPT/KEEP_AS_NON_CORE) sit at the Euteleostomi node
  (PTN002929610) with NRP1 inside the clade and mouse/zebrafish Nrp1 seeds (see
  NRP1-phylo.yaml); phylogeny supports them, so no adverse-tree argument needed.
- The many ISS/IEA cranial-nerve, ganglion, neural-crest, cardiac-outflow and
  vascular-morphogenesis process terms are genuine pleiotropic developmental roles
  downstream of the two core receptor functions -> KEEP_AS_NON_CORE.

Provenance: cached `publications/PMID_*.md` (abstract-only for 9288753, 9288754,
9331348, 9529250, 10688880, 11112349, 16502470, 16763549, 17222790, 19909241,
21245381; full text for the rest), UniProt O14786, and `NRP1-phylo.yaml`
(PANTHER PTHR46806). GO term identities/ancestry checked in the local GO sqlite
and OLS.

## Review round 1 (PR 7829) revisions

- **Row-specific reasons** replace the single template reason that had been applied
  to 121 rows. Developmental BP rows are grouped by the core function they
  instantiate (vascular development under the VEGF co-receptor role; neuronal
  guidance and nerve patterning under the semaphorin co-receptor role; ECM/integrin,
  CDC42, RTK-adaptor and VEGFR2-trafficking roles as secondary signalling).
- **GO:0005829 cytosol (IDA PMID:21245381)** -> MARK_AS_OVER_ANNOTATED. NRP1 is a
  single-pass type I TM glycoprotein with an experimentally confirmed signal peptide
  (UniProt FT SIGNAL 1..21) and a 44-residue cytoplasmic tail (TOPO_DOM 880..923);
  it cannot reside free in the cytosol. Full text of PMID:21245381 (PMC3067908) could
  not be retrieved, so not REMOVEd. The GO:0005737 TOO_GENERAL reasons now rest on
  mitochondrial membrane and the endosome terms, not on cytosol (correcting the
  earlier note above).
- **GO:0005576 extracellular region**: EXP row explained by soluble isoform 2
  (sNRP1, O14786-2) [source: PMID:10688880 "sNRP1 is secreted by cells as a 90-kDa protein that binds VEGF(165), but not VEGF(121)"];
  IDA row by H. pylori HtrA shedding [source: PMID:34742300 "we identified human desmoglein-2 (hDsg2), neuropilin-1, ephrin-B2, and semaphorin-4D as novel extracellular HpHtrA substrates"].
- **TOO_GENERAL** (is_a/part_of descendants asserted, checked in GO): GO:0043235
  (GO:0002116), GO:0038084 and GO:0035924 (GO:0038190 VEGF-activated neuropilin
  signaling pathway), GO:0009887 (GO:0003148), GO:0048666 (GO:0007411),
  GO:0120035 (GO:0051491), GO:0043005 (GO:0030424), GO:0031410 (GO:0005769,
  GO:0097443). Note GO:0048010 is NOT a GO descendant of GO:0038084 (its parent is
  GO:0007169), so GO:0038190 is the entailing term.
- **GO:0098978 glutamatergic synapse (IEA)** -> MARK_AS_OVER_ANNOTATED, consistent
  with the postsynaptic membrane row from the same mouse transfer.
- **GO:0005021 TAS PMID:9288753**: the reference (Cell 1997 Aug 22) predates the
  identification of NRP1 as a VEGF165 receptor (PMID:9529250, Cell 1998 Mar 20);
  recorded as a WRONG_REFERENCE source defect against PINC (CONFIRMED, CHECK).

## Review round 2 (PR 7829) revisions

These supersede the round-0 bullets above for the rows named.

- **GO:0005096 GTPase activator activity (IMP PMID:26051942)** -> REMOVE (was
  MARK_AS_OVER_ANNOTATED). The full text of Fantin 2015 is cached and contains no
  GAP assay: CDC42 activity is measured as the GTP-bound form by PAK1-PBD pull-down
  [source: PMID:26051942 "To measure levels of GTP-bound (i.e., activated) CDC42, we used a pull-down assay with the p21-binding domain of the p21-activated protein kinase PAK1"],
  and NRP1 is required for CDC42 activation, the opposite of what a GAP does. The
  finding is already on NRP1 from the same paper as GO:0032489 and GO:0051491 (IMP).
  Source defect WRONG_TERM against ARUK_UCL (BHF-UCL), DELETE_ROW, CONFIRMED.
- **GO:0097102 endothelial tip cell fate specification (ISS)** -> REMOVE (was
  MARK_AS_OVER_ANNOTATED): contradicted by direct evidence on NRP1
  [source: PMID:26051942 "NRP1 is dispensable for the genetic specification of tip cells but essential for CDC42 activation"].
  The row is ISS, not IBA. QuickGO (2026-12-08): mouse Nrp1 (P97333) carries no
  GO:0097102 annotation; positive control, the same term query returns mouse Dll1
  (IMP). Source defect WRONG_TERM against ARUK_UCL, CHECK, PROBABLE.
- **GO:0019901 protein kinase binding (IEA)** -> KEEP_AS_NON_CORE (was
  MARK_AS_OVER_ANNOTATED). The Ensembl source is mouse Nrp1's IPI with TAOK2
  (PMID:22683681, ARUK-UCL; QuickGO) [source: PMID:22683681 "We found that Npn1 associates with TAO2 in lysates from P0 mouse cortices"];
  human NRP1 also forms a VEGF-dependent complex with the kinase KDR
  [source: PMID:21653826 "VEGF-A165 binding to NRP1 is essential for ligand-dependent complex formation between NRP1 and KDR"].
  Not MODIFYed to GO:0043184 VEGFR2 binding because this row's own evidence is
  the TAOK2 interaction.
- **GO:0005515 protein binding** REMOVE reasons are now per partner: VEGF-A is
  captured by GO:0038085, the KDR complex by GO:0015026 coreceptor activity (and
  GO:0019901), the spike by GO:0046718; ITGA5, FLNA, ABL1 and paxillin have no
  retained MF term and are recorded only through non-core process/location rows.
- **Reactome plasma membrane rows**: participant lists checked through the Reactome
  ContentService (`/data/participants/{stId}`, 2026-12-08). NRP1 (O14786) is a
  participant of all nine events, through NRP1:VEGFR2, L1:NRP1, NRP1:PlexinA:FARP2:FYN
  and the Sema3A:Nrp-1:PlexinA complexes, so no Reactome defect.
- **core_functions[0]** now lists GO:0038190 VEGF-activated neuropilin signaling
  pathway, the term the TOO_GENERAL calls on GO:0038084 and GO:0035924 rest on.
