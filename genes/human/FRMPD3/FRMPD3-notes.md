# FRMPD3 (human, UniProtKB:Q5JV73) — curation notes

Started 2026-12-30 from litscan gene-gap handoff issue 7277 (PMID:43097235).

**No provider deep-research file.** `just deep-research human FRMPD3 --provider perplexity`
and `just deep-research-claude-code human FRMPD3` both failed in this environment
(`ERROR - Provider 'perplexity' not available. Available: claude_code`, then
`claude_code: ... Not logged in`). Per CLAUDE.md the research is recorded here instead; no
`-deep-research-*.md` file was hand-written.

## 1. What the entry is

- 1777 aa, X-linked (Xp11.22; `DR   Proteomes; UP000005640; Chromosome X.`), reviewed,
  protein existence level 1. Synonym KIAA1817.
- Domain architecture, from the cached record: a single N-terminal PDZ domain (`/note="PDZ"`)
  [source: file:human/FRMPD3/FRMPD3-uniprot.txt "FT   DOMAIN          21..98"]
  followed by a FERM domain (`/note="FERM"`)
  [source: file:human/FRMPD3/FRMPD3-uniprot.txt "FT   DOMAIN          147..461"],
  then ~1300 residues of largely disordered/low-complexity sequence (seven MobiDB-lite
  `REGION ... Disordered` blocks, a 27-residue polyglutamine stretch near the C-terminus).
- **No transmembrane segment and no signal peptide** are annotated anywhere in the record
  (no `FT   TRANSMEM` or `FT   SIGNAL` lines at all). The protein is a soluble,
  cytosolically made scaffold. This matters for the Reactome granule-membrane rows below.
- The C-terminus is `...FTHSLKTLIK` — Lys at position 0, so there is **no** canonical
  class I/II PDZ-binding motif at the very C-terminus. This is a real difference from the
  paralog FRMPD4/Preso1, whose C-terminal motif is what binds PSD-95-family PDZ domains
  (see `genes/human/FRMPD4`). FRMPD3 therefore engages partners the other way round, with
  its own PDZ domain reading partners' C-termini.
- Scanning the cached sequence for the Homer/EVH1 ligand consensus finds one canonical
  **PPxxF motif, `PPPGF` at residues 669–673** (my own scan of the `SQ` block in
  `file:human/FRMPD3/FRMPD3-uniprot.txt`; 1777 aa, CRC64 A9B9DE1665AD9E4B). That is
  consistent with the HOMER1 interaction reported in PMID:43097235, and the motif sits in
  the disordered mid-region, not in the PDZ or FERM domain.
- PANTHER PTHR46221:SF1 (`FERM AND PDZ DOMAIN-CONTAINING PROTEIN 3`). The family
  (`interpro/panther/PTHR46221/PTHR46221-entries.csv`) holds FRMPD1, FRMPD3, FRMPD4 and the
  focal-adhesion kinases PTK2/PTK2B, i.e. the FERM-domain lineage. `DR   PAN-GO; Q5JV73;
  0 GO annotations based on evolutionary models.` — PAN-GO has not placed any function on
  this protein, and the GOA file carries no IBA and no IEA row at all.
- Expression: `DR   HPA; ENSG00000147234; Tissue enhanced (brain, ovary, thyroid gland).`
  FRMPD3 is **not** a myeloid protein.
- Mouse ortholog: `Frmpd3`, 1777 aa, X-linked, single-copy (UniProt unreviewed
  A0A3G0YW97_MOUSE, queried 2026-12-30). Same length as human and the only Frmpd3 in the
  mouse proteome, so the two are 1:1 orthologs. All of the functional work below is in
  mouse, which is why the proposed rows are ISS and not IDA/IMP.

## 2. The handoff paper — PMID:43097235 (Su et al. 2026, Mol Neurobiol)

