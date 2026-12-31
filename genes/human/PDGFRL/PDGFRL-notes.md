# PDGFRL (Q15198) curation notes

## Literature search (2026-12-07)

No deep-research provider output was generated for this gene (no provider API
keys in this environment); these notes are the literature synthesis.

Queries run against PubMed E-utilities on 2026-12-07:

- `PDGFRL[tiab] OR PRLTS[tiab]` returned 57 records. Roughly a dozen are about
  Perrault syndrome, whose abbreviation PRLTS collides with the old gene symbol,
  and are irrelevant. Most of the remainder are expression signatures, prognostic
  gene panels, methylation or copy-number screens and livestock association
  studies that mention PDGFRL without studying the protein.
- Papers that study the PDGFRL gene or protein itself were fetched into
  `publications/`: PMID:7898930, PMID:9197531, PMID:20333786, PMID:28407304,
  PMID:22926996, PMID:40779842, PMID:40543810. PMID:19815557 is the source of
  UniProt's GRB2/TNK2 complex statement. All of these are cached abstract-only.

## What the protein is

- Cloned from a region of 8p21.3-p22 that is commonly deleted in hepatocellular,
  colorectal and lung carcinomas, and named PRLTS for its similarity to the
  PDGF receptor beta extracellular region [source: PMID:7898930 "As this gene encodes a protein of 375 amino acids that bears significant sequence similarity to the extracellular (ligand-binding domain of platelet-derived growth factor receptor beta, we have designated it PRLTS (PDGF-receptor beta-like tumor suppressor)"].
- The UniProt record shows a signal peptide (1-21), two Ig-like C2-type domains
  (62-159, 272-375), N-glycosylation sites and no transmembrane segment and no
  kinase domain; UniProt calls it secreted by curator inference
  [source: file:human/PDGFRL/PDGFRL-uniprot.txt "SUBCELLULAR LOCATION: Secreted"].
  So PDGFRL resembles only the ectodomain of PDGFRB. It cannot be a
  transmembrane receptor tyrosine kinase.
- Somatic mutations were reported in carcinomas [source: PMID:7898930 "somatic missense and frame-shift mutations were found in two HCCs and one CRC"], but in prostate
  cancer mutation is rare despite frequent LOH [source: PMID:9197531 "Although loss of heterozygosity at the PRLTS gene locus is a relatively common abnormality, mutation of this gene is rare in prostate cancer."].

## Function: unknown

- The field itself says the molecular function is unknown [source: PMID:28407304 "However, nothing is known about the molecular function of PDGFRL."].
- Cell-type-dependent effects on proliferation: overexpression promotes
  proliferation of chondrocytic HCS-2/8 cells and inhibits MDA-MB-231 breast
  cancer cells [source: PMID:28407304 "the proliferation of chondrocytic HCS-2/8 cells was promoted by PDGFRL overexpression, whereas that of the breast cancer-derived MDA-MB-231 cells was inhibited"].
- Refolded recombinant PDGFRL made in E. coli inhibited proliferation of HCT-116
  colorectal cancer cells [source: PMID:20333786 "recombinant human PDGFRL (rhPDGFRL) could efficiently inhibit the proliferation and invasion of CRC HCT-116 cells"].
  Bacterially made, refolded protein from inclusion bodies; I do not treat this
  as establishing a physiological activity.
- Secretome proteomics found PDGFRL elevated in osteoarthritic cartilage, and an
  anti-PDGFRL antibody slowed spontaneous OA in STR/ort mice [source: PMID:40779842 "Through LC-MS/MS-based secretome analysis, we identified platelet-derived growth factor receptor-like protein (PDGFRL) as a novel factor significantly upregulated in osteoarthritic cartilage"]. This supports secretion and a
  disease association, not a molecular mechanism.
- A transcriptome study placed PDGFRL downstream of GLIPR2 in an AKT/mTOR axis
  during endothelial-mesenchymal transition [PMID:40543810]. Correlative; no
  binding partner or receptor was identified.
- Behcet disease association of rs17633132 [PMID:22926996].
- No study tests whether PDGFRL binds any PDGF isoform. I found no binding,
  receptor, or signalling assay for the protein.

