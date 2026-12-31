# AP4B1 curation notes

## 2026-12-30

The GOA refresh expands 26 rows to 34. Two older transfers disappear (vesicle-mediated transport by IBA and protein transport via GO_REF:0000120). Keep both as historical records. The InterPro protein transport assignment has its own provenance.

Mouse ENSMUSP00000044262 and ENSMUSP00000075904 map to the same Ap4b1 gene (ENSMUSG00000032952, Q9WV76). Three updated donor lists reflect that change. The mouse mutant supports polarized cargo sorting [source: PMID:18341993 “proper somatodendritic-specific distribution of its cargo proteins”]. The receptor phenotype does not establish direct binding to beta4.

Compare AP-4 and AP-2 localization [source: PMID:10436028 “AP-4 is most closely associated with the perinuclear region of the cell”]. AP-2 mediates uptake at the cell surface. Transport of APP from the TGN to endosomes (Reactome R-HSA-5229111 and R-HSA-5229132) establishes neither surface uptake nor lumenal localization of the coat. The GOA endocytosis inference includes AP2B1 and PTN000123671. The older PTHR11134 table lacks this endocytosis assertion. The current tree resolves the placement below.

The beta4 appendage recruits tepsin together with epsilon [source: PMID:26542808 “Both peptide-ear interactions are required”] and binds it directly [PMID:26756312]. Compare the interaction control in PMID:32073997, Fig. 3A. Preserve both PMID:32296183 partner records, Q96N21 and Q9H609. The screens identify partners. The recruitment experiments below establish the role of the tepsin contact.

The AP-4 core structure [source: PMID:41565640 “μ4-CTD primarily contacts the β4 subunit”] distinguishes the beta4 interface from the ARF1 sites on epsilon and mu4. How tepsin contributes to coat assembly remains open.

The December 15 PANTHER 20.0 mapping and the live PTHR11134 tree agree on all 689 nodes. At the duplication PTN000123671, all seven endocytosis seeds fall under PTN000123672 or PTN000123784. AP4B1 belongs to the third branch, PTN000123869. This distribution is compatible with ancestral uptake and subsequent divergence. The specific evidence against retaining uptake for beta4 comes from the distinct locations of AP-2 and AP-4. In contrast, TGN activity has experimental support within the beta4 branch from AP4B1 and mouse Ap4b1. The generated tree extract uses topology only, with no sequence alignment or residue comparison.

## 2026-12-30 Review follow-up

The beta4 trunk wraps around mu4 in the reconstructed AP-4 core [PMID:41565640, Fig. 1]. The earlier two-hybrid study also detected the beta4–mu4 interaction [PMID:10436028]. This physical scaffold supports structural molecule activity independently of tepsin recruitment. Cytosol remains a measured soluble pool. The core locations describe the membrane-associated coat.

QuickGO places GO:0030674 under GO:0060090. The more specific term fits recruitment of the protein tepsin to the AP-4 assembly [PMID:26542808, PMID:26756312]. The mapped contacts differ from the Hook interactions mediated by mu4 [PMID:32073997, Fig. 3A].

## 2026-12-31 Binding evidence and the ClinGen decision

The [ClinGen curation instructions](../../../projects/CLINGEN_MENDELIAN.md#curation-instructions)
retain supported binding as KEEP_AS_NON_CORE when no more specific activity is established.
This project-specific rule supersedes the generic recommendation to remove uninformative
protein binding. The three beta4–ZNF576 interactions (Q9H609) have two-hybrid evidence
[PMID:25416956, PMID:31515488, PMID:32296183]. Their role in transport remains unknown.
These three retained rows trigger three protein_binding_policy warnings and give a computed
status of DRAFT.

For tepsin (Q96N21), HuRI identifies the binary pair [PMID:32296183] and BioPlex
recovers the coat association [PMID:33961781]. The screen quotations document the
methods. The reference assessments list the IntAct records for each pair.
Neither screen measures recruitment. The mapped interaction of the beta4 appendage
with a tepsin motif and the recruitment assay [PMID:26542808, abstract, final
results sentences] establish how beta4 links tepsin to AP-4 in cooperation with epsilon.
For the two screen annotations I applied the project instruction to the identified
partner together with that independent mechanistic evidence. All six tepsin rows
therefore propose GO:0030674 via MODIFY. The citation to the recruitment experiment
is essential to each interpretation.

I also checked the human GOA files for AP1B1, AP3B1, AP3B2 and AP5B1. None carries
GO:0005198. The beta4 proposal depends specifically on the resolved central scaffold
[PMID:41565640, Fig. 1]. The mouse sorting phenotype [PMID:18341993] does not
establish the structural mechanism.
