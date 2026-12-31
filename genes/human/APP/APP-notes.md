# APP - Amyloid Precursor Protein (Human) Notes

## Overview

Human APP (P05067) is the ortholog of mouse App. The biology is essentially identical - a type I transmembrane protein that undergoes regulated intramembrane proteolysis (RIP) to produce multiple bioactive fragments.

**Key difference from mouse**: Human APP is directly relevant to Alzheimer's disease pathology. The human Abeta sequence differs slightly from mouse, and human Abeta is more prone to aggregation. AD mouse models often use humanized APP.

## Splice Isoforms

| Isoform | UniProt | Length | Domains | Expression |
|---------|---------|--------|---------|------------|
| APP770 | P05067-1 | 770 AA | KPI + OX-2 | Peripheral, microglia |
| APP751 | P05067-8 | 751 AA | KPI only | Peripheral tissues |
| APP695 | P05067-4 | 695 AA | No KPI | Neuronal (predominant in brain) |
| L-APP677 | P05067-3 | 677 AA | No KPI | Leukocytes |
| APP305 | P05067-2 | 305 AA | Truncated | Limited data |

## Cleavage Products

Same as mouse - see mouse App notes for details:
- sAPPalpha (neuroprotective)
- sAPPbeta (soluble product of beta-secretase cleavage)
- Abeta40/42 (neurotoxic, AD pathogenic)
- AICD (nuclear signaling)
- N-APP (see retraction below)

## Familial AD Mutations

APP variants can change total peptide production, the distribution of peptide lengths or aggregation. Some variants cause prominent cerebral amyloid angiopathy.

| Mutation | Position | Effect |
|----------|----------|--------|
| Swedish | K670N/M671L | Increases total Abeta |
| London | V717I | Increases Abeta42/40 ratio |
| Flemish | A692G | Increases Abeta aggregation |
| Arctic | E693G | Increases protofibril formation |
| Iowa | D694N | Associated with cerebral amyloid angiopathy |

## Human APP sequence and dosage

Human and rodent amyloid-beta differ at positions 5, 10 and 13.
Many mouse models express human APP. Extra APP dosage in trisomy 21
contributes to amyloid accumulation.

- The original precursor sequence is indexed under Kang et al. in
  [file:human/APP/APP-uniprot.txt] (DOI 10.1038/325733a0).
- The Swedish substitution enhances beta-site cleavage
  [source: file:human/APP/APP-uniprot.txt "Swedish mutation; highly increases hydrolysis by BACE1 and amyloid-beta proteins production"].
- A673T reduces peptide production in the reported assay
  [source: PMID:22801501 "40% reduction in the formation of amyloidogenic peptides in vitro"].

## 2026-06-20 Second-Pass Review Notes

Second-pass cleanup separated normal APP biology from Alzheimer disease mechanism
context. The review description now emphasizes full-length APP receptor/adhesion
activity, regulated proteolytic processing, APP751/770 KPI-domain protease
inhibitor activity, and copper/metal-binding biology.

The UniProt entry describes three aspects of APP biology.

- Cell surface role [source: file:human/APP/APP-uniprot.txt "Functions as a cell surface receptor"] and neuronal development [source: file:human/APP/APP-uniprot.txt "neuronal adhesion and axonogenesis"].
- Synaptic contacts [source: file:human/APP/APP-uniprot.txt "promotes synaptogenesis"].
- Metal interactions of the precursor [source: file:human/APP/APP-uniprot.txt "Extracellular binding and reduction of copper"] and peptide [source: file:human/APP/APP-uniprot.txt "Amyloid-beta peptides are lipophilic metal chelators"].

Second-pass curation decisions:
- Added NEW review entries for GO:0098631 cell adhesion mediator activity,
  GO:0050839 cell adhesion molecule binding, and GO:0005507 copper ion binding
  so authored core-function terms are represented in the annotation block.
- Harmonized GO:1900272 negative regulation of long-term synaptic potentiation
  as KEEP_AS_NON_CORE. The evidence is credible for amyloid-beta cleavage-product
  effects on plasticity, but this is not the core evolved function of full-length
  APP.
- Harmonized broad GO:0051247 positive regulation of protein metabolic process
  and GO:0070555 response to interleukin-1 as MARK_AS_OVER_ANNOTATED.
- Added knowledge-gap questions and suggested experiments focused on evolved
  in-vivo APP isoform, fragment, adhesion, trophic-signaling, metal-binding, and
  intracellular-domain biology.

