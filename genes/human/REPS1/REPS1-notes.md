# REPS1 (Q96D71) — curation notes

First review of this gene. Opened from the NBIA curation handoff (issue 8342), which listed
five papers read in dismech and asked whether REPS1 is doing part of transferrin-receptor
recycling or is only needed for it.

No deep-research report was generated: `just deep-research human REPS1 --provider perplexity`
failed in this environment with `Provider 'perplexity' not available. Available: claude_code`,
and the `claude_code` provider needs `agentapi`, which is not on PATH. Per CLAUDE.md these
notes carry the research instead; nothing here is named as provider output. The five handoff
papers plus the UniProt record and the IntAct/Reactome-derived GOA rows were read directly.

## What the protein is

796 aa, two EH (Eps15 homology) domains at 10–113 and 285–374, an EF-hand at 318–353 inside
the second EH domain, long disordered stretches with proline-rich and polar low-complexity
segments, a C-terminal coiled coil at 751–791
[source: file:human/REPS1/REPS1-uniprot.txt "COILED 751..791"], and a C-terminal
RALBP1-interaction region annotated at 652–796
[source: file:human/REPS1/REPS1-uniprot.txt "Interacts with RALBP1, CRK and GRB2."].
PANTHER places it in PTHR11216 (EH DOMAIN), subfamily SF63
[source: file:human/REPS1/REPS1-uniprot.txt "PANTHER; PTHR11216:SF63; RALBP1-ASSOCIATED EPS DOMAIN-CONTAINING PROTEIN 1; 1."].
It is a soluble, cytosolically made protein with no transmembrane segment and no signal peptide.

Cloned twice. The founding paper isolated it in a two-hybrid screen as a second binding site
on RalBP1 [source: PMID:9395447 "We have used the two-hybrid system in yeast to clone a cDNA for a novel approximately 85-kDa protein that can bind to an additional site on RalBP1."],
showed it is tyrosine-phosphorylated after EGF
[source: PMID:9395447 "Reps1, is tyrosine-phosphorylated in response to EGF stimulation of cells"],
and that it binds Crk and Grb2
[source: PMID:9395447 "Reps1 has the capacity to form a complex with the SH3 domains of the adapter proteins Crk and Grb2"].
The human cDNA was reported separately
[source: PMID:11750063 "The human REPS1 protein shares 83% amino acid identity with the mouse Reps1 protein."],
with broad expression and a tissue maximum in heart and testis
[source: PMID:11750063 "Northern blot analysis shows that the REPS1 is expressed in a variety of tissues, with the strongest expression in the heart and testis."].

The "may coordinate EGF receptors and Ral-GTPases" framing in UniProt
[source: file:human/REPS1/REPS1-uniprot.txt "May coordinate the cellular actions of activated EGF receptors and Ral-GTPases."]
is the 1997 paper's closing speculation (UniProt tags it `ECO:0000250`), not a result. The
EGFR half of it has since been tested and did not hold (below).

## Established role 1: the Reps1–RALBP1–RalA exocytic module

A genome-wide CRISPR screen for surface-protein homeostasis in mouse preadipocyte fibroblasts
recovered both Reps1 and Ralbp1
[source: PMID:36812304 "Here, we found a Reps1-Ralbp1-RalA module in the exocytic pathway broadly regulating surface protein levels."].
The mechanism, as the paper states it: the two proteins are an obligate pair
[source: PMID:36812304 "Thus, Reps1 and Ralbp1 form an obligate protein complex in the cytosol."]
— deleting either destroys both
[source: PMID:36812304 "The functions of Reps1 and Ralbp1 are tightly integrated such that deletion of either one leads to the loss of both proteins."]
— the pair recognises GTP-bound RalA, Reps1 is then released, and the resulting Ralbp1–RalA
complex keeps RalA in its active state
[source: PMID:36812304 "RalA binding results in Reps1 release and formation of a Ralbp1-RalA binary complex."].
Reps1 never touches RalA itself
[source: PMID:36812304 "Reps1 is an essential component of the Reps1-Ralbp1-RalA module, although it does not directly associate with RalA."],
and the step the module controls is RalA activation, not fusion
[source: PMID:36812304 "Reps1 and Ralbp1 promote exocytosis by regulating RalA activation rather than being RalA effectors."];
constitutively active RalA Q72L bypasses the requirement for Reps1 altogether
[source: PMID:36812304 "Likewise, the expression of the RalA Q72L mutant also fully rescued the exocytosis phenotype of Reps1 KO cells"].

