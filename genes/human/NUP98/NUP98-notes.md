# NUP98 (human, P52948) review notes

**Provenance note:** Provider deep research for NUP98 failed (Falcon returned HTTP 402
Payment Required; Perplexity not configured). No `NUP98-deep-research-<provider>.md`
file exists. The synthesis below replaces it and was written by the reviewing agent
from the UniProt record (`NUP98-uniprot.txt`) and the cached publications in
`publications/`. All quotes are verbatim from those sources.

## Gene product and processing

- NUP98 encodes a precursor that is autoproteolytically cleaved. Isoforms 1/2 (the
  ~186-kDa Nup98-Nup96 precursor) yield two distinct nucleoporins, Nup98 (N-terminal,
  FG/GLFG-repeat containing) and Nup96 (C-terminal, a scaffold nucleoporin of the
  Nup107-160 "Y" complex); isoforms 3/4 (Nup98-specific) yield Nup98 only.
  [PMID:10087256 "Proteolytic cleavage of the precursor yields two nucleoporins: Nup98, a previously characterized GLFG-repeat containing nucleoporin, and Nup96."]
  [PMID:12191480 "Both forms are processed into two peptides through autoproteolysis mediated by the C-terminal domain of hNup98."]
- GO annotations to P52948 therefore mix two biologically distinct proteins. Annotations
  concerning the Nup107-160 complex, the NPC outer ring, kinetochores in mitosis, and
  NPC scaffold assembly reflect Nup96; those concerning FG repeats, the permeability
  barrier, Rae1, mRNA export, intranuclear GLFG bodies, DHX9 and transcription reflect
  Nup98. No GOA rows in the current file carry an isoform identifier.

## Nup98: FG-repeat permeability barrier and transport

- Nup98 is a GLFG/FG-repeat nucleoporin; its repeat domain provides docking sites for
  transport receptor-cargo complexes. [PMID:7736573 "Nup98 functions as one of several docking site nucleoporins in a cytosolic docking activity-mediated binding of a model transport substrate."]
- The intrinsically disordered Nup98 FG domain is the dominant component of the NPC
  selective permeability barrier (Xenopus), and Nup98 FG domains from diverse species,
  including human, phase-separate into particles with NPC-like permselectivity.
  [PMID:25562883 "The NPC barrier in Xenopus relies primarily on the intrinsically disordered FG domain of Nup98."]
  [PMID:25562883 "All Nup98 FG phases rejected inert macromolecules and yet allowed far larger NTR cargo complexes to rapidly enter."]
- UniProt: [file:human/NUP98/NUP98-uniprot.txt "NUP98 and NUP96 are involved in the bidirectional transport across the NPC"];
  [file:human/NUP98/NUP98-uniprot.txt "The FG repeat domains in Nup98 have a direct role in the transport."]
- mRNA export: Nup98 binds Rae1 via its GLEBS motif; the Rae1-Nup98 complex binds ssRNA.
  [PMID:20498086 "Rae1 and Nup98 are evolutionarily conserved mRNA export factors"]
  [PMID:20498086 "we demonstrate that the complex possesses single-stranded RNA-binding capability"]
  [PMID:28221134 "Nup98 binds to the mRNA export factors Rae1 and NXF1 (TAP) and it has been shown to mediate mRNA export"]
- Protein import/export: [PMID:28221134 "Nup98 also participates in nuclear import and export of proteins though its interaction with importin-β family members"].
  SARS-CoV-2 ORF6 binds Nup98-Rae1 and blocks STAT1/2 import, rescued by Nup98
  overexpression [PMID:33097660 "strongly suggesting that Orf6 specifically targets Nup98 to block STAT nuclear import"].
  ORF6 also traps host mRNA in the nucleus [PMID:33849972 "ORF6's nuclear entrapment of host mRNA is associated with its ability to copurify with the mRNA export factors, Rae1 and Nup98."];
  VSV M protein targets Nup98 to block mRNA export (PMID:11106761).

