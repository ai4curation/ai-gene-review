# CMP phosphorylation in Iowa II pyrimidine salvage

Rechecked 2027-01-01 09:09 UTC on a branch from main at `687e3a17db2974a28e6e49bab90d66d10f33c2c5`. Session history is `history/modules/pyrimidine_salvage/2027-01-01T090751Z-codex-e4dc06.yaml`.

- UniProt Q5CSD7 lists IPR006266 and the PTHR23359 family. The archived PANTHER v20 SF206 assignment is for Q8I231 (PF3D7_0111500). The cgd1_3140 gene review supports UMP kinase activity and leaves CMP phosphorylation unresolved.
- Taweechai et al. assayed PfUCK-Δ23 with ATP as donor. The purified enzyme preferred CMP and UMP over dCMP. Both Results quotations match the signed excerpts. The assay establishes substrate use in this construct. The source of intracellular CMP and substrate preference of Iowa II Q5CSD7 are separate questions. [Primary substrate assay](https://pubmed.ncbi.nlm.nih.gov/41004222/)
- The participant selector displays the annotated GO:0036430 activity. Running both conformance checkers with and without that selector field returned the same single GO:0036430 use in each checker. PANTHER names SF206 UMP-CMP KINASE. Other subfamilies of PTHR23359 include SF22 (ADENYLATE KINASE) and SF58 (ADENYLATE KINASE 4, MITOCHONDRIAL). The module records the Iowa II candidate in an open biological knowledge gap. Its provenance quotes the completed Iowa II review on the open question of CDP formation.
- `just validate CRYPI cgd1_3140` passed in strict term mode. The merge-base family check found no affected family reviews. History validation and module rendering passed. Module validation reproduced the 3 warnings on main. All 41 module quotes verified.

| Artifact | SHA-256 |
| --- | --- |
| Module | `8726d18c5486807014ca8c3763cf954c4f756535d29d5977e4d643a763816672` |
| final-module | `38a33e2dba17efca97bea75965cfe99a1691896859b7783c69ee5e8b2ab4dc4b` |
| gene-validation | `ed12d3178b1d2f35219149e0e5ac65558b802157aa0fbebab9a0c260d6b19126` |
| quotes | `288bc8d6f19948185fe34b02e1f3cfc706155a43e6e4910e6f0fb29d418d6c35` |