## Assessment of GOA rows

- GO:0004992 platelet activating factor receptor activity (TAS, ProtInc,
  PMID:7898930): platelet-activating factor is a lipid mediator whose receptor is
  a seven-transmembrane GPCR. PDGFRL is a secreted Ig-domain protein with no
  transmembrane segment. The row looks like a confusion of "platelet-derived
  growth factor" with "platelet activating factor". REMOVE, with a source defect
  to ProtInc. The derived GO:0007186 GPCR signalling row (GO_REF:0000108)
  falls with it.
- GO:0005019 / GO:0005017 PDGF (beta-)receptor activity (TAS; IEA ARBA): rest on
  sequence similarity to the PDGFRB ligand-binding region only. GO places both
  terms under transmembrane receptor protein tyrosine kinase activity, which a
  secreted protein without a kinase domain cannot have. The row's evidence does
  not show PDGF binding, so MODIFY to GO:0048407 platelet-derived growth factor
  binding is not supported. MARK_AS_OVER_ANNOTATED. The receptor-kinase
  inheritance project (open PR) proposes reparenting these ligand-named receptor
  terms off the kinase class; even then, a secreted protein is not a receptor.
- Derived PDGF-signalling BP rows (GO_REF:0000108 from those MF rows): no
  evidence that PDGFRL takes part in PDGF receptor signalling; same verdict as
  the MF rows they derive from.
- GO:0005576 extracellular region (IEA, UniProt SubCell): consistent with the
  signal peptide, lack of a TM segment and detection in a cartilage secretome.
  Kept.

No core function can be stated. Recorded as an MF/BP knowledge gap.

## 2026-12-07: UniProt TNK2/GRB2 subunit statement (PR review follow-up)

- The PDGFRL UniProt entry has "SUBUNIT: Forms a complex composed of PDGFRL, TNK2 and
  GRB2.", from PMID:19815557 (reference line "INTERACTION WITH GRB2 AND TNK2"). The
  first version of this review said no binding partner had been demonstrated without
  addressing it.
- PMID:19815557 is about cytoplasmic ACK1 (TNK2) binding receptor tyrosine kinases via
  GRB2; its abstract names Axl, LTK and ALK [source: PMID:19815557 "we have identified additional receptor tyrosine kinases, including Axl, leukocyte tyrosine kinase, and anaplastic lymphoma kinase, that can bind to the ACK1/MIG6 homology region"].
- A forced `fetch-pmid` re-fetch (into a scratch directory) still gave abstract only:
  PMC2787358 is publisher-restricted (PMC XML refused, HTML 403). Europe PMC's
  full-text XML endpoint also failed.
- Leads, not a reading: Europe PMC full-text index search restricted to this paper
  finds the token "PDGFR" in the body, and finds nothing for "PDGFRL", "PRLTS" or
  "PDGF receptor". UniProt's TNK2 entry (Q07912) cites the paper for complexes with
  "numerous receptor tyrosine kinases (RTK) including LTK, AXL or PDGFRL", i.e. it
  treats PDGFRL as an RTK. PDGFRA (P16234) and PDGFRB (P09619) entries do not cite the
  paper.
- Decision: the statement is cited and recorded as a SUSPECTED UniProt WRONG_STATEMENT
  with requested_change CHECK on the PMID:19815557 reference_review. Candidates for
  what was actually assayed (PDGFRA/PDGFRB) are named as candidates only. Description
  and knowledge gap now say "no extracellular ligand or receptor" and mention the
  unconfirmed complex. MF_DARK kept: even if real, a cytoplasmic kinase/adaptor complex
  does not give secreted PDGFRL a molecular activity.
- ARBA00086067 (rule behind the GO:0005017 IEA): one condition set, CATH FunFam
  2.60.40.10:FF:000223 plus Mammalia (UniProt ARBA API, 2026-12-07). Reported as a
  PROBABLE WRONG_TERM CHECK; the row stays MARK_AS_OVER_ANNOTATED for consistency with
  its child GO:0005019, which is kept as an over-annotation.