## Localization

- Nup98 is concentrated on the nucleoplasmic side of the NPC (nuclear basket region) and
  in the NPC core, with a mobile intranuclear pool that accumulates in GLFG bodies.
  [PMID:7736573 "Immunoelectron microscopy showed Nup98 to be asymmetrically located at the nucleoplasmic side of the NPC."]
  [PMID:11839768 "The nuclear basket proteins Nup98 and Nup153 and the cytoplasmic fibril protein Nup358 also were localized at the NE and in intranuclear foci"]
  [PMID:15229283 "Immunogold-labeling for Nup98 also results in preferential labeling of NPC core regions"]
  [PMID:28221134 "Immunofluorescence analysis revealed that Nup98 is visible throughout the nucleoplasm, but can accumulate at intranuclear structures termed GLFG bodies"]
- Nup98 dissociates from NPCs early in prophase and re-assembles in anaphase/telophase
  (PMID:12802065).

## Nup96: scaffold nucleoporin

- Nup96 is a stable member of the Nup107-160 complex (NPC outer rings), essential for NPC
  assembly, and with the complex localizes to kinetochores in mitosis.
  [PMID:15229283 "We show that Nup96 and Nup107 are core elements of the NPC proper that are essential for NPC assembly and docking of Nup153 and Tpr to the NPC."]
  [PMID:15146057 "indicating that most, if not all, Nup96 is stably associated with the Nup107-160 complex during the entire cell cycle"]
  [PMID:15146057 "a specific labeling of Nup96 at kinetochores was already observed during prophase, when Nup96 is mainly localized at the nuclear envelope"]

## Off-pore gene regulation (Nup98)

- Intranuclear Nup98 binds chromatin/transcripts and acts as a cofactor of the helicase
  DHX9, stimulating its ATPase activity and supporting DHX9-dependent transcription and
  splicing. [PMID:28221134 "Importantly, binding of Nup98 stimulates the ATPase activity of DHX9, and a transcriptional reporter assay suggests Nup98 supports DHX9-stimulated transcription."]
  [PMID:28221134 "Nup98 and DHX9 bind interdependently to similar gene loci and their transcripts"]
- NUP98 N-terminal (FG-repeat) fusions to many partners (HOXA9, NSD1, KDM5A, PHF23 etc.)
  are recurrent drivers of AML and other leukemias (UniProt DISEASE notes).

## Disease context (not in description)

- Alzheimer disease: in tangle-bearing neurons Nup98 is reported to mislocalize to the
  cytoplasm with tau, associated with nucleocytoplasmic transport failure (Eftekharzadeh
  et al. 2018, Neuron; not cached here, not cited in the review). This is a pathological
  state; normal Nup98 function is at the NPC and in the nucleoplasm. The core functions
  in the review (FG-repeat permeability barrier, structural constituent of nuclear pore,
  nucleocytoplasmic transport, mRNA export) are the normal functions that such a disease
  node would depend on.

## Curation decisions summary

- Generic `protein binding` IPIs (Rae1, Nup107-160 members, viral ORF6, VSV M,
  interactome screens): REMOVE, except the DHX9 IPI (PMID:28221134), MODIFIED to
  ATPase activator activity (GO:0001671), which the paper directly supports.
- Reactome `cytosol` TAS rows: transport-reaction rows marked over-annotated (Nup98 is a
  pore component, not a cytosolic protein); mitosis-related rows (kinetochore, spindle,
  NPC reassembly) kept as non-core because after nuclear envelope breakdown the Nup96-
  containing Nup107-160 complex and dispersed Nup98 are cytoplasmic.
- `protein carrier activity` and `peptide binding` (IEA from rat Nup98): REMOVE — Nup98
  provides binding sites for transport receptors; it does not deliver cargo.
- `nuclear inclusion body` (aggregate foci): MODIFY to `nuclear body` (GLFG bodies).
- NEW: mRNA export from nucleus (GO:0006406); protein autoprocessing (GO:0016540; the
  C-terminal autoproteolytic domain cleaves its own precursor — the autoprocessing case
  explicitly allowed under proteolysis-type process terms).


