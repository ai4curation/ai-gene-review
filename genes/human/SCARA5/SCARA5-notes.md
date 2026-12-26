# SCARA5 (scavenger receptor class A member 5, Q6ZMJ2) research notes

## Summary

SCARA5 is a 495-residue, single-pass **type II** membrane glycoprotein of the class A
scavenger receptor family (UniProt Q6ZMJ2: cytoplasmic 1-60, transmembrane 61-81,
extracellular 82-495, coiled coil 91-111, collagen-like domain 305-357, SRCR domain
393-493, six N-glycosylation sites, three SRCR disulfides). It assembles as a homotrimer.
The SRCR domain has a 1.70 A crystal structure (PDB 7C00, residues 392-495), which is why
UniProt rates protein existence at level 1 even though no human GOA row carries
experimental evidence.

**No human GOA row has positive experimental evidence.** All 21 rows are IBA
(GO_REF:0000033, GO_Central), IEA (GO_REF:0000120 combined methods / GO_REF:0000117 ARBA /
GO_REF:0000107 Ensembl Compara) or ISS (GO_REF:0000024, UniProt, donor mouse Scara5
Q8K299). Every UniProt FUNCTION/SUBUNIT/SUBCELLULAR LOCATION statement on the entry carries
`ECO:0000255|HAMAP-Rule:MF_03070`, i.e. it is the curated UniRule's text rather than a
human observation. The human literature is nevertheless substantial, and parts of it are
better than the annotations that exist.

## The orthologue's experimental base (mouse Scara5, Q8K299)

Checked in QuickGO (2026-12-22): Q8K299 carries IDA rows **assigned by UniProt** (not MGI)
from PMID:19154717 for GO:0070287 ferritin receptor activity, GO:0006879 intracellular iron
ion homeostasis, GO:0006897 endocytosis, GO:0005886 plasma membrane, GO:0009986 cell
surface **and GO:0034755 iron ion transmembrane transport**; an IPI row for GO:0070207
protein homotrimerization from PMID:16407294 (WITH/FROM UniProtKB:Q8K299, i.e. self); and an
IPI GO:0005515 with UniProtKB:P29391 (mouse Ftl1) from PMID:19154717. So every term
transferred to human by ISS/IEA is genuinely present on the donor — the batch-5
"donor does not carry the term" case does not arise here. The assigner for all of them is
UniProt, which is where the GO:0034755 defect below has to be filed.

## PANTHER / PAINT

`interpro/panther/PTHR48071/PTHR48071-entries.csv` places human SCARA5 (Q6ZMJ2), mouse
Scara5 (Q8K299), bovine SCARA5 (A5PJQ2) and zebrafish scara5 (Q5RFW0) all in subfamily
`PTHR48071:SF24`, whose PANTHER name ("DELETED IN MALIGNANT BRAIN TUMORS 1 PROTEIN-LIKE")
is misleading but whose membership is a clean SCARA5 orthologue group. The family as a whole
(PTHR48071, "SRCR-S1 Scavenger Receptor", 12 875 members) also contains MSR1, CD163, CD5L,
DMBT1 and neurotrypsin, so family-level and subfamily-level nodes carry very different
weight. `PTHR48071-paint.tsv` (the real PAINT seed export) shows:

- `PTN009038273` — IBD for GO:0070287, GO:0006879 and GO:0006897, **seeded by MGI:MGI:1918395
  alone**, taxon:32523 (Tetrapoda). MGI:1918395 resolves to mouse *Scara5* (EBI Proteins API:
  Q8K299 carries `MGI; MGI:1918395`). This is the SCARA5-specific node seeded by the human
  protein's own one-to-one orthologue, so the three iron/endocytosis IBA rows rest on the
  orthologue's own experiments. A one-seed donor list is not weak support (CLAUDE.md).
- `PTN008363696` — IBD for GO:0005886, taxon:7711 (Chordata), seeded by eight donors
  including MGI:MGI:1918395 (mouse Scara5 itself), UniProtKB:P21757 (human MSR1),
  UniProtKB:P30203 (human CD6) and UniProtKB:Q86VB7 (human CD163). Mouse Scara5 has an IDA
  plasma-membrane row, so the node is grounded on the orthologue as well as on paralogues.