Abstract only; no PMC record (`just fetch-pmid 43097235` → "Cached PMID 43097235 with
abstract only (no PMC record)"). What the abstract states:

- Rare X-linked *FRMPD3* variants in 1073 sporadic males with cerebral palsy; three
  prioritised: p.Arg53Ter, p.His835Gln, p.Gly1340Trp.
  [source: PMID:43097235 "Three rare variants in X-linked FRMPD3, namely, c.157C > T (p.Arg53Ter), c.2505C > A (p.His835Gln), and c.4018G > T (p.Gly1340Trp), were prioritized for functional characterization."]
- [source: PMID:43097235 "Knockdown of Frmpd3 via in utero electroporation altered the cortical distribution of GFP+ cells at E17.5, with reduced localization in the cortical plate, a finding that was also observed in Frmpd3 knockout mice generated using CRISPR/Cas9."]
- [source: PMID:43097235 "Moreover, Frmpd3 knockout mice displayed motor deficits and morphological abnormalities of the corpus callosum. Meanwhile, cultured primary neurons from Frmpd3 knockout mice exhibited reduced dendritic length and altered dendritic complexity."]
- [source: PMID:43097235 "Notably, Frmpd3 interacts with key synaptic proteins (including HOMER1, β-pix, PSD-95, GluN1, and GluN2B), and patient-derived variants H835Q and G1340W showed reduced interaction with PSD-95."]

Notes on reading it:

- p.Arg53Ter falls inside the PDZ domain (21–98); His835 and Gly1340 both fall in the long
  disordered region, outside both folded domains. So the PSD-95 contact that the two
  missense variants weaken is **not** made by the PDZ domain and not by a C-terminal PBM.
  The full text is needed to say what mediates it.
- The migration readout is a single-timepoint distribution of electroporated cells. From
  the abstract alone it cannot be separated from a neurogenesis/differentiation effect, so
  I did not propose a cortical-migration process term; it is logged as a question and a
  knowledge gap instead.
- The dendrite phenotype is measured in cultured neurons from knockout mice, i.e.
  cell-autonomous, and is the one morphogenesis claim the abstract states as a direct
  measurement.

## 3. The other functional paper — PMID:40699624 (Jia et al. 2025, Curr Issues Mol Biol)

Full text in PMC (PMC12025747). Mouse throughout. This paper was **not** among the GOA
references and was not mentioned in the handoff; it is the strongest mechanistic study of
the gene product so far.

- Localisation, by immunofluorescence on mouse brain:
  [source: PMID:40699624 "Immunofluorescence staining of the hippocampal CA1 area revealed that Frmpd3 merged with NeuN (neuronal marker), as shown in Figure 1D, and did not merge with GFAP (astrocyte marker), as shown in Figure 1E. Frmpd3 merged with GAD67 (inhibitory neuron marker) or PSD95 (excitatory postsynaptic membrane marker) (Figure 1F,G)."]
  So the postsynaptic-density call is co-staining with a PSD-95 marker, not a PSD
  biochemical fraction.
- Interactions, by immunoprecipitation from mouse hippocampus (anti-Frmpd3, anti-GluA2,
  anti-GRIP1, anti-GluN2B antibodies; Methods 2.6):
  [source: PMID:40699624 "The results suggested that Frmpd3 interacts with the AMPAR subunit GluA2 (Figure 4A), but not with the NMDAR subunit N2B (Figure 4B) in the hippocampi of PTZ-induced mice."]
  [source: PMID:40699624 "By immunoprecipitation in the hippocampus of PTZ-induced mice, we found that Frmpd3 bound to GRIP and that GRIP bound to GluA2 (Figure 4C,D), further indicating that Frmpd3 may be involved in GluA2 transport by binding to GluA2 and GRIP."]
- Functional consequence of knockdown (AAV9-siRNA into CA1):
  [source: PMID:40699624 "The results indicated that the total GluA2 protein level did not obviously change and that the GluA2 membrane protein level significantly decreased in the Si-Frmpd3 group compared with the Si-ctrl group (Figure 5)."]
  i.e. Frmpd3 is needed for GluA2 surface delivery, not for GluA2 stability.
- Phenotype: knockdown reduced seizure progression, lengthened kindling latency and
  lowered the incidence of fully kindled seizures in the PTZ model; hippocampal Frmpd3
  protein was raised in epileptic mice.

### Two conflicts / defects worth recording

1. **GluN2B.** PMID:43097235 lists GluN2B among the partners; PMID:40699624 explicitly
   reports that Frmpd3 does *not* co-IP GluN2B from mouse hippocampus. Different systems
   (the 2026 paper's assay is not described in the abstract), so this is a genuine
   disagreement rather than one paper being wrong. Recorded as a `finding_review` with
   `finding_status: DISPUTED` on the PMID:43097235 finding. I did **not** propose an
   NMDA-receptor binding term.
2. **A misattributed citation inside PMID:40699624.** Its introduction says
   [source: PMID:40699624 "Hu et al. demonstrated via co-immunoprecipitation that Frmpd3 interacts with the scaffolding protein Homer1 in excitatory synapses in vitro [13]."]
   Its reference 13, read off the PMC reference list, is Hu J.H. et al., "Preso1 dynamically
   regulates group I metabotropic glutamate receptors", *Nat Neurosci* 15:836–844 (2012) —
   a paper about **Preso1 = FRMPD4**, the paralog, not FRMPD3. So that sentence transfers a
   FRMPD4 result onto FRMPD3. Nothing in GOA rests on it, so it is not a `source_defects`
   entry on an annotation; it is recorded in that reference's `reference_review.review_notes`
   so the next reader does not treat it as independent FRMPD3–Homer1 evidence. (The HOMER1
   claim in PMID:43097235 appears to be its own experiment and is separate; the PPxxF motif
   at 669–673 makes it structurally plausible.)

## 4. The existing GOA rows

Only six, from three sources.

### 4a. Two `GO:0005515 protein binding` IPI rows (PMID:36115835, IntAct)

PMID:36115835 is Gogl et al. 2022, "Quantitative fragmentomics allow affinity mapping of
interactomes". The assay is the holdup: the PDZome v2 library of all 266 human PDZ domains
as His6-MBP fusions, against synthetic biotinylated C-terminal peptides.
[source: PMID:36115835 "The PDZome v2 library, consisting of all 266 human PDZ domains as His6-MBP-PDZ constructs, was prepared as previously described"] and
[source: PMID:36115835 "Streptavidin (GE Healthcare, Uppsala, Sweden) resin is saturated with either biotin ... or a biotinylated peptide."]

So the two IntAct rows record that **FRMPD3's isolated PDZ domain binds the C-terminal
peptides of PTEN (P60484) and RPS6KA1/RSK1 (Q15418)** in vitro. The RSK1 peptide used is
named in the paper: [source: PMID:36115835 "Fluorescent peptides f16E6: fluorescein-RTRRETQL; fRSK1: fluorescein-KLPSTTL and fpRSK1: fluorescein-KLPpSTTL"].

This is good evidence that the PDZ domain is folded and ligand-competent, and it is the
only direct biochemical measurement on the **human** protein. It is not evidence that
FRMPD3 and PTEN, or FRMPD3 and RSK1, meet in a cell: a 7–8-mer peptide out of context, in
a screen of every human PDZ domain at once. Per the repo's protein-binding policy the bare
term goes (`REMOVE`); the interaction is not thereby called false, and the informative
function — PDZ-mediated assembly of postsynaptic glutamate-receptor complexes — is carried
by the proposed rows instead.

### 4b. Four Reactome TAS rows (neutrophil degranulation)

`GO:0005886` plasma membrane ×2, `GO:0030667` secretory granule membrane, `GO:0070821`
tertiary granule membrane, from `Reactome:R-HSA-6798743` ("Exocytosis of secretory granule
membrane proteins") and `Reactome:R-HSA-6798747` ("Exocytosis of tertiary granule membrane
proteins"), both under `R-HSA-6798695` Neutrophil degranulation.

Queried the Reactome ContentService for R-HSA-6798747 on 2026-12-30: its only literature
reference is **PMID:23650620** (Rørvig et al. 2013), the proteome profiling of human
neutrophil granule subsets and cell membrane. So all four rows trace to one subcellular
fractionation of neutrophils, and Reactome models the proteins in these events as granule
*membrane* proteins that exocytosis relocates to the plasma membrane:
[source: Reactome:R-HSA-6798747 "Tertiary granules are primarily a reservoir of extracellular matrix degrading enzymes and membrane receptors that are required for neutrophil extravasation and diapedesis (Faurschou & Borregaard 2003)."]

Against that for FRMPD3: no TM segment or signal peptide in the whole 1777 aa, HPA puts
expression in brain/ovary/thyroid rather than myeloid cells, and both functional studies
place it at neuronal postsynapses. A peripheral, low-abundance co-isolate in a granule
fraction is the parsimonious reading. Marked over-annotated, not removed, because the
underlying proteomic identification may well be real and I cannot see Rørvig's tables; what
is not supported is the *membrane protein of a neutrophil granule* claim the Reactome
events assert. This follows the handling of the same rows for COPB1, ATAD3B, ORMDL3 and
RAB24 elsewhere in the corpus (`genes/human/ATAD3B` is the closest precedent).

No IBA rows, so no `just phylo` extract was needed.

## 5. Synthesis

FRMPD3 is a neuronal PDZ/FERM scaffold of the excitatory postsynaptic density. Its PDZ
domain reads partners' C-terminal motifs (demonstrated biochemically for PTEN and RSK1
peptides in human; demonstrated in vivo in mouse for the AMPA-receptor subunit GluA2 and
the multi-PDZ scaffold GRIP1), and it carries a Homer-binding PPxxF motif in its disordered
mid-region. Losing it lowers GluA2 at the neuronal surface without changing total GluA2,
which is a trafficking/retention role, and raises or lowers seizure susceptibility
accordingly. Loss also shortens dendrites and perturbs cortical lamination, and human
loss-of-function and missense variants segregate with cerebral palsy. GO currently says
none of this: the aspect-level picture is one in vitro peptide screen plus a neutrophil
proteomics artefact.

Proposed, all ISS from the 1:1 mouse ortholog:

| term | aspect | basis |
| --- | --- | --- |
| GO:0014069 postsynaptic density | CC | Frmpd3/PSD-95 co-staining in mouse CA1 (PMID:40699624) |
| GO:0035255 ionotropic glutamate receptor binding | MF | Frmpd3–GluA2 co-IP from mouse hippocampus (PMID:40699624) |
| GO:0099645 neurotransmitter receptor localization to postsynaptic specialization membrane | BP | surface GluA2 falls on knockdown, total GluA2 unchanged (PMID:40699624) |
| GO:0048813 dendrite morphogenesis | BP | reduced dendritic length/complexity in cultured knockout neurons (PMID:43097235) |

Comparator check (QuickGO by term id, 2026-12-30, human, exact usage — each query returned
a non-zero count, so the cohort is annotatable and an absence would mean something):
GO:0035255 has 55 human annotations including SHANK3, SHISA7 and CACNG8, i.e. scaffolds
and auxiliary subunits in the same role as FRMPD3; GO:0099645 has 26, which are the same
kind of entity again (DLG4, DLG1, DLG2, CACNG2, CACNG3, CACNG7, CNIH3, LHFPL4, GPHN, RAPSN,
NETO1, NETO2); GO:0014069 has 785; GO:0048813 has 27. None of the four is a convention
FRMPD3 would be breaking.

The BP term was first drafted as the regulation parent GO:0098696 and corrected to the
non-regulation sibling GO:0099645 on review. The comparator split is what decides it:
GO:0098696's 28 human annotations are extrinsic regulators — ADAM10 (sheddase), GPC4/GPC6
(secreted proteoglycans), HRAS/RAP1A/MAP2K1 (signalling), IQSEC2 (a GEF) — which act on
receptor localisation from outside the complex, whereas FRMPD3 binds GluA2 and GRIP1
directly and so does part of the localisation itself. GO:0099645 is a leaf with no signed
children, so the known positive direction costs no specificity. The partner GRIP1 carries
the cognate transport term GO:0098887 (IBA), which is the same reading of the pathway.

Deliberately **not** proposed:

- Any NMDA-receptor binding term — the two papers disagree (§3).
- A cortical neuron migration term — single-timepoint electroporation readout, abstract
  only, cannot be separated from a differentiation effect. Logged as a question, a
  knowledge gap and a suggested experiment.
- An adaptor/scaffold activity term (GO:0030674, GO:0140378) — co-IP shows Frmpd3 is in a
  complex with GluA2 and with GRIP1, not that Frmpd3 bridges them. Bridging needs the
  GRIP1–GluA2 association tested with and without Frmpd3.
- Anything about PTEN or RSK1 beyond the removals (§4a).