## 2026-10-23 — GO:0008285 IDA row cites an islet amyloid polypeptide paper

The `involved_in GO:0008285 negative regulation of cell population proliferation` IDA row cites
[source: PMID:22944668 "Antimicrobial activity of human islet amyloid polypeptides"]. Its abstract (the only
text cached) is about bacterial membrane disruption by hIAPP (amylin) aggregates and does not mention
APP, amyloid-beta or cell proliferation. Following the rule against overruling curators on incomplete
evidence, the row is now UNDECIDED rather than ACCEPT or REMOVE. A `source_defects` entry asks UniProt
to check whether the row belongs to IAPP (P10997) or cites the wrong paper. The DONKEY40 re-review
(PR #5309) found the problem through the horse and donkey APP rows propagated from this annotation.

## 2026-12-31 — Product assignments and retraction

Checked precursor coordinates against [file:human/APP/APP-uniprot.txt]. APP751
is P05067-8. P05067-6 is APP714. In APP770 coordinates, sAPPalpha ends
at 687 and sAPPbeta at 671. Amyloid-beta 40 starts at 672, whereas P3(40)
starts at 688. Both end at 711. The C-terminal intracellular fragments are
PRO_0000000097 through PRO_0000000099.

The authors retracted the original paper [PMID:19225519]. Their
notice [PMID:38110576] preserves evidence that APP and DR6 participate in
a shared pruning pathway but specifically disputes the binding model and
the requirement for beta-secretase. Neither isolated N-APP nor sAPPbeta
can be assigned that causal role on this evidence.

## 2026-12-31 — Vascular amyloid and evidence scope

The ClinGen entry concerns APP-related cerebral amyloid angiopathy. In
APP770 numbering, the Dutch E693Q and Iowa D694N substitutions correspond
to E22Q and D23N in amyloid-beta [file:human/APP/APP-uniprot.txt]. The Iowa
fibril model [PMID:25543257] addresses peptide packing. Vascular deposition
is a disease phenotype, separate from a normal molecular function.

- Copper-dependent association across cell surfaces [PMID:25122912] and
  self-assembly of released peptide [PMID:22179788] involve different products.
  The latter study detected oligomers ranging from dimers to 50-mers.
- The GO-CAM for GDPD5 (693b3c0900002985) places soluble APP-alpha in an
  inhibitor role. The SORL1 model (67086be200002981) and the APP processing
  module provide trafficking and cleavage context. APP supplies the substrate
  for secretases. No new processing activity is inferred from cleavage.
- The interaction map [PMID:32814053] combines yeast two-hybrid screening
  with literature evidence. Each GOA partner remains searchable. Excluding
  generic protein binding from the functional summary leaves the interaction
  records intact.
- The antimicrobial activity paper [PMID:20209079] tests peptides starting at
  residue 1. Seven GOA rows instead name P3(40). These remain open queries.
  The three negated colocalization records also remain product-specific.
- The refresh yielded 833 rows and 827 distinct review keys after grouping by
  term, evidence, reference, qualifier, negation and interacting partners.
  The calreticulin association [PMID:23585889] covers both the precursor
  accession and the amyloid-beta 40 chain. Superseded records are retired.

## 2026-12-31 Pairwise binding evidence

The earlier exclusion of generic binding from the functional summary does
not settle individual interaction annotations. Of 465 current binding
contexts, 407 retain non-core binding, 10 have a more specific replacement
and 48 remain undecided. A physical association in an assay may involve a
fragment and need not imply a physiological role for intact APP.

I checked [IntAct MITAB records](https://www.ebi.ac.uk/Tools/webservices/psicquic/intact/webservices/current/search/query/identifier%3AP05067?format=tab27)
by subject accession, PMID and exact partner, including isoforms. The
amyloid-beta 40 chain has its own accession P05067-PRO_0000000093. The
IntAct identifiers in the review locate individual assays. Publication titles
and abstracts provide context for screens and cannot identify every pair.

All 335 partners from PMID:32814053 have validated two-hybrid records
(MI:1356). Table S2 and the IntAct construct features distinguish interactions
affected by substitutions at positions 670–671. Three pairs show interaction
only in the gain-of-binding records. Their unqualified annotations remain
open. Multiple stages of the screen count as one line of evidence.
Coisolation, proximity and cleavage alone also leave binding unresolved
unless independent evidence supports the same pair.

The inherited antimicrobial quotations concern longer peptides. They
provide context for the P3(40) questions. Likewise, the apoE passage in
PMID:9211985 leaves the apoA-I interaction unresolved.