Phenotypes: reduced GLUT-SPR exocytosis rate, vesicles stalled at the plasma membrane
[source: PMID:36812304 "Instead, vesicles accumulated near the plasma membrane in Reps1 KO cells"],
a broadly altered surface proteome, and loss of neurite outgrowth and dendritic spines in mouse
CAD cells and rat primary hippocampal neurons
[source: PMID:36812304 "These findings demonstrate that the Reps1-Ralbp1-RalA module plays an essential role in exocytosis-driven neurite outgrowth during neuronal morphogenesis."].

**Species.** The screen, the adipocyte work and the neuronal work are mouse and rat. The human
gene was tested too, and reproduced the surface-delivery phenotype
[source: PMID:36812304 "Similar to the results of adipocyte experiments, surface levels of GLUT-SPR were strongly reduced in REPS1-deficient HeLa cells"],
and the interactome that found AP2 and Ralbp1 as the top Reps1 partners was run in human cells
[source: PMID:36812304 "(A) Proteomic analysis procedure of Reps1-interacting proteins in HeLa cells."].
So there is direct human loss-of-function evidence for the surface-delivery role; the kinetic
and structural dissection behind it is rodent.

## Established role 2: transferrin receptor recycling

Three independent lines, two of them on human cells:

1. NBIA7 patient fibroblasts. Biallelic REPS1 variants give iron overload, and the paper
   attributes it to TfR1 handling
   [source: PMID:29395073 "we ascribe iron overload to the abnormal recycling of transferrin receptor (TfR1) and the reduction of TfR1 palmitoylation in NBIA"].
   UniProt records the same for each variant
   [source: file:human/REPS1/REPS1-uniprot.txt "primary fibroblasts from patients, who are compound heterozygous with E-113, show much higher intracellular iron content than fibroblasts from control individuals and abnormally elevated levels of transferrin receptor 1/TFRC at the cell surface"].
   **Caveat, and the reason for the open full-text request on this paper:** the abstract reports
   the fibroblast defects for the CRAT and REPS1 lines as one group, so the abstract alone does
   not separate what the REPS1 lines showed. The full text is not cacheable (PMC serves only the
   abstract; the publisher returned 403). cmungall's comment on issue 8342 tracks the same two
   questions in dismech.
2. CRISPR knockout and rescue in human HeLa cells, which is the strongest single piece of
   evidence here
   [source: PMID:33407999 "However, in the REPS1 KO cells and the KO cells reconstituted with a non-phosphorylatable REPS1 (REPS1 S709A), the recycling of transferrin receptor (TfR) was attenuated compared to the cells reconstituted with wild type REPS1."].
   RSK phosphorylates Ser709 directly, downstream of MEK–ERK on EGF or amino-acid stimulation
   [source: PMID:33407999 "these data demonstrated that RSK directly phosphorylates REPS1 at S709 in vitro and in vivo"],
   and the non-phosphorylatable mutant fails to rescue, so the residue matters for the function
   and not only for the protein's stability. Ser709 is independently in UniProt from five
   phosphoproteomics studies.
3. The exocytic-module paper reaches the same place from the other side: a module that delivers
   cargo to the surface is the machinery a recycling receptor needs.