## Batch I IBA distance curation (2026-12)

- Added existing `NUP98-phylo.yaml` (`PTHR23198`, 7 IBA rows on Eukaryota speciation node `PTN000574450`) to `references` and promoted `NUP98-ai-review.yaml` from `DRAFT` to `COMPLETE`.
- **`GO:0000973` (`post-transcriptional tethering of RNA polymerase II gene DNA at nuclear periphery`, `R2` Tier 5)**: changed `KEEP_AS_NON_CORE` -> `MARK_AS_OVER_ANNOTATED` (`PROPAGATION_BAD`: `COMPARTMENT_OR_COMPLEX_MISMATCH`, `FUNCTIONAL_DIVERGENCE`). Both seeds (`SGD:S000001551` `NUP100` and `SGD:S000003060` `NUP145`) sit inside a 7-leaf Saccharomycetaceae duplication node (`PTN008382699`, 10 steps below `PTN000574450`) outside human `NUP98` (`22%` identity); metazoan Nup98 regulates inducible/DHX9-target chromatin dynamically in the nucleoplasm and intranuclear GLFG bodies (`PMID:28221134`) rather than tethering Pol II gene DNA at the nuclear periphery.
- **`GO:0034398` (`telomere tethering at nuclear periphery`, `R1` Tier 5)**: retained `MARK_AS_OVER_ANNOTATED`, added verbatim `NUP98-phylo.yaml` tree evidence (`SGD:S000003060` 12 steps below `PTN000574450`), and resolved `propagation_review` (`UNRESOLVED` -> `PROPAGATION_BAD`: `LINEAGE_OR_TAXON_MISMATCH`, `FUNCTIONAL_DIVERGENCE`).
- **`GO:0044614` (`nuclear pore cytoplasmic filaments`, `R1` Tier 5 from `SGD:S000004650` `NUP116`)**: retained `KEEP_AS_NON_CORE` (`NO_FAILURE_NON_CORE`) because vertebrate Nup98 docks onto the cytoplasmic-filament NUP88/NUP214 subcomplex (`PMID:30543681`; `NUP98-uniprot.txt` `CC:SUBUNIT`) in addition to its predominant nucleoplasmic/central-channel pools.

## 2026-12-27 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

NUP98 is the most negative review in the human corpus — 60 substantive negative verdicts once the 24
bare `GO:0005515` removals are set aside — but the shape is unusual: **56 of the 60 are the same
term**, `GO:0005829` cytosol, and 55 of those come from Reactome. Unlike the other genes audited in
this pass, every row already carried `supporting_text`, and the verdicts were already right. What
was missing was *why* GOA has 55 cytosol rows on a nucleoporin. That is now established, and no
action changed.

### One compartment stamp, repeated 55 times

Walking Reactome's content service for each of the 55 events gives a single answer. Inside the
`Nuclear Pore Complex (NPC)` complex — whose own compartment is **nuclear envelope** — NUP98 is
modelled as a candidate set with three members: `NUP98-3` and `NUP98-4` in the nuclear envelope, and
**`NUP98-5` (R-HSA-376247) in the cytosol**. GOA's Reactome pipeline emits one component annotation
per leaf entity, so every reaction the whole NPC takes part in produces a cytosol row against
P52948.

`R-HSA-75096` "Docking of the TAP:EJC Complex with the NPC" proves the mechanism outright. Its
reaction compartments are nucleoplasm and nuclear envelope — there is no cytosol anywhere in the
event, and the cached summary says "This reaction takes place in the 'nucleoplasm'." — yet GOA
carries **nuclear envelope and cytosol for it, and no nucleoplasm**. Compartments are therefore read
off the member entities, not off the reaction, and the cytosol can only have come from `NUP98-5`.

