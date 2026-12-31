# PTPN1 review notes

Deep-research providers were unavailable in this checkout: the configured client
reported only `claude_code` as available, while the requested `falcon` and
`perplexity` providers were absent. This file records the manual synthesis used
for the PTPN1 review.

## Core function

- PTPN1/PTP1B is an ER-tail-anchored non-receptor protein tyrosine phosphatase.
  UniProt describes the protein as mediating dephosphorylation of EIF2AK3/PERK,
  regulating EFNA5-EPHA3 and MET signaling, and localizing to the cytoplasmic
  side of the ER membrane.
- Frangioni et al. 1992 established the topology of PTP1B: it is tightly
  associated with microsomal membranes and its phosphatase domain faces the
  cytoplasm [PMID:1739967, "phosphatase domain oriented towards the
  cytoplasm"]. This supports `GO:0098554 cytoplasmic side of endoplasmic
  reticulum membrane` and the ER/ER-membrane rows.
- Salmeen et al. 2000 and Wu et al. 2011 support PTP1B as a negative regulator
  of insulin receptor signaling: PTP1B dephosphorylates the insulin receptor
  kinase activation segment [PMID:11163213, "dephosphorylating the
  phosphotyrosine residues of the insulin receptor kinase"], and Nck helps
  recruit the mammalian Nck/PTP1B complex to the insulin receptor for signal
  attenuation [PMID:21707536, "attenuates insulin signalling by recruiting
  PTP61F/PTP1B to its substrate, the IR"].
- PTP1B contacts and dephosphorylates activated receptor tyrosine kinases as
  they pass ER-endosome or peripheral ER contacts. Wimmer-Kleikamp et al. 2011
  show that PTP1B governs EphA3 phosphorylation, direct EphA3/PTP1B contacts
  occur before ligand-stimulated receptor internalization and on endosomes, and
  PTP1B slows ephrin-induced EphA3 trafficking.
- Sangwan et al. 2008 and Reactome R-HSA-6807027 support dephosphorylation of
  MET by PTPN1/PTP1B and PTPN2/TCPTP. Reactome R-HSA-8849435 supports
  PTPN1-dependent dephosphorylation and inactivation of PTK6, and Reactome
  R-HSA-997311 records PTP1B interaction with and dephosphorylation of TYK2 in
  interferon signaling.
- Fuentes et al. 2012 show that PTP1B activity is needed for RTK trafficking
  along the endocytic pathway: loss of PTP1B delayed Met and EGFR degradation,
  blocked efficient traffic to early endosomes and perinuclear compartments, and
  identified NSF as a PTP1B substrate needed for receptor trafficking.
- Krishnan et al. 2011 show that ER-stress-induced H2S sulfhydrates the PTP1B
  catalytic cysteine and inhibits its ability to dephosphorylate PERK; the same
  paper establishes a direct enzyme-substrate interaction between PTP1B and
  pTyr619-PERK.
- Gu et al. 2004 show that mouse Ptpn1 is required for full IRE1-arm signaling
  after ER stress, including XBP1 splicing, JNK activation and EDEM induction
  [PMID:15465829, "The absence of PTP-1B caused impaired ER stress-induced
  IRE1 signaling"].

## Propagation and non-core rows

- PANTHER PTHR46047 has only three reviewed subfamilies: PTPN2/TC-PTP in SF1,
  PTPN1/PTP1B in SF2, and Drosophila Ptp61F in SF3. The PAINT root IBDs for
  non-membrane-spanning protein tyrosine phosphatase activity, protein kinase
  binding, cytoplasm and ERK regulation are biologically sound for both human
  paralogs. The PTPN1 branch separately has ER, early-endosome and negative
  PERK UPR IBDs.
- The PAINT IRD at PTN002917511 cleanly prevents the root nucleus IBD from
  propagating into the PTPN1-specific clade; PTPN1 is ER anchored and lacks the
  TC45-like nuclear isoform that characterizes PTPN2. The same PTN002917511 IRD
  for the broad JAK-STAT term is harder to read because human PTPN1 has
  receptor-specific TYK2/JAK2 curation in Reactome; this review leaves it as an
  unresolved PAINT loss rather than proposing a PAINT edit.
- The Ensembl/orthology tail on PTPN1 contains many rat or mouse phenotype and
  stimulus terms, including blood-pressure, heart-rate, cardiac-apoptosis,
  neuron-projection, VEGF, proteolysis, nutrient, insulin-stimulus, FGF,
  hypoxia, nitric-oxide, PI3K/AKT, angiotensin, smooth-muscle migration,
  nerve-growth-factor, postsynaptic and endothelial-apoptosis rows. These are
  downstream outcomes of mouse or rat physiology, not direct human PTPN1
  substrate dephosphorylation events.
- The mitochondrial matrix, mitochondrial crista and endosome lumen projections
  conflict with the established ER-membrane topology of full-length PTPN1. PTP1B
  reaches receptors on the cytoplasmic face of ER, plasma and endosomal
  membranes; it is not a soluble matrix, crista or luminal endosomal protein.
- High-throughput `RNA binding` and generic `protein-containing complex` rows
  record screen hits or proximity data but do not identify an RNA-binding or
  complex-membership function for PTPN1; the `cadherin binding` row is supported
  by direct N-cadherin binding evidence from Rhee et al. 2001 [PMID:11106648,
  "PTP1B interacts directly with the cytoplasmic domain of N-cadherin"].
- `GO:0005515 protein binding` is an uninformative umbrella term for the many
  PTPN1 substrate-trap and interactome rows. Those interactions are useful
  evidence for specific receptor, kinase and ephrin-receptor rows, but the bare
  protein-binding term itself should be removed by policy.
- PMID:18074158 argues against zinc as a cofactor: it states that PTP1B is not
  classified as a zinc enzyme and is instead strongly inhibited by Zn(II), so the
  zinc-binding row overstates inhibitory metal binding as a molecular function.

## 2026-12-31 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

35 substantive negatives (32 `MARK_AS_OVER_ANNOTATED`, 3 `REMOVE`); the other 98 `REMOVE`s are bare `GO:0005515`.
Outcome: **29 raised to `KEEP_AS_NON_CORE`, 3 marks and 3 removals upheld** — the latter six on better grounds than
the reasons originally gave.

### The "Ensembl phenotype tail" formula, and what the donors actually are

Roughly twenty negatives carried one of two interchangeable sentences:

> *"This Ensembl orthology transfer is a downstream mouse or rat phenotype/stimulus term. It does not identify a
> **direct substrate-dephosphorylation event** for human PTPN1 and is therefore too distal for this review."*
> *"The row is part of the **Ensembl mouse/rat phenotype tail**."*

Three errors. `GO_REF:0000107` **is** Ensembl Compara projection, so faulting a row for being one rejects the
evidence type rather than the claim. Asking an `involved_in` row to "identify a direct substrate-dephosphorylation
event" applies the molecular-function test to a process annotation — a regulatory phosphatase is involved in the
processes its substrates run, which is how GO annotates every kinase and phosphatase. And "too distal for a **core**
process annotation" is, in its own words, the definition of `KEEP_AS_NON_CORE`.

**23 of 35 negatives have an experimental rodent donor, and the "phenotype tail" is nothing of the kind** — it is a
run of rat siRNA, knockout and inhibitor studies of this enzyme, most with PTP-1B in the title and several with it
as the paper's stated mechanism:

| rows | donor |
|---|---|
| blood pressure, heart rate | *"Protein phosphatase 1b in the solitary tract nucleus is necessary for normal baroreflex function"* |
| synapse ×3 | *"Protein tyrosine phosphatase PTP1B is involved in hippocampal synapse formation and learning"* |
| cardiac hypertrophy, proteolysis, hypoxia | *"Small interference RNA against PTP-1B reduces hypoxia/reoxygenation induced apoptosis of rat cardiomyocytes"* |
| cell-substrate adhesion, VSMC migration | *"Role of PTP-1B in aortic smooth muscle cell motility and tyrosine phosphorylation of focal adhesion proteins"* |
| response to nitric oxide | *"NO attenuates insulin signaling and motility ... via protein tyrosine phosphatase 1B-mediated mechanism"* |
| neuron projection | *"identification of protein tyrosine phosphatase 1B as a key regulator of NGF receptor"* signalling |
| angiotensin ×2, endothelial apoptosis | *"Angiotensin II induces apoptosis of cardiac microvascular endothelial cells via regulating PTP1B/PI3K/Akt pathway"* |

### The nine cytosol rows: the review's own accepted row answers the objection

Nine identical Reactome TAS rows were marked with: *"full-length PTP1B is an ER-tail-anchored peripheral membrane
protein. The catalytic site is cytoplasm-facing, yet a soluble cytosol location overstates the actual topology."*
The topology is right — and it is **the reason the rows are not over-annotations.** The catalytic domain projects
into the cytosol where its phosphotyrosine substrates are, calpain cleavage releases a soluble cytosolic form, and
this review already accepts `GO:0098554 cytoplasmic side of endoplasmic reticulum membrane` on an IDA row. A
Reactome TAS assigns the compartment the reaction chemistry occurs in, which for a cytosolic substrate is the
cytosol. `TOO_GENERAL` does not apply: checked against the ontology with endosome terms as controls, **`GO:0098554`
is not a descendant of `GO:0005829`**, so nothing asserted here entails the row. All nine → `KEEP_AS_NON_CORE`.

### The six that stand

- **`mitochondrial matrix` + `mitochondrial crista` (REMOVE).** The original reason argued only from human
  topology, which would also have to call the rat IDA wrong. Read carefully, the donor's abstract claims **tissue**
  specificity, not a sub-compartment: *"An immunodetection study ... in isolated mitochondria from different rat
  tissues (brain, muscle, heart, liver, and kidney) revealed their exclusive localization in **the brain**."*
  Immunodetection on a crude organelle prep resolves neither the matrix nor a crista, both inside the inner
  membrane; `projects/ORGANELLES.md` is explicit that such a fraction cannot separate mitochondrion from
  mitochondria-associated ER membrane, and PTP1B is the textbook resident of that membrane. A tail-anchored protein
  cannot put its catalytic domain in the matrix in any case. Full text could not be retrieved (Europe PMC served
  only abstract-level text for PMC3259839), so the source defect is `PROBABLE`/`CHECK` with a full-text request.
- **`endosome lumen` (REMOVE) — and a likely account of how the term was chosen.** The lumen is the wrong side:
  PTP1B dephosphorylates VEGFR2 at **Y1175, a cytoplasmic-tail residue**. Then the telling detail — in that paper
  "lumen" occurs **eight times and not once beside an endosome**; every occurrence is the 3-D endothelial tube
  assay (*"EC lumen and tube areas were quantitated ... by tracing total lumen area in each field"*). The
  annotation looks to have taken a lumen-*formation* phenotype for a lumenal location. Repoint, not delete: the
  same paper's real finding is kept on the two **sorting endosome** rows, which this review raises.
- **`zinc ion binding` (MARK) — the one reason that quotes its source accurately.** *"Protein tyrosine phosphatase
  1B (PTP 1B), on the other hand, is **not classified as a zinc enzyme** but is strongly **inhibited** by Zn(II),
  with log K = 7.8 ± 0.1."* The affinity is real and tight, so the row is not false; what was measured is
  inhibition of a catalytic-cysteine phosphatase, which `enables GO:0008270` reads as an evolved function.
- **`RNA binding` (MARK)** — one proteome-wide mRNA-interactome atlas, no follow-up, for a tyrosine phosphatase.
- **`protein-containing complex` (MARK)** — the root of the complex branch, from *"ZMPSTE24 defends against
  influenza and other pathogenic viruses"*, whose ~14,500 cached words contain **zero** occurrences of PTP1B,
  PTPN1, PTP-1B or even "phosphatase". Recorded as a `SUSPECTED`/`CHECK` query, not a finding: a large interactome
  supplement could carry the accession, which is the likeliest route by which the row arose.

### Outcome

29 → `KEEP_AS_NON_CORE`; 3 `MARK_AS_OVER_ANNOTATED`, 3 `REMOVE`; 14 new references, 3 source defects, 1 full-text
request, 267 quotes verifying, `just validate` ✓ 2 warnings (unchanged from baseline).
