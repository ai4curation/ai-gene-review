# CELSR2 (Q9HCU4) review notes

## Gene in brief

CELSR2 (flamingo homolog; mouse "flamingo1"; adhesion GPCR ADGRC2) is a 2923-residue
seven-pass transmembrane atypical cadherin: signal peptide, nine extracellular cadherin
repeats, EGF-like and laminin G-like domains, a GAIN-B domain with a GPS autoproteolysis site
(UniProt cleavage site 2356-2357), a 7TM (secretin-family-like) domain and a long cytoplasmic
tail. UniProt: "Cell membrane; Multi-pass membrane protein"; highest expression in brain and
testis. GOA has no positive experimental annotation on the human protein; everything is
IBA/IEA/ISS/NAS.

## Key papers (cached in publications/)

Molecular function

- PMID:37224017 (Bui et al. 2023, Cell Rep; full text). Mouse CELSR1-3 expressed in HEK293T /
  G-protein-knockout HEK293. Full-length mouse CELSR2 reaches the cell surface, is efficiently
  autoproteolysed in the GAIN domain (needs T2357; CELSR1/3 are cleavage deficient), and
  couples GalphasS in TRUPATH BRET2 in a plasmid-dose-dependent way; autoproteolysis (T2357A)
  enhances coupling, but acute tethered-agonist exposure alone does not activate it. No ligand
  known. Main support for GPCR activity (mouse ortholog, overexpression, constitutive coupling).
- PMID:15296717 (Shima et al. 2004, Dev Cell; abstract). Celsr2 knockdown in organotypic brain
  slices simplifies dendritic arbors of cortical pyramidal and Purkinje neurons by branch
  retraction; cadherin-domain homophilic interaction appears needed for maintenance. Source of
  the rat IMP (dendrite morphogenesis) and mouse IDA (homophilic cell-cell adhesion) rows that
  the BHF-UCL ISS rows transfer (species as curated by BHF-UCL; the abstract does not state it).
- PMID:17618280 (Shima et al. 2007, Nat Neurosci; abstract). Celsr2 and Celsr3 are "activated
  by their homophilic interactions"; in rat neuron cultures Celsr2 enhances neurite growth while
  Celsr3 suppresses it, a difference traced to one transmembrane residue; second-messenger
  (calcium) signalling implicated.
- PMID:36712970 (Basta et al. 2023, Front Cell Dev Biol; full text; mouse). Celsr2 interacts
  homophilically in trans in keratinocytes but is much less enriched and more mobile at
  junctions than Celsr1; recruits Fz6 and Vangl2 to sites of homophilic adhesion; Celsr2 loss
  does not affect epidermal PCP. Cites Shima et al. for Celsr2-mediated aggregation of
  non-adhesive suspension cells.
- PMID:15955893 (Beall et al. 2005, J Androl; abstract; rat). Celsr2 in Sertoli and germ cells,
  in Golgi and a rab7-positive compartment, not at classic cadherin junctions; a recombinant
  Celsr2 cadherin-repeat fragment detaches germ cells from Sertoli cells. Source of the rat IMP
  "regulation of cell-cell adhesion" row.
- PMID:16484285 (Lahousse et al. 2006; abstract). Phthalate (MEHP) induces PKC/CK1-dependent
  Ser/Thr phosphorylation of transfected Celsr2 in HeLa cells and redistributes Sertoli-cell
  Celsr2 immunostaining (basal, then diffuse). Source of the mouse IDA plasma membrane and
  cytoplasm rows.

Biological roles (mostly mouse)

- PMID:20473291 (Tissir et al. 2010, Nat Neurosci; abstract). Celsr2-deficient mice: defective
  development and planar organisation of ependymal cilia, abnormal CSF dynamics,
  hydrocephalus; Celsr2/Celsr3 double mutants: ciliogenesis markedly impaired, lethal
  hydrocephalus; membrane distribution of Vangl2 and Fzd3 disturbed. Source of the mouse MGI
  rows (cilium assembly, cilium movement, regulation of protein localization, CSF secretion).
- PMID:25024228 (Boutin et al. 2014, PNAS; abstract). Two PCP signals in ciliated cells: one,
  controlled by Celsr2, Celsr3, Fzd3 and Vangl2, organises multicilia within a cell.
- PMID:25002511 (Qu et al. 2014, PNAS; abstract). Celsr2 acts redundantly with Celsr3 in
  forebrain axon guidance, phenocopying Fzd3; Vangl1/2 dispensable.
- PMID:20631168 (Qu et al. 2010, J Neurosci; abstract). Celsr2 controls the ability of facial
  branchiomotor neurons to migrate caudally (with Celsr3, mimicked by Fzd3).
- PMID:17079269 (Wada et al. 2006; zebrafish celsr2/off-road in neuroepithelium keeps facial
  motor neurons near the pial surface).
- PMID:34983065 (Wen et al. 2022, Brain; full text). Celsr2 restrains motor axon regeneration:
  mouse motor-neuron cKO improves axon regeneration and forelimb recovery after brachial plexus
  injury; in HUMAN embryonic spinal motor explants and motor neurons, CELSR2 shRNA increases
  axon outgrowth, fasciculation and growth-cone size, with higher GTP-Rac1/Cdc42, JNK and c-Jun.
  The only experimental work on the human protein with a GO-relevant readout -> NEW
  GO:0048681 negative regulation of axon regeneration (IMP).
