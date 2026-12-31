# GNRHR (human, P30968) review notes

## 2026-11-26: de novo review

### Sources and searches

- `just fetch-gene human GNRHR`: 22 GOA rows, UniProt record, PANTHER family PTHR24241 (subfamily SF22).
- Deep research: no provider output is kept. Falcon and perplexity are not configured in this
  environment. Asta returned 20 papers retrieved on the wording of the prompt template (UniProt ID
  mapping, database papers), none on the receptor, so that file was discarded and not committed.
  The OpenScientist deep-research job (`just deep-research-openscientist human GNRHR`) ran for the
  two-hour limit and was stopped without writing a report.
- Own literature search, PubMed (E-utilities and the PubMed connector), 2026-11-26. Queries:
  "GnRH receptor mutants pharmacoperone misfolded rescue" (18 hits);
  "human gonadotropin-releasing hormone receptor structure (crystal OR cryo-EM)" from 2019 (13);
  "GNRHR mutations hypogonadotropic hypogonadism functional characterization" (45);
  "dominant-negative GnRH receptor mutants Leanos-Miranda"; "GNRHR heterozygous genetic load
  phenotypic spectrum Gianetti"; "gonadotropin-releasing hormone receptor Lys191 primate";
  "GnRH receptor carboxyl-terminal tail desensitization internalization"; "GnRH receptor[Title]
  signaling gonadotrope review Naor"; "GnRH pulse frequency gonadotropin subunit gene expression";
  "GNRHR hypogonadotropic hypogonadism reversal"; "GNRHR constitutional delay puberty heterozygous
  mutations"; "Gnrhr knockout mice gonadotrope hypogonadism". 46 papers were cached in
  `publications/`; 11 have full text, the rest are abstract-only.
- GO-CAMs: `gocams/index.tsv` has no row for GNRHR or P30968, so there is no model to review.

### What the gene product does

- Receptor for GnRH. The cloned human receptor binds GnRH analogues and signals
  [source: PMID:8386108 "Transfected COS-1 cells manifested a GnRH-stimulated increase in phosphoinositol turnover, with an EC50 of approximately 3 nM, which was inhibited by GnRH antagonists"].
- Coupling is to Gq/11 [source: PMID:10734055 "the murine and human GnRH receptors exclusively couple to G proteins of the G(q/11) family"]. In vivo, gonadotrope Gq/11 is what matters for basal
  fertility [source: PMID:34864945 "Gonadotrope-specific Gα q/11 knockouts exhibit hypogonadotropic hypogonadism and infertility, akin to the phenotypes seen in GnRH- or GnRHR-deficient mice"].
  A Gs contribution exists in a gonadotrope cell line and shows in mice only when GnRH drive is
  high (same paper), so cAMP signalling is not put in core_functions.
- No C-terminal tail [source: PMID:8386108 "most notably the lack of a cytoplasmic C-terminal domain"],
  hence no beta-arrestin recruitment or rapid desensitization [source: PMID:18039780 "they do not recruit beta-arrestin, nor do they undergo rapid desensitization"]. The crystal structure agrees: the
  chain ends at Leu328, the last residue of helix 7 (bioinformatics RESULTS.md).
- GnRH-II acts through this receptor in humans [source: PMID:15082521 "it appears that GnRH II signaling occurs through the type I GnRH receptor"].
- Inefficient folding of the human receptor, linked to Lys191 [source: PMID:10379888 "Deletion of Lys191 from the human GnRH receptor caused a 4-fold increase in receptor expression in COS-1 and HEK 293 cells"] [source: PMID:16446355 "a higher percentage of human GnRHRs are misfolded structures"].
- Isoform 2 (truncated) is inactive and inhibits the full-length receptor in co-transfected cells
  [source: PMID:9259321 "the splice variant was incapable of ligand binding and signal transduction"].

### Disease mechanism (HH7), for the companion disease entry

- Mode: autosomal recessive, loss of function, from partial to complete. gnomAD: pLI 0.02,
  observed/expected loss of function 0.50; 40 predicted loss-of-function variants, no homozygotes.
