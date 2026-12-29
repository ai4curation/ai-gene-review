# PRNP (human, P04156) curation notes

Deep research providers were unavailable in this environment (`just deep-research-falcon human PRNP
--fallback perplexity-lite` failed: "Provider 'perplexity' not available"). Research below is from
the cached publications, the UniProt record and the cached Reactome entry.

## Localization
- GPI-anchored to the outer leaflet of the plasma membrane: UniProt `SUBCELLULAR LOCATION: Cell
  membrane; Lipid-anchor, GPI-anchor {ECO:0000269|PubMed:19936054}`; Golgi by similarity to mouse.
- [PMID:18419754 "The cellular prion protein (PrP(c)) is a glycosyl-phosphatidylinositol
  (GPI)-anchored protein trafficking in the secretory and endocytic pathway and localized mainly at
  the plasma membrane."] — ER/Golgi are biosynthetic transit compartments.
- Raft residence and copper-driven exit: [PMID:16254249 "Copper caused PrP(C) to move laterally out
  of detergent-insoluble lipid rafts into detergent-soluble regions of the plasma membrane."]
- Cytosol annotations trace to mislocalized PrP quality control: [Reactome:R-HSA-9617595
  "inappropriately localized proteins such as cytosolic PRNP (PrP) (Leznicki and High 2012), which is
  normally located in the plasma membrane"]. Reviewed as over-annotation, as are lamin binding and
  generic cytoplasm.
- Conclusion for the benchmark: cell-surface accessible, entire mature chain extracellular.

## Core biochemistry
- Octarepeat Cu(2+) binding, atomic structure: [PMID:11900542 "The crystal structure of HGGGW in a
  complex with Cu2+ reveals equatorial coordination by the histidine imidazole, two deprotonated
  glycine amides, and a glycine carbonyl"].
- Amyloid-beta oligomer receptor: [PMID:19242475 "Here we identify the cellular prion protein
  (PrP(C)) as an amyloid-beta-oligomer receptor by expression cloning."]; Fyn coupling
  [PMID:22820466 "Aβ-PrP(C) interaction leads to Fyn kinase activation"]; co-receptors mGluR5
  [PMID:24012003 "PrP(C) and mGluR5 interact physically"] and LRP1 [PMID:23386614 "The cell surface
  binding, internalization, and downstream toxicity of Aβ oligomers was dependent on the
  transmembrane low density lipoprotein receptor-related protein-1 (LRP1)."].
- Phase separation / condensate scaffold: [PMID:30401430 "Here, we show that PrPC separates as a
  liquid phase"].
- BACE1 inhibition: [PMID:23386614 "PrPC lowered Aβ production through the inhibition of BACE1"].

## Review decisions
- Generic `GO:0005515 protein binding` rows removed per the project protein-binding policy.
- Large block of Ensembl-Compara IEA / ISS rows describing rodent knockout phenotypes (cytokine
  production, vascular smooth muscle, placenta, mitochondrion organization, ferroptosis, TRAIL) were
  marked over-annotated: these are indirect organismal phenotypes, not steps PrP(C) executes.
- `GO:0038023 signaling receptor activity` marked over-annotated: a GPI-anchored protein requires
  transmembrane co-receptors to signal; the informative activity is amyloid-beta binding.
- `GO:0016020 membrane` and `GO:0019898 extrinsic component of membrane` modified to
  `GO:0009897 external side of plasma membrane`; `GO:0046872 metal ion binding` modified to
  `GO:0005507 copper ion binding`.
- `GO:1903136 cuprous ion binding` left UNDECIDED: the cited study used Cu(2+).

## 2026-11-18 ORGANELLES Golgi batch 3 (Golgi apparatus rows)

- Both GO:0005794 rows (IEA GO_REF:0000120 and ISS GO_REF:0000024, both by similarity to mouse P04925) stay KEEP_AS_NON_CORE; the summary and reason (previously "transit") were rewritten.
- Donor trace: mouse P04925's Golgi item is ECO:0000269 from PMID:11756421, which is also the only mouse Golgi annotation in QuickGO (MGI IDA; queried 2026-11-18). That paper is abstract-only (no PMC record per PubMed ID conversion); its abstract describes a GFP-tagged mouse PrP model with wild-type PrP on a secretory pathway to the cell membrane and does not describe the Golgi signal. Alone, that would be the CD247 unreadable-donor case (UNDECIDED).
- Independent line: PMID:14511113 (abstract-only, newly cached) reports immunofluorescence showing copper and zinc redistributing surface PrPC to transferrin-positive early endosomes and to Golgi compartments [PMID:14511113 "both of these metals stimulate redistribution of surface PrPC to a subset of transferrin-containing early endosomes as well as to Golgi compartments"]. A ligand-driven retrograde pool (ADRB2/CD14 pattern), kept on deference to the abstract. Close call; UNDECIDED is the alternative.
- A PubMed title search (prion protein AND Golgi in title) also found PMID:15671025, on a CtmPrP mutant (L9R-3AV) concentrated in neuronal Golgi; a mutant-retention result, not cited.
- No sub-compartment row. The ER row was not touched.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

All 38 substantive negatives were `MARK_AS_OVER_ANNOTATED`, and nearly all were marked with one of a
small set of phrases: *"indirect knockout phenotype"*, *"PrP(C) is not a component of X signalling
machinery"*, *"not a cascade component"*, *"not an effector"*.

**That test belongs to molecular function, not to `involved_in`.** A regulator is involved in the
processes its activity gates, and an `IMP` is precisely how such a role is established — so marking a
row down *for resting on a loss-of-function phenotype* rejects the evidence code that establishes
process involvement. I checked all 36 projected rows: **every one has an experimental rodent donor**
(IMP, IPI, IDA, IGI or IEP), and the two without are `TAS` rows where no donor is expected.

The caveat behind the marks is nonetheless real, and `KEEP_AS_NON_CORE` states it exactly: **Prnp-null
mice are viable and overtly normal**, so no knockdown phenotype in this set can be a core function.
Non-core is the finding; over-annotated is not. What distinguishes the rows that keep their marks is
not indirectness but the *kind* of evidence, so each donor was read against its term.

### Raised (23 rows): mechanism, not incidental correlation

- **The T-cell block (12 rows) — [PMID:20145049].** Not a single incidental observation: *"Our results
  were confirmed by blocking cellular prion protein with monovalent antibodies and by using cellular
  prion protein-deficient and -transgenic mice"* — siRNA, blocking antibody, null allele and transgenic
  rescue all agreeing. The readouts map one-for-one: *"Disruption of cellular prion protein signalling
  augmented antigen-specific activation and proliferation, and enhanced T cell receptor signalling,
  resulting in zeta-chain-associated protein-70 phosphorylation and nuclear factor of activated T
  cells/activator protein 1 transcriptional activity"*, and the cytokine half, *"promoted T cell
  differentiation towards pro-inflammatory phenotypes"*. Losing PrP(C) raises each, so PrP(C)
  negatively regulates them and the negative-regulation terms carry the right sign.
- **The spiral-artery block (5 rows) — [PMID:37819170].** Localisation, loss of function, a death
  readout and a named complex: PRNP peaks in the rat metrial gland the day trophoblast invasion peaks,
  *"PRNP is expressed in VSMCs that drift away from the arterial wall"*, *"RNA interference of Prnp
  functionally restricted migration and invasion of rat VSMCs"*, knockdown drove ~9% of VSMCs into
  extrinsic apoptosis, and PRNP sat in a ternary complex with FAK and PDGFR-β.
- **The ER-stress block (3 rows) — [PMID:39745013].** *"That PRNP negatively regulates VSMC
  proliferation, has been demonstrated using immunoblot assays, BrdU incorporation assay and Ki-67
  immunofluorescence staining"*, and *"downregulation of Prnp leads to excess intracellular ROS
  accumulation, subsequently leading to splicing of Xbp1 mRNA and triggering unfolded protein response
  (UPR) within the cell"*. The existing reason — PrP misfolding provokes ER stress but PrP(C) is not a
  UPR component — is true and beside the point: remove PrP(C) and the UPR fires, with no misfolded PrP
  anywhere in the experiment.
- **`transmembrane transporter binding` (#120).** Called *"generic and weakly supported"*; the paper is
  neither. [PMID:16750514] found PrP(C)–TREK-1 by two-hybrid, confirmed it by co-IP and confocal
  imaging, mapped it to both C-termini by deletion analysis, and showed that *"in the cerebellar cortex,
  the endogenous PrP(C) and TREK-1 proteins exhibited co-localization signals in correspondence of the
  Purkinje cells"*. **Topology is no obstacle here**, unlike the lamin and chaperone rows: TREK-1 is a
  plasma-membrane channel, so an outer-leaflet GPI-anchored protein can reach its extracellular face.
- **`response to cadmium ion` (#131).** Called a *"weak, indirect association"*; [PMID:16148034] shows it
  directly — *"Also cadmium, but not zinc or manganese, upregulated Prnp promoter activity in PC12
  clones"*, with two negative controls. (Mismatch noted but not acted on: promoter activity is `IEP`
  evidence, and the rat row carries `IDA`.)
- **`ERK1 and ERK2 cascade` (#146).** Attributed to crosslinking; the donor [PMID:37368488] is
  mechanistic, narrowing the LRP1 recognition motif to residues 98–111, where *"A synthetic peptide (P3)
  corresponding to this region replicated the cell-signaling and biological activities of full-length
  shed PrPC"*. Kept non-core for a reason worth recording: the active species is **shed** PrP(C) acting
  in trans as an LRP1 ligand, not the GPI-anchored form the core functions describe.

### The sign was backwards on one row

**`GO:0051402 neuron apoptotic process` (#141) → `MODIFY` → `GO:0043524 negative regulation of neuron
apoptotic process`.** The donor's full title is *"Neurotoxicity of oligomers of phosphorylated Tau
protein carrying tauopathy-associated mutation **is inhibited by** prion protein"* [PMID:34246750], and
it reports that *"N1, the soluble N-terminal fragment of prion protein (PrP), protects neurons from the
oligomers-induced cytotoxicity"*. An `involved_in` row on the bare apoptotic process says PrP takes part
in killing neurons; the experiment says it prevents it. `GO:0043524` is the exact counterpart of
`GO:0043525` positive regulation of neuron apoptotic process, which this review **already retains** from
a different study — both directions are real for this gene, which is why naming the direction matters.
Recorded as a `WRONG_TERM` / `REPOINT` query, `PROBABLE` because the cached entry has no full text.

### The marks that stand, and why (13 rows)

Three distinct grounds, none of them "indirect":

1. **Topology.** PrP(C) is GPI-anchored on the outer leaflet and lumenal; it never faces the cytosol or
   nucleoplasm except as a mislocalised species. `lamin binding` (#49) — lamins line the nucleoplasmic
   face of the inner nuclear membrane, and the donor's own title places PrP in the nucleus, so the row
   belongs to a species the core functions do not describe. `protein-folding chaperone binding` (#139) —
   Rdj2 is cytosolic and the association was recombinant, *"direct and concentration-dependent"*, with
   the paper framing PrP as the **client** of the folding machinery. `cytoplasm` (#52) and `cytosol`
   (#57) — mislocalised or retrotranslocated PrP, and the Reactome event behind #57 is its quality
   control. `signaling receptor activity` (#102, #103) — a protein with no transmembrane segment cannot
   transduce alone; it needs mGluR5 or LRP1, and the binding half is already core at `GO:0001540`.
2. **Direction of perturbation.** The four rows from [PMID:38078417] are *"Prion Protein Overexpression
   in Adipose-Derived Mesenchymal Stem Cells (ADMSCs)"* transplanted into rodent kidney. Overexpression
   in a transplanted cell shows what **excess** PrP can do, not what the endogenous protein does.
3. **Marker versus participant.** `ferroptosis` (#154) rests on a proteomics abundance change — *"The
   ACSL3 (Q63151) and Prnp (P13852) proteins were upregulated in the NMDA-damaged retina and connected
   with ferroptosis"* — i.e. pathway assignment by enrichment. That supports a response-to term at most.
   `negative regulation of transcription by RNA polymerase II` (#0, #1) restates the T-cell study's
   NFAT/AP-1 readout at a level that names an apparatus PrP never touches, and the informative version of
   the same observation, `GO:0070885`, is retained. Not `TOO_GENERAL`: `GO:0070885` is not an ancestor,
   so these are two framings of one result and only one is useful.

### One removal

**`GO:0043008 ATP-dependent protein binding` (#116) → `REMOVE`.** Its donor's only mention of ATP is
about the *other* proteins tested: *"Other J proteins such as CSPalpha and auxilin did not associate with
PrP(C) in the absence of ATP, demonstrating the specificity of the PrP(C)/J protein interaction"* — a
specificity control, not a statement that PrP(C)'s own binding needs ATP, which the same paper describes
as *"direct and concentration-dependent"*. The term is also impossible on its face: there is no ATP in
the compartments PrP(C) occupies and it has no nucleotide-binding domain. A term produced by misparsing
one clause, for an activity the protein cannot have, is not a true-but-peripheral claim. Recorded as a
`WRONG_TERM` / `DELETE_ROW` defect pointing at `GO:0051087`, which the same paper does support.

### Outcome

23 `KEEP_AS_NON_CORE`, 13 `MARK_AS_OVER_ANNOTATED`, 1 `REMOVE`, 1 `MODIFY`; 11 new references, 2 source
defects, 223 quotes verifying, `just validate` unchanged at ✓ Valid with 2 warnings.
