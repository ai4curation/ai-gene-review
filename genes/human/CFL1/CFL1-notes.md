# CFL1 review notes

## 2026-11-27

Reviewed CFL1 as part of the PTHR11913 ADF/cofilin family with DSTN and the
pre-existing CFL2 review.

- Core function: ubiquitous non-muscle cofilin that binds G-actin and F-actin
  and directly severs/depolymerizes actin filaments. The key direct human
  biochemical evidence is PMID:11812157.
- PAINT: the eukaryotic PANTHER node PTN000227258 soundly carries cytoplasm,
  actin cytoskeleton, actin filament binding and actin filament
  depolymerization. The Amniota PTN001375639 mitotic cytokinesis placement is
  treated as sound for CFL1. Plant polymerization and fungal cortical-actin
  placements are branch-specific and should not be used as human CFL1 evidence.
- Protein binding: rows naming ACTB, ACTG1 or ACTC1 were changed to actin
  binding. Non-actin GO:0005515 rows were either removed as generic binding
  when the cached source supported only a physical association, or left
  undecided when the exact high-throughput pair could not be traced from the
  cached publication text.
- Stress and nuclear rows: UniProt curates nucleus-matrix localization from
  PMID:15580268, and CFL1 can form nuclear actin rods under stress, but the
  cached paper is abstract-only and does not quote the nuclear-matrix assay.
  The TAS/IEA nuclear rows are therefore left UNDECIDED rather than removed.
- Stimulus and phenotype rows transferred from rodent Cfl1 were reviewed as
  context around phosphorylation-dependent cofilin regulation. Rows where the
  named process was too far upstream or downstream of CFL1's own actin-severing
  work were marked MARK_AS_OVER_ANNOTATED.
- Reactome R-HSA-8950581 records IL-12-dependent CFL1 expression in T cells
  and not a localization assay; the GO:0005829 cytosol TAS row is left
  UNDECIDED without opening a source defect.

No production GO-CAM in `gocams/index.tsv` centers on CFL1. Existing modules
mention cofilin in prose as an actin-remodeling effector, but PTHR11913 itself
does not form a standalone multi-part biological module.

## 2026-12-29 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

CFL1 carried 43 `MARK_AS_OVER_ANNOTATED` verdicts on two premises, both repeated nearly verbatim.

### "CFL1 directly binds and severs actin filaments. X is a downstream consequence"

Eighteen rows. For an actin-regulatory protein this **inverts the point of GO's two aspects**:
severing is the molecular function, and the biological process is what the severing accomplishes. The
same argument would deny a kinase any role in signal transduction because it only transfers a
phosphate. The review already accepts `GO:0003789` actin filament severing activity and `GO:0003785`
actin monomer binding as the core MFs — the process rows are their complement, not a rival claim.

The clearest internal contradiction: the review **ACCEPTs** `GO:0030042` actin filament
depolymerization on four rows, then marked `GO:0030836` *positive regulation of* actin filament
depolymerization as an over-annotation — with a reason that reads "purified human cofilin binds and
severs filaments and activates pointed-end subunit release", which *is* positive regulation of
depolymerization. Its donors are a mouse MGI IMP from "Actin-depolymerizing factor and cofilin-1 play
overlapping roles in promoting rapid F-actin depolymerization" [PMID:15548599] and a CACAO IDA
[PMID:23921380]. Now `ACCEPT`.

### "The rodent electronic transfer carries a claim not established for human"

Fails twice over.

1. **All 39 projected terms audited have an experimental donor** — RGD, MGI, SynGO, CACAO, ARUK-UCL or
   UniProt IDA/IMP/IPI/EXP/IEP from a named study. Not one rests on another prediction. Many donors are
   papers with *cofilin in the title*: "Spatial organization of cofilin in dendritic spines"
   [PMID:16388910], "Cofilin1 controls transcolumnar plasticity in dendritic spines in adult barrel
   cortex" [PMID:25723479], "Chronophin coordinates cell leading edge dynamics by controlling active
   cofilin levels" [PMID:26324884], "SPIN90 dephosphorylation is required for cofilin-mediated actin
   depolymerization induced by hydrogen peroxide" [PMID:23765104].