- PMID:37186402 (2023, Glia; mouse astrocytes), PMID:36089108 (adult cortical synapses, mouse),
  PMID:35789199 (CA1 NMDAR, dendrites, social memory, mouse), PMID:36593433 (motoneuron
  synaptic stripping, mouse): later phenotypes; not used for annotation.
- PMID:12755329 (Morgan et al. 2003; abstract). Ectopic murine Flamingo (Celsr2 = mouse
  flamingo1) in Xenopus prevents Wnt-mediated posteriorisation of the neural plate by
  interfering with canonical Wnt signalling. This single gain-of-function experiment is the
  source (mouse IDA, BHF-UCL) of the human ISS/IEA rows for Wnt signaling pathway, regulation of
  DNA-templated transcription and neural plate A/P regionalization.
- Human/disease: biallelic CELSR2 variants in a Joubert patient (PMID:28052552), a de novo
  missense in congenital hydrocephalus (PMID:29983323, R2812W, uncertain significance), a rare
  GAIN-domain variant in familial idiopathic scoliosis (PMID:29240829). The 1p13 LDL-cholesterol
  GWAS locus (CELSR2-PSRC1-SORT1) acts mainly through SORT1; not a CELSR2 function.
- Cancer/other human cell work: knockdown in glioma cells (PMID:41184253) and primary Schwann
  cells (PMID:32988580, species not stated in abstract) reduces Wnt/beta-catenin readouts and
  proliferation -- the opposite sign to Morgan 2003; hepatocyte knockdown reduces lipid
  accumulation (PMID:34478580). Indirect; not annotated.

## Verdicts (summary)

- Core: plasma membrane; homophilic cell-cell adhesion (and NEW cell-cell adhesion mediator
  activity, ISS from mouse Q9R0M0); G protein-coupled receptor activity (Gs coupling of mouse
  ortholog, family membership); Wnt/PCP pathway (ependymal cilia, with Fzd3/Vangl2; NAS row
  accepted with the Wnt-initiation caveat); dendrite morphogenesis (rat knockdown).
- Non-core kept: calcium ion binding, GPCR signaling pathway, axonogenesis (IBA), cilium
  assembly, regulation of protein localization, animal organ development, cytoplasm.
- TOO_GENERAL: membrane (x2), transmembrane signaling receptor activity, cell adhesion, cell
  surface receptor signaling pathway, nervous system development, Wnt signaling pathway (x2).
- Over-annotated: adherens junction (IBA; Celsr2 is absent from classic cadherin junctions and
  poorly enriched at epithelial junctions), A/P pattern specification and neural plate A/P
  regionalization (single Xenopus overexpression experiment), regulation of cell-cell adhesion
  (a mediator, not a regulator).
- REMOVE: regulation of DNA-templated transcription (ISS, IEA): a plasma-membrane receptor; the
  source is a reporter-level readout of ectopic expression in Xenopus.
- obsolete GO:0044331 (IBA): the claim (cadherin-repeat-mediated cell-cell adhesion) holds;
  accepted, carried in core by GO:0007156 and GO:0098632. (Superseded: now MODIFY to GO:0007156,
  see Independent review fixes.)

PANTHER (data.pantherdb.org) is unreachable, so `just phylo` could not be run; IBA verdicts are
made without the tree extract.

## Affinage record assessment

Mostly accurate summary of the mouse literature. Defects: lists GO:0005929 cilium as a
localization, but no study places CELSR2 in the cilium (it acts on ciliogenesis/planar
organisation from the membrane); omits the G-protein coupling data (PMID:37224017) and the
dendrite work of Shima et al.; "engages Vangl2 and Fz6" overstates junction-recruitment data;
human-relevant claims (glioma, hepatocyte) are knockdown phenotypes in cultured cells.

## Open questions

- What ligand/trigger activates CELSR2 G-protein signalling in vivo; is Gs coupling relevant
  in neurons or ependymal cells?
- Does CELSR2 bind Wnt ligands, i.e. is GO:0060071 (Wnt-initiated PCP) literally right, or is a
  Wnt-independent PCP term more accurate?
- Opposite neurite-growth effects (enhances in rat cortical neurons, PMID:17618280; restrains
  in motor neurons after injury, PMID:34983065): cell-type or context dependent?

## Independent review fixes

- Obsolete GO:0044331 (IBA): ACCEPT -> MODIFY. Keeping a retired class is not actionable;
  QuickGO gives replaced_by GO:0098609 cell-cell adhesion. Refined to its descendant
  GO:0007156 homophilic cell-cell adhesion (accepted on the IEA and ISS rows; the row's quote
  shows homophilic trans interaction), with decomposed_into in_core_functions (the cadherin-
  mediated half is the core MF GO:0098632). Removed the claim that no live term restates it.
  Added a propagation_review (TERM_SCOPING_PROBLEM; PANTHER node not inspected). Supersedes the
  ACCEPT verdict above.
- The quote "Although Celsr2 can mediate cell aggregation when expressed in non-adhesive
  suspension cells" is from the Discussion of PMID:36712970 citing Shima et al. 2004
  (PMID:15296717), not a finding of that paper. Removed it from the GO:0007156 IEA row and the
  NEW GO:0098632 row, and attributed the aggregation result to Shima 2004 in both reasons.
- Description: "adult and human embryonic spinal motor neurons" -> "adult mouse and human
  embryonic spinal motor neurons" (PMID:34983065 uses adult Celsr2 cKO mice).