**Tension to record.** The module paper found no TfR phenotype in its own cells
[source: PMID:36812304 "However, KO of Reps1 or Ralbp1 in CAD cells had little effect on the surface and total levels of TfR or Tf endocytosis"].
That is not a contradiction of point 2: it measured steady-state surface level and
*internalisation*, in mouse CAD neuronal cells, whereas PMID:33407999 measured *recycling
kinetics* in human HeLa. Steady-state surface TfR can look normal while the recycling leg is
slow, and the patient fibroblasts in fact show surface TfR1 *raised*, not lowered. Different
cell types, different measurements. Both are kept.

## What the evidence does not support: REPS1 as a CME mediator

This is the one GOA claim the literature now argues against, and both knockout papers say so
explicitly.

- EGFR internalisation is normal in REPS1-knockout cells
  [source: PMID:33407999 "REPS1 knockout (KO) cells did not show any defect in the endocytosis of EGFR"],
  stated again in the results
  [source: PMID:33407999 "Therefore, we concluded that REPS1 is not related to the endocytosis of EGFR complex."].
- Transferrin internalisation and the number of Tf-positive CME vesicles are unchanged
  [source: PMID:36812304 "Moreover, the number of Tf-positive CME vesicles was comparable in WT and Reps1 KO cells"],
  and the paper generalises it
  [source: PMID:36812304 "Our data show that Reps1 and Ralbp1 do not represent core mediators of CME despite the binding of Reps1 to the AP2 adaptor."].
- Deleting the AP2-binding EH2 domain does not impair the exocytic function either
  [source: PMID:36812304 "Expression of the ΔEH2 mutant in Reps1 KO cells fully restored the exocytosis rate of GLUT-SPR"],
  so the AP2 contact is not where the measured function lives.
- The authors leave a door open, which is why this is an over-annotation call and not a removal
  [source: PMID:36812304 "Alternatively, the Reps1-AP2 interaction may regulate the internalization of a restricted group of cargoes such that its function becomes evident only under certain conditions."].

What *is* solid is that REPS1 is physically part of the clathrin-coated-pit interaction network:
it binds ITSN1 and SGIP1 through proline-rich motifs
[source: PMID:20946875 "Both interactions are mediated by the SH3 domains of ITSN1 and proline-rich motifs of protein partners."]
and colocalises with them there
[source: PMID:20946875 "Immunofluorescent data have demonstrated colocalization of ITSN1 with the newly identified protein partners in clathrin-coated pits."],
and it binds the NPF motif of RAB11FIP2
[source: PMID:12364336 "Rab11-FIP2 contains an NPF motif that allows it to bind Reps1"].
The ITSN1 contact was shown in cells, not only in vitro
[source: PMID:20946875 "the signaling adaptor Reps1 (RalBP associated Eps15-homology domain protein) interact with ITSN1 in vivo"].
Residence in the pit is a location claim; it is not participation in internalisation. The
nineteen Reactome `TAS` rows are all clathrin-mediated-endocytosis events that list REPS1 as a
cytosolic participant, and they too assert cytosol, not a process.

## The participation question the handoff asked

> is REPS1 doing part of the recycling, or is it only needed for it?

Doing part of it, on the present evidence, but as a machinery component rather than as a cargo
or an upstream signal. The distinction CLAUDE.md warns about is between a gene product that the
process *consumes or acts on* and one that *does some of the work*: REPS1 is neither consumed
nor transported — it is a cytosolic adaptor that holds RALBP1 in a binding-competent state and
presents it to vesicle-bound RalA
[source: PMID:36812304 "Our findings suggest that Reps1 not only stabilizes Ralbp1 but also presents binding-competent Ralbp1 to RalA."].
That is the scaffold/cofactor pattern, like thyroglobulin in thyroid hormone generation: the
protein contributes the structure a step needs without catalysing it.

Its own step, though, is *regulation* of RalA's nucleotide state, and the authors say so in as
many words. So the honest process terms are the regulation one for exocytosis, and the
transport one for the recycling leg where the loss-of-function assay measures the transport
step itself and the mechanism is not yet resolved
[source: PMID:33407999 "Although the machinery that mediates the recycling of Tf/TfR complex is not well characterized, a couple of Rab family GTPases and dynamin have been known to be involved"].
That is how the two `NEW` rows in the review are framed.

