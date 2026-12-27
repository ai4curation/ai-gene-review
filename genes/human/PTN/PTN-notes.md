# PTN curation notes

## Evidence

- `just deep-research-falcon human PTN --fallback perplexity-lite` was attempted on 2026-11-26, but both configured providers were unavailable before writing a file. The review therefore uses cached UniProt, GOA, PAINT, Reactome, and publication records directly.
- Pleiotrophin is the PTN subfamily paralog of midkine and is also a secreted heparin/chondroitin-sulfate-binding ligand.
- PMID:1733956 identified PTN as an extracellular heparin-binding growth factor secreted from human breast-cancer cells: "We report purification of an 18-kDa heparin-binding growth factor secreted from human cancer cells".
- PMID:10706604 supports PTN binding and inactivation of the receptor protein tyrosine phosphatase PTPRZ/RPTP beta/zeta and shows increased tyrosine phosphorylation of beta-catenin after PTN treatment.
- PMID:26896299 resolved PTN structure and chondroitin-sulfate binding, including the C-terminal contribution to the PTPRZ-relevant CS-A interaction.
- PMID:27445335 shows PTN-induced PTPRZ clustering/inactivation and delayed myelin-basic-protein expression in Ptn-deficient mouse brain, supporting the PTPRZ-to-oligodendrocyte-differentiation branch as a PTN-specific biological context.
- PMID:19141530 supports the alphaVbeta3 integrin branch for human endothelial-cell migration, but that receptor branch is peripheral to the family-level PTPRZ/glycosaminoglycan ligand function.

## Review decisions

- Bare `GO:0005515` protein-binding rows are removed as uninformative unless a specific MF replacement is directly supported; removal does not reject the reported physical interaction.
- `GO:0030246` carbohydrate binding was refined to the chondroitin-sulfate binding term directly supported by PMID:26896299 and already asserted in the PTN review.
- The PTPRZ protein-phosphatase inhibitor and receptor-clustering rows were accepted because PTPRZ clustering and inhibition are the best resolved PTN receptor mechanism.
- Integrin, endothelial-migration, osteoblast, proliferation, and oligodendrocyte-differentiation rows were kept as non-core contexts downstream of the secreted ligand activity.
- Orthology-only transfers for mouse auditory, reproductive, hematopoietic, synaptic, neural-development, and tissue-regeneration phenotypes were treated as over-annotations onto the human secreted ligand unless the cached human or primary mouse evidence supported a direct receptor mechanism.

## PTHR13850 module and GO-CAM scope

PTHR13850 itself contains the two extracellular ligands PTN and MDK. PTPRZ/ALK signaling is a real pathway, but its substantive phosphatase, receptor-kinase, catenin, integrin, and SRC/PI3K/AKT parts belong to other families; this ligand-only pass therefore records the family conclusions without introducing a partial module. No production GO-CAM in the local `gocams/index.tsv` mentions PTN or MDK.

## 2026-12-27 re-audit of the negative calls (REMOVE / MARK_AS_OVER_ANNOTATED)

PTN carried 37 substantive negative verdicts, **33 of them under one reason**: "The mouse Ptn source
may support a tissue- or synapse-specific phenotype, but this review did not find cached human PTN
evidence or accessible primary mouse evidence that ties the secreted ligand to this exact process or
component." None of the 33 carried `supported_by`. **34 rows changed**; the three that did not are
the ones that already had reasons of their own.

### The mouse evidence was accessible, and it is unusually good

Every one of the 33 is an Ensembl projection (`GO_REF:0000107`) or a UniProt ISS
(`GO_REF:0000024`), almost always in pairs, whose `WITH/FROM` names mouse Ptn
(`UniProtKB:P63089`). Querying that accession returns an **experimental donor row for every term** —
ten papers in all, mostly IMP from knockout mice, two of them SynGO rows read by a synapse curator.
The reason given for the 33 was therefore not a finding about the evidence; it was a description of
not having looked at the two GOA fields that name it.

What the donor papers show is, for a secreted ligand, about as good as this kind of evidence gets:

- **Synaptic plasticity.** Hippocampal slices from HB-GAM-deficient mice "display a lowered threshold
  for induction of long-term potentiation (LTP), which reverts back to the wild-type level by
  application of HB-GAM" [PMID:11414790], and in the companion study "LTP was attenuated in the mice
  overexpressing HB-GAM, whereas enhanced LTP was detected in the HB-GAM-deficient mice"
  [PMID:12093164]. Deletion, rescue with the purified protein, and overexpression all agree on the
  sign — which is exactly what `GO:1900272` negative regulation of LTP asserts. Those recordings are
  also why SynGO placed `GO:0098685` Schaffer collateral — CA1 synapse and `GO:0050804` on the gene.
- **Neural stem cells.** "Deficiency of HB-GAM results in a pronounced, up to 50% increase in neuronal
  density in the adult mouse cerebral cortex", and exogenous HB-GAM "inhibits formation and growth of
  FGF-2 ... stimulated neurospheres ... and inhibits FGF receptor phosphorylation" [PMID:15121180] —
  loss of function and added protein again pointing the same way, for `GO:0007406` and `GO:2000738`.
- **Regeneration.** Two rows (`GO:0031104`, `GO:0048680`) have a longer chain — the mouse donor is
  itself ISO/ISS — but following it to rat Ptn (`UniProtKB:P63090`) reaches an IDA: in vivo two-photon
  imaging showing that "HB-GAM increases dendrite regeneration in the adult cerebral cortex and
  axonal regeneration in the adult spinal cord" [PMID:27671118]. The chain grounds out in a direct
  assay, so it is not circular.
- **The MDK comparison, resolved the other way.** Two rows were marked down for comparing
  unfavourably with MDK, which is kept at `GO:0042246` tissue regeneration. The donor paper
  [PMID:15482347] analysed liver regeneration after partial hepatectomy in Mdk-deficient,
  Ptn-deficient **and** wild-type mice side by side and found cell growth suppressed in the deficient
  mice, so PTN has the same grade of evidence as MDK, in the same experiment. MDK's two `GO:0042246`
  rows are `KEEP_AS_NON_CORE`; PTN's now match.

### Three rows are generic parents of rows this review keeps

`GO:0048167` regulation of synaptic plasticity (two rows) is an ancestor of the LTP term, and
`GO:0045597` positive regulation of cell differentiation is an ancestor of `GO:2000738`, both with
the same `involved_in` qualifier. They are `TOO_GENERAL`, not over-annotations — the claims are
right, the specific rows are already asserted, and there is nothing to refine them to.

### Three terms rest on a double knockout, and their evidence code says otherwise

Estrous cycle, oogenesis [PMID:17121547] and response to auditory stimulus [PMID:16619002] come from
**Ptn;Mdk double-deficient** mice. Both abstracts are explicit that the single mutants are
unaffected: "Mice deficient in one of the genes show few abnormalities on reproduction and
development", and "expression of beta-tectorin mRNA was not altered in mice deficient in only the
midkine or pleiotrophin gene". The claims are true of PTN as a **redundant** contributor and are kept
non-core, but the donor rows are coded `IMP`, which implies the single mutant shows the phenotype.
Three `WRONG_EVIDENCE_CODE` queries to UniProt ask for `IGI` with Mdk instead.

### The haematopoietic rows are conditional, and that is why they stay non-core

Stromal PTN "regulates repopulation behavior of hematopoietic stem cells" in serial transplantation,
while "in vivo, Ptn deficiency does not alter steady-state hematopoiesis" [PMID:21791434]. A
demand-dependent role is a reason to keep `GO:1903706` and `GO:2000036` non-core, not a reason to
call them over-annotations.

### The three rows left alone

The two `GO:0005783` endoplasmic reticulum rows (HPA antibody and LIFEdb tagged construct) and the
`GO:0005886` plasma membrane row already carried specific, correct reasoning: PTN has a signal
peptide and is secreted, so antibody or tagged-construct signal in the ER shows transit, not
residence. That is what `projects/ORGANELLES.md` rule 7 prescribes, and those verdicts stand
untouched.