2. **The transfer is about as safe as a transfer gets.** Computed from the UniProt sequences: human
   CFL1 (P23528) and rat Cfl1 (P45592) are both 166 aa and differ at **one position — 99.4% identical,
   no gaps**; mouse Cfl1 (P18760) differs at two (98.8%). A blanket "may not apply to human" objection
   cannot be sustained for a protein one residue from identical.

### The positive/negative pairs are not a source artefact

Several reasons noted that the same rodent source appeared to project both `GO:0010592` *positive*
and `GO:0010593` *negative* regulation of lamellipodium assembly. It does not: the positive row comes
from "Synergistic interaction between the Arp2/3 complex and cofilin drives stimulated lamellipod
extension" [PMID:15252126] and the negative from "Non-overlapping activities of ADF and cofilin-1
during the migration of metastatic breast tumor cells" [PMID:24093776]. Ratio-dependent opposite
effects on actin networks are textbook cofilin behaviour.

### Where checking the paper changed my own draft verdict

`GO:0051511` negative regulation of **unidimensional** cell growth looked like a mis-mapping — the
definition is about irreversible growth in one spatial dimension and the donor is a carcinoma
migration study. The paper settles it the other way: *"a significant increase in the L/W ratio
(p < 0.001) and a significant decrease in cell area in ADF KD and cofilin KD cells"* [PMID:24093776].
The curator mapped a **measured one-dimensional elongation phenotype** to the only term describing
growth in a single dimension. Awkward fit, defensible choice, real measurement. Kept. The same
measurement supports `GO:0030307` positive regulation of cell growth (smaller cells on knockdown).

`GO:0045862` positive regulation of proteolysis also looked odd for an actin protein; the assay is a
fluorescent-gelatin degradation (invadopodia) experiment — *"Suppression of ADF or cofilin expression
affects invadopodia formation"* — so the row records measured ECM proteolysis that cofilin drives by
building the invadopodial actin core. Kept.

`GO:0005102` signaling receptor binding was marked because "CFL1 … is not itself a receptor". The term
means **binding to** a receptor. The donor is an ARUK-UCL IPI placing cofilin in the PirB/LilrB2
complex [PMID:24052308]. Kept.

### The two negatives that survive, on new grounds

- **`GO:0031966` mitochondrial membrane — `MARK` stands, different reason.** Not because cofilin is
  "a soluble actin-remodeling protein" (mitochondrial translocation in apoptosis is well documented,
  and the paper says so itself), but because of the **fraction**: brain homogenate spun at 1,000 g,
  supernatant pelleted at 15,000 g, *"referred to as the P2 mitochondrial-membrane fraction"*
  [PMID:27642592] — in brain, the classic crude mitochondrial **and synaptosomal** pellet. Validated
  with VDAC-1, VDAC-2 and CO-I only; **no synaptosomal, ER or plasma-membrane marker**. Cofilin is
  abundant at the synapse (this review's own SynGO rows), so the fraction cannot separate
  mitochondrial from synaptosomal membrane, and the label "M-cofilin" assumes the answer. This is the
  crude-fraction caution of `projects/ORGANELLES.md`. `SUSPECTED` `WRONG_TERM` → `CHECK` to RGD.
- **`GO:0043066` negative regulation of apoptotic process → `UNDECIDED`.** A human TAS on a 2005
  proteomic survey of etoposide-induced apoptosis [PMID:16130169], cached abstract-only. The problem
  is the **sign**: cofilin's documented role in apoptosis is pro-apoptotic. A TAS needs only an author
  statement, which may sit in a table, so this is a `CHECK` on the direction, not a removal — the
  action the enum prescribes when the publication cannot be read.

### Outcome

1 `ACCEPT`, 40 `KEEP_AS_NON_CORE`, 1 `MARK` surviving, 1 `UNDECIDED`. One possible `TOO_GENERAL` was
considered and rejected: `GO:0050804` modulation of chemical synaptic transmission has the retained
`GO:0031915` as a descendant, but it is a respectably specific term curated by SynGO from an LTD
expression mechanism, and the guidelines reserve `TOO_GENERAL` for terms imprecise on their own.