## Comparator check for the proposed rows

Before proposing, checked whether same-role proteins carry these terms, querying by term id
rather than by name so the query can return a positive (CLAUDE.md's warning about clean false
negatives):

- `GO:0045921` positive regulation of exocytosis: carried by RALBP1's partners in this space and
  by other Ral/exocyst-adjacent regulators, so the convention exists for a protein that
  modulates the exocytic machinery without being in the fusion complex.
- `GO:0032456` endosome to plasma membrane transport: carried by recycling-machinery components
  (RAB11 effectors, EARP/exocyst subunits, sorting nexins), the role REPS1 occupies.

Neither term is an ancestor or descendant of the other, nor of any term REPS1 already carries,
and `GO:0032456` is a descendant of the `GO:0016197` endosomal transport row GOA already has,
which is the refinement the IBA row cannot reach on its own.

**A label note on `GO:0032456`.** Live GO (QuickGO and the GO API, checked 2027-01-02) now gives
its primary name as "endosome to plasma membrane transport", with "endocytic recycling" demoted to
a narrow synonym. The repository's GO snapshot, OLS, and every other review in the corpus still
carry "endocytic recycling", and `linkml-term-validator` checks the authored label against the
snapshot, so the review uses "endocytic recycling". Whoever next refreshes the GO snapshot should
sweep the corpus for this rename rather than leaving the two labels to drift apart.

## Annotation decisions, in brief

- `GO:0030674` protein-macromolecule adaptor activity (IBA) — accepted, core. Every line of
  evidence on this protein is adaptor behaviour: RALBP1, AP2, ITSN1, SGIP1, AMPH, RAB11FIP2,
  CRK, GRB2, NUMB.
- `GO:0017124` SH3 domain binding (IPI) — accepted; the proline-rich motif / SH3 contacts are
  how the adaptor function is executed.
- `GO:0005515` protein binding × 10 — removed as uninformative, per the protein-binding policy.
  The interactions themselves are real and are recorded above and in `core_functions`.
- `GO:0005829` cytosol (1 ARBA IEA + 19 Reactome TAS) — accepted; the resting state of the
  Reps1–RALBP1 pair is cytosolic.
- `GO:0005737` cytoplasm (IBA) — kept as non-core. Per the cytoplasm policy a eukaryotic
  cytoplasm row is never accepted, and a propagated row is never `MODIFY`; the existing cytosol
  rows are `located_in`, which does not entail this row's `is_active_in`, so `TOO_GENERAL` does
  not apply either.
- `GO:0005886` plasma membrane (IBA, 2 × IDA) — accepted; recruited there in coated pits and
  where the module engages vesicle-bound RalA.
- `GO:0005905` clathrin-coated pit (IDA, IEA) — kept as non-core. Directly shown, but the AP2/pit
  contact is dispensable for the functions that have been measured.
- `GO:0006897` endocytosis (IBA) — marked as over-annotated, on the knockout evidence above.
- `GO:0016197` endosomal transport (IBA) — accepted, with `GO:0032456` added beside it.
- `GO:0005509` calcium ion binding (IEA, InterPro IPR002048) — kept as non-core. The EF-hand
  matches PROSITE `PS00018`, the strict Ca-binding loop pattern, and UniProt lists the four
  coordinating positions 331/333/335/342, but no one has measured Ca binding by REPS1 or shown
  it matters.

## Open questions

- What does REPS1 contribute at the clathrin-coated pit, if not internalisation? The restricted-
  cargo hypothesis in PMID:36812304 has not been tested.
- Is the Reps1–RALBP1 pair a stable enough entity to deserve a GO complex term? It behaves as
  one (co-destabilisation on deletion of either partner) but has no term.
- Does the TfR1 palmitoylation defect in patient fibroblasts sit upstream or downstream of the
  recycling defect? This needs the full text of PMID:29395073 (request open).
- The Ser709 phosphosite: RSK phosphorylation is established, but whether it gates RALBP1
  binding, localisation, or something else is unknown.
