# JAG2 (human, Q9Y219) review notes

## Identity
- Protein jagged-2; Serrate/Jagged-class DSL ligand, single-pass type I membrane protein.
- PANTHER classification disagreement: UniProt DR gives PTHR12916:SF12, while the PANTHER 19 tree/phylo placement and the PTHR24044 family review place JAG2 in PTHR24044:SF421, the Notch ligand family. The module therefore lists JAG2 under PTHR24044 with JAG1, and `interpro/panther/panther-members-overrides.tsv` records Q9Y219 -> PTHR24044:SF421 (as for DLL1/DLL4) so the member index follows the tree; the UniProt value is rejected as an HMM best-hit.
- IBA: Notch binding from PTN002371879; JAG2 is itself a seed (see JAG2-phylo.yaml).

## Key findings
- Human JAG2 activates Notch1 in trans [source: PMID:9315665 "Coculture of fibroblasts expressing human Jagged2 with murine C2C12 myoblasts inhibited myogenic differentiation, accompanied by increased Notch1 and the appearance of a novel 115-kDa Notch1 fragment."].
- Mouse Jag2 deletion increases cochlear hair cells [source: PMID:10080181 "genetic deletion of Jag2 results in a significant increase in sensory hair cells, presumably as a result of a decrease in Notch activation."].
- Thymic expression in stromal cells and thymocytes [source: PMID:10383933 "while Jagged2 is expressed in both stromal cells and thymocytes, Jagged1 expression is restricted to stromal cells."].
- Biallelic variants cause limb-girdle muscular dystrophy (PMID:33861953, cached in this PR); no muscle-specific GO process row was added from disease association alone.

## Decisions
- Core: receptor ligand activity (NEW, IDA PMID:9315665, human protein assayed), plasma membrane, Notch signaling pathway.
- Notch binding and growth factor activity MODIFY to receptor ligand activity, following JAG1/DLL4.
- Bare protein binding (GFI1B, VASN x2) REMOVE as uninformative, not as false interactions.
- Developmental contexts (auditory fate, spermatogenesis, T-cell, proliferation) KEEP_AS_NON_CORE; thymic T cell selection MARK_AS_OVER_ANNOTATED as a judgement call for full-text checking.
- General terms membrane, cell communication and cell differentiation are TOO_GENERAL (true but uninformative beside the plasma membrane, Notch signaling pathway and specific fate rows), following DLL4 and the 2026-11-14 ruling rather than the pre-ruling JAG1 phrasing.
- No deep-research file was generated for this review; calls rest on the fetched GOA set, UniProt record, phylo file and cached primary abstracts listed in the review references.