- `PTN008569615` — IBD for GO:0005044, no taxon restriction, seeded by MGI:MGI:3606211 and
  UniProtKB:Q9UGM3 (human DMBT1). This is a family-level node whose seeds are **not** SCARA5
  orthologues. MGI:MGI:3606211 could not be resolved: QuickGO rejects bare MGI gene
  identifiers as geneProductId, data.pantherdb.org and www.alliancegenome.org are blocked in
  this environment, and I will not guess the gene. The GO:0005044 claim nevertheless stands
  on SCARA5's own data in both species (below), so the weak node does not decide the row.

PANTHER's own tree/alignment (`just phylo`) could not be generated: data.pantherdb.org is
blocked here, so `SCARA5-phylo.yaml` does not exist. No IBA row is overruled in this review,
so no tree quote is required.

## Key papers

- **PMID:16407294** (Jiang, Oliver, Davies & Platt 2006, J Biol Chem; abstract only in cache,
  `full_text_available: false`). **Murine** SCARA5 — the title says so and the cDNA "encodes
  491 amino acids", which matches mouse Q8K299 (491 aa) and not human Q6ZMJ2 (495 aa).
  "Expression in Chinese hamster ovary cells confirmed that the receptor assembles as a
  homotrimer and is expressed at the plasma membrane." "SCARA5-transfected cells bound
  Escherichia coli and Staphylococcus aureus, but not zymosan, in a polyanionic-inhibitable
  manner." Critically: "Unlike other class A scavenger receptors, the receptor was unable to
  endocytose acetylated or oxidized low density lipoprotein." The innate-immune role is only
  proposed: "we propose that this receptor may play important roles in the innate immune
  activities of these cells". Source of the GO:0070207 IPI row on the mouse orthologue.
  Note the abstract lists the domains in reverse orientation ("C-terminal intracellular,
  transmembrane, extracellular spacer, collagenous, and N-terminal scavenger receptor
  cysteine rich domains"), which contradicts UniProt's topology for a type II protein
  (cytoplasmic N-terminus 1-60, SRCR at the C-terminus 393-493). The Affinage record copies
  this inversion.
- **PMID:19154717** (Li et al. 2009, Dev Cell; full text cached). The foundational paper, on
  **mouse** Scara5. V5-tagged Scara5 in TRVb and MSC-1 cells: surface binding at 4 C
  ("we found immunodetectable patches of V5 and ferritin on the surface of non-permeabilized
  cells"), endocytosis at 37 C, competition by 100-fold excess unlabelled ferritin, co-IP in
  both directions with ferritin-avidin, ligand selectivity ("L-ferritin was the preferred
  ligand"; "H-ferritin, in contrast, was not captured, nor were transferrin, albumin,
  hemopexin-heme or lipocalin2:catecholate siderophore"), confirmation that it is not an
  acLDL receptor ("Scara5 differed from other scavenger receptors since it did not capture
  fluorescent acetylated LDL"), radio-iron incorporation, iron-responsive-element reporters
  ("Holoferritin upregulated CFP encoded by a 5' IRE reporter gene, and down regulated YFP
  encoded by a 3' IRE reporter gene, consistent with the transfer of iron to the cytoplasm"),
  and knockdown of endogenous Scara5 ("The interference with Scara5 expression inhibited
  fluorescein-ferritin endocytosis, measured by FACS"). **The mechanism of iron release is
  explicitly post-endocytic and acidification-dependent**: "Iron was likely obtained after
  endocytosis into an acidic compartment, because 4 C or inhibition of vacuolar H+ATPase with
  bafilomycin blocked iron capture and ferritin traffic to lysosomes". Nothing in the paper
  shows Scara5 moving an iron ion across a membrane.
- **PMID:31126000** (Swystun et al. 2019, J Thromb Haemost; full text cached). The best
  **human** experimental paper and the only one with a direct receptor assay on the human
  protein. Recombinant human SCARA5 binds human plasma VWF in a saturable, dose-dependent,
  calcium- and partly magnesium-dependent way (apparent Kd 0.5 nM), blocked by antibodies
  against full-length SCARA5, the collagenous domain or the SRCR domain, and attenuated by
  polyanions ("Long-chain PolyP, PolyG and dextran sulfate partially attenuated the
  interaction between VWF and SCARA5"). FVIII binds only via VWF. SCARA5-transfected HEK 293T
  cells bind and internalise VWF, and "VWF partially co-localized with early endosomal
  antigen-1 (EEA1) within 15 minutes". Human tissue IHC: podocytes in kidney, and littoral
  cells lining the splenic red pulp where SCARA5 colocalises with VWF. SCARA5 knockout mice
  show only a modest effect on human VWF half-life (84.9 vs 66.8 min), and the authors
  attribute that to the different (epithelial/fibroblast) expression pattern of mouse Scara5.
- **PMID:20038795** (Huang et al. 2010, J Clin Invest; abstract only in cache). **Human** HCC.
  SCARA5 is silenced by promoter hypermethylation and allelic imbalance; knockdown enhances
  growth, invasion, tumorigenicity and lung metastasis, overexpression suppresses them;
  "SCARA5 was found to physically associate with focal adhesion kinase (FAK) and inhibit the
  tyrosine phosphorylation cascade of the FAK-Src-Cas signaling pathway", with MMP9
  activation on silencing. Note the paper's own concluding sentence is self-contradictory
  ("contribute to HCC tumorigenesis and metastasis via activation of the FAK signaling
  pathway" — it is loss of SCARA5 that activates FAK).
- **PMID:38123517** (Callegari et al. 2024, Brain; full text cached). **Human**: a CSF IgM from
  a relapsing-remitting MS donor binds SCARA5. "Flow cytometry with transiently transfected
  cells showed no specific binding of B3 to PCDH18-transfected cells, but clear binding to the
  SCARA5 transfected cells" — antibody binding to intact, non-permeabilised transfected cells,
  i.e. direct human evidence that SCARA5 is exposed at the cell surface. Only the 495-residue
  isoform was bound; isoform 176 was not. The paper calls SCARA5 "the iron transporter
  SCARA5", a description that is mechanistically wrong (see GO:0034755 below) and that is
  widespread in the secondary literature.
- **PMID:36513999** (Liu et al. 2022, BMC Cancer; full text cached). **Human** ESCC lines TE-1
  and KYSE150. "The Co-IP assay demonstrated SCARA5 combines with ferritin light chain", and
  "we found that overexpression of SCARA5 resulted in elevated intracellular Fe2+
  concentration", with TFR1 unchanged. This is the only human evidence that SCARA5 binds the
  ferritin light chain — but it is a lysate co-IP in overexpressing cells, not a surface
  binding or uptake assay, so it supports ligand binding and intracellular iron change, not
  the endocytic half of GO:0070287.
- **PMID:39954713** (Chen et al. 2025, Cell Signal; abstract only). SCARA5-deficient **mouse
  embryonic fibroblasts and HCC cells** are less sensitive to erastin/RSL3 ferroptosis;
  "we confirmed that SCARA5 might enhance the intracellular availability of bioactive ferrous
  iron by promoting autophagic degradation of the major iron storage protein ferritin". Hedged
  ("might", "possibly") and mixed-species.
- **PMID:40084377** (2025, Am J Cancer Res) and **PMID:41270385** (Li et al. 2025, Phytomedicine;
  abstract only) extend the ferroptosis story: SCARA5 stabilising FTL in colon cancer, and a
  SCARA5-GPX4 co-IP in hepatic stellate cells with HSC-specific knock-in alleviating murine
  liver fibrosis. All of these place SCARA5 in intracellular protein-protein complexes (FTL,
  GPX4), which sits awkwardly with a type II plasma-membrane receptor whose SRCR and
  collagenous domains are extracellular. Treated here as unresolved, not as annotation support.
- **PMID:25259650** (Mendes-Jorge et al. 2014, PLoS One; full text cached). "Our results showed
  that Scara5, the specific receptor for L-ferritin, was expressed in mouse and human retinas in
  many cell types, including endothelial cells", and intravenously injected ferritin crossed the
  blood-retinal barrier via Scara5 — the transcytosis experiment is **mouse** in vivo. The same
  paper reports nuclear Scara5 by immunolabelling and nuclear/cytoplasmic fractionation
  ("Scara5 was found both in the nucleus and cytoplasm of retinal cells"), which is not credible
  for a type II plasma-membrane protein and is most likely antibody cross-reactivity; no
  annotation is proposed from it.
- **PMID:24061576** (Snail1 represses SCARA5 transcription during TGF-beta1-induced EMT),
  **PMID:34150631** (promoter methylation in NSCLC; ectopic SCARA5 upregulates HSPA5, inhibits
  FOXM1, G2/M arrest in A549), **PMID:30249289 / 27793664 / 29189991** (beta-catenin/TCF4 axis):
  these concern regulation *of* the SCARA5 gene, not function *of* the protein.
- **PMID:27647835** (Guo et al. 2016, J Immunol; abstract only). "SCARA5 is an HMGB1 recognition
  receptor that is negatively involved in HMGB1-mediated inflammation in pufferfish (Tetraodon
  nigroviridis) and zebrafish (Danio rerio) models." **Fish**, and the role is clearance of an
  inflammatory mediator, i.e. the opposite sign to initiating an innate immune response.
- **PMID:27035566** (Zhao et al. 2016, Mol Med Rep; abstract only). Human aortic smooth muscle
  cells: "Knockdown of SCARA5 by small interfering (si)RNA significantly inhibited
  PDGF-BB-induced HASMC proliferation and migration" — the **opposite sign** to the HCC/ESCC
  tumour-suppressor work. Read together with PMID:20038795 and PMID:36513999, the effect of
  SCARA5 on proliferation and migration is cell-type dependent, which is why no
  sign-specific regulation-of-migration term is proposed.
- **PMID:29093466** (2017, Sci Rep; full text cached). SCARA5 in mesenchymal stem cell
  commitment to the adipocyte lineage; the cell models (A33 preadipocytes, C3H10T1/2) are
  murine. Peripheral to the receptor's molecular function.

## Evidence for and against each annotated claim

| term | verdict | basis |
|---|---|---|
| GO:0070287 ferritin receptor activity (IBA, IEA, ISS) | ACCEPT, core | Full mouse receptor demonstration (PMID:19154717); human FTL co-IP (PMID:36513999). Endocytic half shown only in mouse. |
| GO:0005044 scavenger receptor activity (IBA) | ACCEPT, core | Definition is disjunctive ("modified LDL **or other polyanionic ligand**... Ligands include... Gram-positive and Gram-negative bacteria"), so the failure to take up acLDL does not falsify it; mouse bacterial binding and human polyanion-sensitive VWF binding + internalisation both fit. |
| GO:0006897 endocytosis (IBA, IEA, ISS) | ACCEPT, core | Mouse ferritin uptake; human VWF uptake. |
| GO:0006879 intracellular iron ion homeostasis (IBA, IEA, ISS) | ACCEPT, core | Mouse IRE reporters; human intracellular Fe2+ rise on overexpression. |
| GO:0005886 plasma membrane (IBA, IEA, ISS) | ACCEPT, core location | UniProt type II single-pass topology; mouse CHO surface expression; human surface binding of VWF and of an anti-SCARA5 IgM. |
| GO:0009986 cell surface (IEA, Ensembl from Q8K299 IDA) | ACCEPT | Human flow cytometry on intact transfected cells (PMID:38123517); mouse non-permeabilised surface patches (PMID:19154717). |
| GO:0016020 membrane (IEA, InterPro) | TOO_GENERAL | Plasma membrane asserted on three rows; an InterPro/UniRule mapping cannot support a deeper replacement, so MODIFY is barred. |
| GO:0016192 vesicle-mediated transport (IEA, from GO:0005044 + GO:0070287) | TOO_GENERAL | GO:0006898 receptor-mediated endocytosis, added here as a NEW row, is a descendant of GO:0016192 (QuickGO ancestors of GO:0006898 include GO:0016192; those of GO:0006897 do **not**). |
| GO:0070207 protein homotrimerization (IEA, ISS) | KEEP_AS_NON_CORE | Real (mouse CHO homotrimer, UniProt SUBUNIT) but an assembly property, measured only in mouse; not the receptor's function. |
| GO:0038187 pattern recognition receptor activity (IEA, ARBA) | MARK_AS_OVER_ANNOTATED | Mouse binds whole bacteria, but no PAMP was defined and no initiation of an innate immune response was shown ("we propose that this receptor may play important roles"); the fish work has SCARA5 *damping* inflammation. The binding half is already carried by GO:0005044. |
| GO:0034755 iron ion transmembrane transport (IEA, ISS) | **REMOVE** | See below. |

## The GO:0034755 over-annotation

`GO:0034755` is defined as "A process in which an iron ion is transported from one side of a
membrane to the other by means of some agent such as a transporter or pore" (OLS,
2026-12-22; not obsolete). SCARA5 is a cargo receptor, and GO's own note on
`GO:0038024 cargo receptor activity` — the direct parent of both `GO:0005044` and
`GO:0070287`, checked in OLS — says: "Cargo receptors transport substances by vesicular
transport, not by transmembrane transport. For transmembrane transporters, consider instead
the term 'transmembrane transporter activity ; GO:0022857'." SCARA5 has one 21-residue TM
helix and no channel or carrier architecture, and in PMID:19154717 iron reaches the cytosol
only after the ferritin cage has been endocytosed and the compartment acidified (bafilomycin
blocks it), i.e. across the endolysosomal membrane by some other transporter. The human rows
(IEA GO_REF:0000120 via UniRule UR000369453, and ISS GO_REF:0000024 from Q8K299) inherit the
mouse IDA row that UniProt made on Q8K299 from PMID:19154717, so the correction has to be
filed against UNIPROT. Recorded as a `WRONG_TERM` source defect, cause
`LABEL_WITHOUT_DEFINITION`, confidence CONFIRMED (full text read),
`requested_change: DELETE_ROW` (there is nothing to repoint it to: GO:0006897, GO:0070287 and
GO:0006879 all already sit on both entries), filed on the human IEA row with
`record: UniProtKB:Q8K299` so that it reaches the mouse seed and the UniRule consequent. The
widespread habit of calling SCARA5 "the iron transporter" (PMID:38123517's own title does it)
is probably how the term was chosen.

A second source defect is filed against AFFINAGE, `WRONG_STATEMENT` /
`requested_change: CHECK` / CONFIRMED, for the inverted domain orientation its findings table
reproduces from PMID:16407294's abstract.

## NEW row

**GO:0006898 receptor-mediated endocytosis**, IDA, PMID:31126000, `involved_in`. Not present in
GOA under any evidence code (checked against SCARA5-goa.tsv and QuickGO). It is a descendant
of GO:0006897 endocytosis, which GOA does carry, so it needs justification: the human paper
does not merely show that cargo gets in, it shows the receptor-specific mechanism the term
names — saturable high-affinity binding of VWF to recombinant human SCARA5 (Kd 0.5 nM),
blocked by anti-SCARA5 antibodies, no uptake by vector-only HEK 293T cells, and cargo in
EEA1-positive early endosomes within 15 min. GO:0006897 is kept as ACCEPT rather than
TOO_GENERAL because "endocytosis" is a respectably specific term that is informative on its
own (the 2026-11-14 maintainer ruling reserves TOO_GENERAL for terms that are imprecise on
their own, such as "membrane"); only the specific child goes into `core_functions`.

Considered and rejected:

- **GO:0005769 early endosome / GO:0005768 endosome** (Affinage asserts endosome). The human
  paper shows the *ligand* in EEA1-positive endosomes and only "partially co-localized with
  areas of SCARA5 expression"; it offers receptor recycling as an explanation for the partial
  overlap. That is not a demonstration of where SCARA5 itself resides. Left as a suggested
  experiment.
- **Negative regulation of cell migration / of the FAK cascade.** The FAK association
  (PMID:20038795) is real and human, but the sign of SCARA5's effect on proliferation and
  migration inverts between HCC/ESCC and vascular smooth muscle (PMID:27035566), and the
  mechanism is binding to a kinase rather than performing a step of migration. No term proposed.
- **Ferroptosis terms** (GO:0097707 and its regulation children). Four human/mouse papers
  report SCARA5 promoting ferroptosis, all via intracellular partners (FTL, GPX4) that a type
  II plasma-membrane receptor should not meet in the cytosol, and the strongest of them hedges
  ("might enhance"). GO:0006879 already carries the iron-level claim. Recorded as a knowledge
  gap and a suggested experiment instead.
- **Defense response to bacterium / innate immune terms.** Only binding was shown, in mouse,
  and the authors state the immune role as a proposal.

## Ontology gap

There is no GO term for von Willebrand factor receptor activity (OLS search for "von
Willebrand factor" in GO returns only `GO:0140158` and `GO:0033093`, neither a binding or
receptor term). `GO:0070287 ferritin receptor activity` shows GO is willing to mint
ligand-specific cargo receptor classes, and several receptors clear VWF, so a sibling class
would be usable; raised as a suggested question rather than asserted, since judging whether
the class is warranted needs the VWF-clearance cohort rather than this one gene.

## Curation gaps (not knowledge gaps)

- Mouse Scara5 (Q8K299) has no GO:0006898 row either, although PMID:19154717 supports one for
  the orthologue as plainly as PMID:31126000 does for human.
- Human SCARA5 has no annotation at all from the human VWF paper (PMID:31126000), the human
  FAK/HCC paper (PMID:20038795) or the human MS autoantigen paper (PMID:38123517), which is
  how a protein with a 1.70 A crystal structure and three substantial human papers ends up
  with 21 rows and no experimental evidence.
- The GO:0070207 ISS and IEA rows are one transfer per donor annotation from the same mouse
  IPI row, not a curator error; collapsed in the review's reasons, no duplicate defect filed.

## Open questions

1. Does human SCARA5 bind and internalise L-ferritin, as the mouse protein does? Only the
   lysate co-IP with FTL has been done in human cells.
2. Where does the receptor itself go after internalising cargo, and does it recycle?
3. How do the intracellular SCARA5-FTL and SCARA5-GPX4 interactions reported in the
   ferroptosis papers happen, given the protein's type II topology?
4. Which domain carries which ligand? Antibodies against both the collagenous and the SRCR
   domain block VWF binding; the SRCR domain alone is what PDB 7C00 resolves.
5. What explains the opposite signs of SCARA5 perturbation on proliferation/migration in
   carcinoma cells versus vascular smooth muscle?

## Independent review: findings applied (2026-12-22)

- Affinage `reference_review` enumerated five defects but filed only one, so items (3) and (5)
  would never have reached Affinage through `just export-source-defects`. Both are now filed:
  - WRONG_TERM / `localization` / DELETE_VALUE on GO:0005768. PMID:31126000 puts the *ligand* in
    EEA1-positive early endosomes and explains the partial overlap with SCARA5 by recycling;
    GO:0005768 is by definition where endocytosed material is delivered, so cargo arriving there
    is not a receptor localisation. The receptor's own annotated locations are GO:0005886 and
    GO:0009986.
  - WRONG_TERM / `molecular_activity` / REPOINT to GO:0070287. QuickGO (children of GO:0038024,
    checked 2026-12-22) confirms GO:0038024 is the direct is_a parent of both GO:0070287 and
    GO:0005044, which this gene already carries, so the grounding is strictly less informative.
    GO:0098631 rests only on "adhesive" in PMID:31126000's conclusion, which describes binding
    of a soluble plasma ligand; GO:0098772 is unsupported.
- GO:0034755 IEA row: added the `propagation_review` the ISS row already carried
  (TERM_SCOPING_PROBLEM; ROLE_CONFLATION, GRANULARITY_MISMATCH), with source entities taken from
  its own WITH/FROM. Two things came out of reading them: ensembl:ENSMUSP00000022610 is the
  Ensembl protein sequence of Q8K299 itself (EBI proteins API, 2026-12-22), so it is the same
  donor rather than independent support; and the committed InterPro2GO snapshot
  (`rules/arba/_interpro2go.txt`, version 2025-09-01) maps IPR034726 to GO:0034755 as well as to
  GO:0070287 and GO:0005886. The filed defect asks UniProt to delete the mouse IDA row and drop
  the term from UniRule UR000369453; the signature mapping is a second route to the human row,
  and on docs/source_defects.md's rule ("the content of a mapping ... is INTERPRO") it would be a
  separate INTERPRO defect. Not filed here - outside what this pass was asked to change - and
  recorded in the propagation_review comment instead.
- GO:0006897 IEA and ISS rows: both said "correct and core" while `core_functions` deliberately
  carries the descendant GO:0006898 instead. Appended the IBA row's explanation to each.