- Dominant-negative: shown only in co-transfected cells [source: PMID:12843188 "Inhibition varied depending on the particular hGnRHR mutant coexpressed and the ratio of hGnRHR mutant to WT hGnRHR cDNA cotransfected"] [source: PMID:15886197 "due to oligomerization and retention in the endoplasmic reticulum"]. Heterozygous parents in the recessive pedigrees are unaffected, so this is an in
  vitro property of misfolded mutants and not the inheritance mechanism. Among compound
  heterozygotes one mutant can lower the other's function [PMID:15728205].
- Gain of function: none reported in patients. Constitutively active mutants exist only as
  engineered helix 6 substitutions revealed after pharmacoperone rescue [PMID:22595961].
- Main molecular mechanism: misfolding and endoplasmic reticulum retention [source: PMID:12843188 "Loss of function by 11 of 13 naturally occurring mutations in the human GnRH receptor (hGnRHR) was thought to result from impaired ligand binding or effector coupling, but actually results from receptor misrouting"]. Structural counterpart: 30 of 39 modelled disease variants are buried, 19 classed
  as transmembrane core packing.
- Minority mechanisms: lowered GnRH affinity at extracellular positions (N10K, G99E, Q106R) and
  impaired G-protein coupling at the cytoplasmic interface (R262Q; R139H and R139C in the DRS motif).
- Phenotype is normosmic [source: PMID:11297587 "Five unrelated probands (3 men and 2 women), all normosmic"]. The defect is pituitary resistance to GnRH, not GnRH deficiency or failed GnRH
  neuron migration. The UniProt disease text and the disease name ("with or without anosmia") are
  the generic text of the hypogonadotropic hypogonadism series.
- Animal models: ENU Gnrhr mutant mouse [PMID:15625238], E90K knock-in mouse [PMID:22918878], and
  rescue of the knock-in by a pharmacoperone [PMID:24324164].

### Disagreements with sources

- E90-K121 salt bridge (PMID:19095769, repeated in PMID:22918878): contradicted by mutagenesis
  [source: PMID:30476558 "excluding a salt-bridge interaction"] and by 7BR3, where the side chains are
  9.9 A apart. Recorded as an OVERTURNED finding on PMID:19095769.
- UniProt lists P146S as an HH7 variant (from PMID:25077900, abstract-only here, and the abstract
  is about CHD7). gnomAD has it at 1.1e-3 with four homozygotes. Raised as a question, not as a
  source defect, because the paper's variant table was not read.

### Annotation decisions that needed thought

- GO:0007186 and GO:0016020 each get two different actions across rows. That follows the
  2026-11-14 ruling: the IBA and IEA rows stop at the general term (kept, or TOO_GENERAL for
  membrane), while the TAS rows cite papers whose own data support the specific term (MODIFY).
  `just validate` reports the mix as two warnings.
- GO:0032274 gonadotropin secretion (NAS) is corrected to positive regulation of gonadotropin
  secretion. The receptor signals for release; the secretory machinery does the releasing.
- No NEW rows. GO:0007200 is reached through a MODIFY replacement and core_functions.
- GO:0007204 positive regulation of cytosolic calcium ion concentration was considered and not
  proposed. PAINT asserts it at two nodes of the family (PTN000662574, PTN001544204), neither on
  the GNRHR lineage. Calcium mobilization is real for GNRHR, but it is the downstream readout of
  the phospholipase C pathway already captured by GO:0007200, so a separate NEW row would add a
  consequence of an accepted term and not a distinct role.

### Family, module

- PTHR24241 family review added (GnRH receptor clade and the root nodes that reach GNRHR).
- The existing module `kndy_gnrh_pulse_generator` stops at GnRH release and already names
  pituitary GnRHR signalling as downstream. No module was created or edited in this review.

### Left open

