# TGFBR1 manual PTHR23255 review notes

Provider deep-research calls for this batch failed before producing a provider report, so this file records manual source review of cached primary papers, Reactome records, UniProt function text and the PTHR23255 PAINT table. The seeded GOA rows were reviewed one row at a time from `TGFBR1-ai-review.yaml`; rows that differ only by PMID, Reactome event, GO_REF, evidence code or WITH/FROM partner were deliberately left as separate entries.

## Mechanistic boundary

PTHR23255 contains BMP, activin/nodal, AMH and TGF-beta receptor branches. The shared family-level assertion is a single-pass serine/threonine receptor kinase that acts in a ligand/type-I/type-II receptor complex at the plasma membrane. Ligand names were adjudicated at subfamily level: ACVR1/ALK2 and BMPR1B/ALK6 were treated as BMP-family receptors; ACVR1C/ALK7 as a nodal/activin type-I receptor; TGFBR1/ALK5 and TGFBR2 as the canonical type-I and type-II TGF-beta receptors.

## Source notes

- PAINT node PTN002758232 supports the broadly conserved plasma-membrane assertion across the family, while PTN000583675 supports broad signaling-receptor complex and receptor serine/threonine kinase assertions.
- The ACVR1C lineage has one PAINT IRD: PTN002758343 blocks GO:0048185 activin binding from PTN000583887 as of 2024-11-20. The current human ACVR1C seed has no GO:0048185 row, so the loss was recorded here and no exception row was needed.
- Bare GO:0005515 rows were removed under the project protein-binding policy. This is a removal of an uninformative generic term, not a rejection of every underlying interaction.
- Mouse ISS/IEA developmental transfers were left UNDECIDED where the exact donor experiment was outside the cached human primary-paper set. (Superseded: see the 2026-12-29 entry below.)

## Primary papers used most heavily

- PMID:9748228 separated ACVR1/ALK2 BMP7-SMAD1/5 signaling from activin-ALK4 signaling.
- PMID:18436533 measured BMP2/4 and BMP6/7 receptor usage in primary human mesenchymal stem cells.
- PMID:15150278, PMID:15531507 and PMID:21356369 support Nodal/ALK7 signaling in human trophoblast or ovarian-cell proliferation, apoptosis and migration contexts.
- PMID:19229295 and PMID:24098149 support GDF5/BMPR1B binding and signaling specificity.
- PMID:1333888, PMID:7852346, PMID:9311995, PMID:12015308, PMID:15761148 and PMID:25893292 support TGFBR1/TGFBR2 complex assembly, ligand binding, SMAD coupling, endoglin association, tight-junction signaling and membrane-raft regulation.

## TGFBR1-specific calls

- TGFBR1/ALK5 was treated as the canonical type-I TGF-beta receptor. Activin-specific PAINT rows inherited from the ALK4/ALK7 branch were marked as activin-branch over-annotation rather than projected onto ALK5.
- PMID:9311995 was used for direct TGFBR1-SMAD binding; the receptor-complex papers were not used as evidence for SMAD binding.
- Only contextual outputs with exact cached support, such as EMT/migration, membrane raft regulation, cholesterol response, and I-SMAD binding, were kept. Many proliferation, junction-disassembly, wound-healing, and broad transcriptional outputs were left `UNDECIDED`.

## 2026-12-29 update

The donor papers behind the propagated rows have since been cached and read. This supersedes the statements above that mouse ISS/IEA transfers, and many downstream-output rows, were left UNDECIDED. Current state, 237 rows: 93 ACCEPT, 72 KEEP_AS_NON_CORE, 34 REMOVE, 20 MODIFY, 12 MARK_AS_OVER_ANNOTATED, 4 TOO_GENERAL, 2 UNDECIDED.

- 2 rows remain UNDECIDED (0 of them ISS or Ensembl transfers): GO:0030307, GO:2001237.
- The GO:0001938 reason was re-grounded. The PMID:17250821 abstract is mixed on Alk5 and endothelial proliferation (Cyclin B2 and beta-catenin rise on Alk5 kinase inhibition, yet Alk5 and endoglin "both mediate endothelial cell proliferation in younger explants"); the MODIFY to GO:0001937 therefore leans on the knockout endothelial cells in PMID:11285230.
- PMID:9389648 does test the receptor: transfecting it into R-1B/L17 cells, which lack it, restores TGF-beta activation of the A3CAT reporter in the presence of FAST-1. The earlier suggestion of an upstream reference check was withdrawn.