That entity is also internally inconsistent, which is worth the curators' attention on its own: its
residue range is **1–880**, the Nup98 chain of the Nup98–Nup96 precursor; its alias is **Nup96**,
which is chain 881–1817; and UniProt isoform **P52948-5** is neither, being a precursor splice
variant named Nup196/ADIR2. Which correction is right depends on what the entity is meant to
represent, so the defect is filed as a `CHECK` against Reactome rather than a correction.

**The stamp is not NUP98-specific.** `NUP98-5` is also one of the nine members of `Nup107-160
complex` (R-HSA-377883), which is *itself* stamped cytosol, and so are all of NUP107, NUP133,
NUP160, NUP85, NUP43, NUP37, SEC13 and SEH1L-1. The Y-complex is the structural scaffold of the
interphase pore, so cytosol looks like a carry-over from the mitotic and assembly models that reuse
the same complex — and the same propagation will be reaching those eight other nucleoporins, none of
which has a review here yet.

**TPR corroborates the reading from the other direction.** Audited earlier in this same pass, TPR has
**38 Reactome nucleoplasm rows and not one cytosol row**, because its Reactome entity is stamped
nucleoplasm. Two nucleoporins, two different stamps, two different sets of repeated component
annotations: the pipeline is working as designed, and what is wrong is the stamp.

### The mitotic rows: real biology, wrong form

Twenty rows come from kinetochore, cohesin, spindle and NPC-assembly reactions, where Reactome models
the whole post-breakdown cell interior as cytosol. The biology is real — NUP98 is released at
nuclear envelope breakdown and recruited back in anaphase/early telophase [PMID:12802065], and the
Nup107-160 complex carrying the **Nup96 chain of this same precursor** is at kinetochores from
prophase [PMID:15146057]. Their reasons previously ended "a transient cytosolic location during
mitosis is defensible, but it is not where NUP98 performs its core function", which argues for
`KEEP_AS_NON_CORE` while the action said `MARK_AS_OVER_ANNOTATED`. The reasons are now restated to
match the action: `located_in cytosol` presents a cell-cycle-restricted dispersal as a steady-state
location, twenty times over, and the informative mitotic location is already asserted in this review
as `GO:0000776` kinetochore by IDA from the same paper.

Keeping all 56 rows on one action matters here: they share a term, and the project's rule is that
rows sharing a term must be treated consistently.

### Three rat projections trace to two 1995 papers, and both were misread

The remaining negatives are Ensembl projections from rat Nup98 (`UniProtKB:P49793`), each resting on
an RGD **IDA**:

- `GO:0042277` **peptide binding** ← [PMID:7736573], whose title is "The peptide repeat domain of
  nucleoporin Nup98 functions as a docking site in transport across the nuclear pore complex". The
  peptide repeats are NUP98's *own* GLFG and FG repeats — the old name for the FG domain — and the
  paper's conclusion is that they "form an array of sites for mediated docking of transport
  substrate". Nothing in it has NUP98 binding a peptide ligand. The `REMOVE` stands; a `WRONG_TERM`
  query goes to RGD.
- `GO:0140597` **protein carrier activity** ← [PMID:7878057], the karyopherin paper, which
  characterises "a 9S protein complex ... that constitutes this fraction's activity in recognizing a
  model nuclear import substrate and docking it at the nuclear pore complex". The carrier is
  karyopherin β; NUP98 is the surface cargo is delivered to. `REMOVE` stands, with a `WRONG_TERM`
  query.
- `GO:0005829` **cytosol** (the one non-Reactome cytosol row) ← the same karyopherin paper, in which
  the cytosol is the fraction karyopherin β was purified *from*, "by using immobilized rat
  nucleoporin Nup98 in a single, affinity-based enrichment step" — Nup98 itself having come from
  nuclear envelope preparations. The assay compartment was read as a location.

### The two IBA rows were already done properly

`GO:0000973` and `GO:0034398` both carry PANTHER tree evidence quoting `NUP98-phylo.yaml`, with the
seed placement and tree distances stated. Those verdicts are untouched.