- OpenScientist hypothesis job (`just gene-hypothesis-research openscientist human GNRHR`, free-text
  hypothesis that Glu90 belongs to the helix 2-3-6 interhelical network and does not form a salt
  bridge with Lys121, two iterations): launched 2026-11-26 and stopped at the session's background
  time limit without writing a report. The empty output directory was removed. The local structure
  measurement (RESULTS.md, Result 3) stands on its own; no OpenScientist result is used anywhere.
- The penetrance of Q106R and R262Q homozygosity was not sent to OpenScientist; it is recorded as a
  knowledge gap and a suggested experiment.

## 2026-11-26: distance correction

- The companion disease-entry session pointed out that PDB 9U4W is deposited with hydrogens and
  that `02_variant_structure.py` kept them on the GnRH and G-alpha-q side. Confirmed (8,486
  hydrogen atoms in the file) and fixed. Heavy-atom distances: R139 to G-alpha-q 3.7 A (was 3.0),
  P146 3.6 (was 2.8), R262 5.2 (was 4.4), Y283 to GnRH 2.8 (was 2.5). R262Q and R262W move from
  the computed interface class to unresolved, because R262 itself is outside the 4.5 A cutoff;
  its neighbours A261, K264 and T265 remain G-alpha-q contacts, and the published coupling defect
  is unchanged. No annotation action changes.

## 2026-12-19: module, GO-CAM decision, follow-up fixes

- **Module.** `modules/gnrh_receptor_signaling.yaml` is new. The companion disease entry pointed out
  that core_functions names three processes (GO:0007200, GO:0097211, GO:0032278) without their order.
  The module gives the order: GnRH binding to the receptor at the plasma membrane, Gq/11 activation,
  then phospholipase C-beta, calcium and protein kinase C, which it includes by reference to
  `gpcr_plc_calcium_pkc_signaling` (the same pattern as the angiotensin II and calcium-sensing
  receptor modules). It is a receptor signalling mechanism, not a tissue context: the gonadotrope is
  recorded as cell-type context and the gonadotropin subunits and secretory machinery are named as
  the outcome, not modelled as parts. `kndy_gnrh_pulse_generator` is unchanged; it ends at GnRH
  release, where this module begins. Members and PANTHER ids were read from the members' UniProt
  records and `interpro/panther/PTHR24241/PTHR24241-paint.tsv`.
- **GO-CAM.** Checked again on current main: `gocams/index.tsv` has no activity for GNRHR, mouse
  Gnrhr or rat Gnrhr. The only cached model that mentions GnRH is gomodel:68d5ebd600001111
  (kisspeptin and KISS1R in GnRH neurons), which stops at GnRH release and has no pituitary activity,
  so there is nothing to review. No model was authored. This repository is read-only for GO-CAMs
  (the gocam-curation skill: models are cached and reviewed, never edited or uploaded), and it has no
  committed form for a proposed model; the only way to deliver one is to create it in Noctua, which
  was not done. The module carries the same content in the repository's own form. A model, if
  someone creates it, would have four activities: GNRH1 with GO:0005183 in the extracellular region;
  GNRHR with GO:0004968 at the plasma membrane; GNAQ (or GNA11) with GO:0003925; PLCB1 with
  GO:0004435; each directly positively regulating the next, all part of GO:0007200, with
  PMID:8386108, PMID:10734055 and PMID:18708085 as evidence.
- **GO:0034975 protein folding in endoplasmic reticulum** (used in the disease entry for the
  misfolding mechanism) was considered for the gene and not proposed. Folding is done to the
  receptor by the endoplasmic reticulum chaperone and quality-control machinery; the receptor is the
  substrate and does none of that work, so by the participation test it is not a function of GNRHR.
  The term is right for the disease mechanism node, where it names the process that fails.
- **Follow-up to the merged review's optional suggestions:** `file:rules/arba/_interpro2go.txt` is
  now declared in references; core_functions quotes the sentence about the receptor reaching the
  plasma membrane; the suggested experiment no longer calls R262Q and R262W interface variants; the
  unwrapped paragraph in RESULTS.md is rewrapped.
