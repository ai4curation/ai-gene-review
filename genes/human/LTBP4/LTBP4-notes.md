# LTBP4 (human, Q8N2S1) review notes

## 2026-12-25: de novo review, co-reviewed with the dismech entry for MONDO:0013170

Scope: full review of the 42 GOA rows, PANTHER family PTHR24034 (LTBP clade),
an elastic fiber assembly module, and a feature map for variant placement
(`LTBP4-bioinformatics/`). No cached GO-CAM contains LTBP4: `gocams/index.tsv`
and the cached `*-src.yaml` models have no row for UniProtKB:Q8N2S1 or
MGI:1321395 (the only LTBP in the index is zebrafish *ltbp3*).

### Deep research

No provider deep-research file is committed for this gene. What was tried:

- `just deep-research-falcon human LTBP4 --fallback perplexity-lite` failed:
  the falcon and perplexity providers are not configured in this environment
  ("Provider 'perplexity' not available. Available: asta, openscientist,
  claude_code").
- `just deep-research-asta human LTBP4` ran, but the retrieval returned 20
  papers none of which is about LTBP4 (database and proteomics method papers).
  The output was not kept.
- `just deep-research-openscientist human LTBP4` was submitted (job
  2ad56ed7-c6fd-4160-a704-9daa09ccc3ab). The shared OpenScientist queue was
  saturated (four jobs queued, none running, when checked), and the job was
  cancelled when its local wrapper was stopped after 25 minutes. It was not
  resubmitted, so as not to add to a queue that other sessions on the same key
  were waiting in. No OpenScientist hypothesis job was run either: the open
  questions about LTBP4 (see `knowledge_gaps`) need wet-lab work, not a
  computation.
- My own search stands in for it: PubMed
  `LTBP4[Title/Abstract] OR "LTBP-4"[Title/Abstract]` (212 records, 150 titles
  screened) plus a targeted query for the fibronectin/heparin and Ltbp4S
  knockout papers. 39 papers cached, 14 with full text; PMID:9660815 was also
  read in full on the publisher site. Papers read are listed under
  `references` in the review.

### What LTBP4 is

A large secreted multidomain glycoprotein of the fibrillin/LTBP family.
[source: PMID:9271198 "LTBP-4 consists of 20 EG modules, 17 of them with a consensus sequence for calcium binding, 4 TB modules with 8 cysteines and several proline-rich regions."] It is made in two main N-terminal forms from separate
promoters, LTBP-4L and LTBP-4S [source: PMID:20175115 "This tissue-specific expression pattern was found to originate from control of transcription by two independent promoters."].

### Primary function: elastic fiber assembly, independent of TGF-beta

- Human disease: biallelic loss causes cutis laxa with severe pulmonary,
  gastrointestinal and urinary involvement. [source: PMID:19836010 "Impaired synthesis and lack of deposition of LTBP4 into the extracellular matrix (ECM) caused increased transforming growth factor-beta (TGF-beta) activity in cultured fibroblasts and defective elastic fiber assembly in all tissues affected by the disease."]
- Mechanism in human cells: LTBP4 lines fibulin-5 and tropoelastin up on
  microfibrils. [source: PMID:23382201 "Decreased expression of LTBP-4 in human dermal fibroblast cells by siRNA treatment abolished the linear deposition of fibulin-5 and tropoelastin on microfibrils."] [source: PMID:23382201 "the addition of recombinant LTBP-4 to cell culture medium promoted elastin deposition on microfibrils without changing the expression of elastic fiber components"]
- It does not need its TGF-beta cargo for this. [source: PMID:23382201 "This elastogenic property of LTBP-4 is independent of bound TGF-β because TGF-β-free recombinant LTBP-4 was as potent an elastogenic inducer as TGF-β-bound recombinant LTBP-4."]
- Mouse genetics separate the two roles. [source: PMID:19016471 "Reversal of the air-sac septation defect was not associated with normalization of the elastogenesis indicating two separate functions of LTBP-4 as a regulator of elastic fiber assembly"] (sentence continues
  in the abstract). [source: PMID:24962333 "Expression of a form of Ltbp4 that could not bind latent TGFβ did not affect lung phenotype indicating that normal lung development does not require the formation of LTBP4-latent TGFβ complexes."]
- Partners, by region (coordinates in `LTBP4-bioinformatics/RESULTS.md`):
  - C-terminal region to fibrillin-1 and fibrillin-2 N-termini.
    [source: PMID:12429738 "the C-terminal end of LTBP-4 binds equally well to fibrillin"] [source: PMID:19349279 "in fibrillin-1 (Fbn1) null fibroblast cultures, LTBP-1 and LTBP-4 are not incorporated into microfibrils"]
    [source: PMID:20855508 "The BIAcore assays established that the rF86 fragment binds the L1K and L4K peptides with the same high affinity (Kd = 20–25 nM)"] [source: PMID:22495824 "LTBP-3 and LTBP-4 are not incorporated into a matrix lacking fibrillin-1 microfibrils, whereas LTBP-1 is still deposited"]
  - C-terminal region to tropoelastin. [source: PMID:34539739 "CWT binds to tropoelastin with binding affinity of 57 nm"]
  - N-terminal region to fibronectin and heparin. [source: PMID:18585707 "LTBP-4 was found to possess heparin binding activity, especially in its N-terminal region."] [source: PMID:18585707 "we found that LTBP-4 binds directly to fibronectin (FN), which was indispensable for the matrix assembly of LTBP-4"]
  - Fibulin-5 (LTBP-4S axis) and fibulin-4 (LTBP-4L axis). [source: PMID:25713297 "We identified fibulin-4 as a previously unknown interaction partner of both Ltbp-4 isoforms"] [source: PMID:31548410 "Interaction with fibulin-4 surprisingly induced a conformational switch from the compact to an elongated LTBP-4L structure."] [source: PMID:27339457 "We show that fibulin-4 binds stronger than fibulin-3 and -5 to LTBP1s, 3, and 4s"]
  - Cell surface heparan sulfate proteoglycans, not integrins.
    [source: PMID:40168061 "Cell binding to FBLN4 and LTBP4 was strongly inhibited in the presence of heparin, heparan sulfate, or after enzymatic removal of heparan sulfate"] [source: PMID:40168061 "Cell interactions with FBLN4 and LTBP4 isoforms are not dependent on integrins"]
- Isoform division of labour in mouse. [source: PMID:25713297 "most Ltbp4−/−mice died between P8 and P14 (Fig. 1B), whereas Ltbp4S−/− mice survived to adulthood"]
  [source: PMID:27585882 "these novel in vivo data clearly establish a functional link between Ltbp-4L and fibulin-4"]
- Redundancy with LTBP2 for microfibril bundles. [source: PMID:28252045 "These data suggest that LTBP-2 and -4 have critical overlapping functions in forming the robust structure of microfibrils in vitro and in vivo."]

Participation test for the proposed process term (elastic fiber assembly):
LTBP4 is not the thing being assembled and not merely required. It supplies
structure that a step depends on: it binds the fibulin-tropoelastin cargo and
the microfibril and positions one on the other, and adding the purified
protein to cells restores the step. Comparator check, run against QuickGO by
term id (`goId=GO:0048251`, human and mouse, exact): 95 rows; the accessory
proteins in the same role carry the term (FBLN5 IMP, EFEMP2 IMP, MFAP4 IDA,
Emilin1 IMP), and neither human LTBP4 nor mouse Ltbp4 does. The query returns
positives, so the absence on LTBP4 is a gap, not a convention.

### Secondary function: carrier of latent TGF-beta1

- Biochemically real. [source: PMID:9660815 "LTBP-4 was secreted from cultured human lung fibroblasts both in a free form and in a disulfide bound complex with a TGF-beta. LAP-like protein."]
- Weak and TGF-beta1 specific. [source: PMID:10930463 "LTBP-1 and LTBP-3 bound efficiently all TGF-beta isoforms, LTBP-4 had a much weaker binding capacity, whereas LTBP-2 as well as fibrillins -1 and -2 were negative."]
  [source: PMID:15567420 "Although 8-Cys3(LTBP-1) binds proTGF-betas effectively, the domain from LTBP-4 does so poorly."] The sequence comparison in
  `LTBP4-bioinformatics/` locates the substituted residues (A1189, S1216,
  R1219) and the QQ dipeptide (1221-1222).
- Isoform bias. [source: PMID:20175115 "During secretion, LTBP-4L was complexed with TGF-beta1, whereas the majority of LTBP-4S was secreted in a free form."]
- Physiological weight is unsettled, and the sign of the effect differs
  between systems:
  - more TGF-beta activity when LTBP4 is lost: patient fibroblasts
    (PMID:19836010, PMID:22829427) and Ltbp4S-/- lung
    [source: PMID:19016471 "The air-sac septation defect was associated with excessive TGF-beta signaling and was reversed by lowering TGF-beta2 levels."];
  - less: [source: PMID:15466481 "Lung fibroblasts from these mice produced decreased amounts of active TGF-beta, whereas secretion of latent TGF-beta was significantly increased."] and [source: PMID:19056849 "Bleomycin-induced TGF-beta1 activation required LTBP-4, since lung fibroblasts deficient in LTBP-4 did not activate TGF-beta1."];
  - a receptor-level effect: [source: PMID:25882708 "TGFβ receptors 1 and 2 (TGFBR1 and TGFBR2) were reduced at the protein but not at the ribonucleic acid level."] One laboratory; not taken as a function of LTBP4.
  - The isoform raised in the mutant lung is TGF-beta2, which LTBP4 does not
    carry [source: PMID:19016471 "Thus, the phenotype is not directly reflective of a change in TGF-beta1, the only TGF-beta isoform known to complex with LTBP-4."], and the knock-in that cannot bind latent TGF-beta is normal
    (PMID:24962333). I read the TGF-beta changes in LTBP4 deficiency as
    secondary to the matrix defect.
- Muscle modifier. [source: PMID:19884661 "Insertion of 12 amino acids into the proline-rich region of LTBP4 reduced proteolytic cleavage and was associated with reduced TGF-beta signaling, decreased fibrosis, and improved muscle pathology in a mouse model of muscular dystrophy."] [source: PMID:27148972 "we found that myostatin forms a complex with LTBP4"] Relevant to the Duchenne
  modifier association, not to the cutis laxa mechanism.

### GO term notes

- `GO:0035583` sequestering of TGFbeta in extracellular matrix and
  `GO:1901388` regulation of TGF-beta activation are obsolete (QuickGO:
  "represents a molecular function and not a real GO process"). I do not use
  either. The retained process term for the TGF-beta role is the existing
  `GO:0017015`.
- `GO:0031012` extracellular matrix, `GO:0001527` microfibril and
  `GO:0071953` elastic fiber all have `GO:0005576` extracellular region among
  their is_a/part_of ancestors (QuickGO ancestors query, 2026-12-25; matrix
  reaches it through `GO:0030312` external encapsulating structure). The
  extracellular region rows are therefore entailed by the location rows kept
  in the review, which is the basis for `TOO_GENERAL` on them. An earlier
  version of this note said the opposite and was wrong.
- `GO:0005024` transforming growth factor beta receptor activity (NAS) is a
  transmembrane receptor serine/threonine kinase activity. LTBP4 has no
  transmembrane segment and no kinase domain (`LTBP4-bioinformatics/`), so the
  row and the IEA process derived from it (`GO:0007178`, via GO_REF:0000108)
  are removed.
- Integrin binding (NAS) rests on a predicted motif in one N-terminal form
  [source: PMID:9660815 "One of the alternative amino-terminal forms contained an RGD sequence, indicating possible cell-surface interactions with integrins."].
  None of the four current UniProt isoforms contains RGD (scan in
  `LTBP4-bioinformatics/`), and cell binding is integrin independent
  (PMID:40168061).

### Numbering

Three protein numberings are in use; see `LTBP4-bioinformatics/RESULTS.md`.
The UniProt canonical sequence (1624 residues, LTBP-4L) is not MANE Select
(NM_001042545.2, 1557 residues, LTBP-4S), and the cutis laxa literature uses a
third, NM_003573 (1587 residues). Legacy C274 is canonical C311.

### Coordination with the dismech session

Function brief sent 2026-12-25 (core functions, contested points, GOA rows
judged wrong, numbering warning, feature map location). One correction sent
afterwards: the protease-sensitive proline-rich hinge of the muscular
dystrophy work is canonical 483-565 [source: PMID:25338755 "Constructs representing the proline-rich region, amino acids 483–565 (PRR)"], not the second
proline-rich linker at 1130-1179.

### Beyond the gene

- Family: `interpro/panther/PTHR24034/PTHR24034-review.yaml` assesses the
  LTBP4 node (TGF-beta binding, sound), the family-wide extracellular matrix
  node (holds for LTBPs and fibulins; left unresolved as a whole because it
  also reaches CRELD1 and CRELD2, not examined) and the two elastic fiber
  assembly nodes of fibulin-4 and fibulin-5. There is no PAINT elastic fiber
  assembly node for LTBP4 because no experimental annotation exists to seed it.
- Module: `modules/elastic_fiber_assembly.yaml` (new): fibrillin-1 scaffold,
  LTBP4 adaptor, fibulin-5 delivery, fibulin-4 activation and lysyl oxidase
  recruitment, tropoelastin, lysyl oxidase cross-linking. The existing
  `tgfb_smad_signaling` module starts at the receptor and does not model
  latency, so LTBP4 was not added to it.
- GO-CAMs: none contains LTBP4; nothing to review.

### 2026-12-25, later: reconciliation with the dismech pathograph

The paired session's pathograph agrees with this review on the gene node
(adaptor activity absent at the microfibril, elastic fiber assembly decreased,
TGF-beta as an alternative hypothesis with no direction asserted). It accepted
my corrections on domain naming (the propeptide-binding 8-Cys is UniProt TB 3,
the hybrid domain is TB 1), on not using the obsolete GO:0035583, on drawing
failed alveolar septation with a TGF-beta2-dependent input, and on keeping the
receptor-degradation report as unreplicated.

It raised two points against this review, both checked in the full text of
PMID:22829427 (now cached) and both taken up:

- Fibulin-5 was normal in patient fibroblasts lacking LTBP4.
  [source: PMID:22829427 "Fibroblasts from patient E.II-1 showed normal localization of fibulin-5 to fibrillin-1 microfibrils (Supp. Figure S3), and fibulin-5 staining was normal in the other patients as well (data not shown)."] This
  stands against the knockdown result of PMID:23382201 and is now stated on the
  adaptor row and as a finding. Tropoelastin deposition was not examined in
  those cultures, and fibulin-5 binds fibrillin-1 directly [source: PMID:19349279 "fibulin-2, fibulin-4, and fibulin-5 bind to residues contained within EGF3/Hyb1"], so the adaptor claim is kept.
- The disease is worse in the viscera than fibulin-5 deficiency.
  [source: PMID:22829427 "diverticula are more severe and prevalent in LTBP4 deficient patients, where they are found both in the gastrointestinal and genitourinary tract and may progress to organ rupture"] Added as a knowledge gap: what
  LTBP4 does beyond delivering fibulin-5.
