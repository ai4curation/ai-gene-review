# TESK2 curation notes

Deep research from the external providers was not available for this batch; this review was built from the cached GOA/UniProt records, the PANTHER PAINT placement for PTHR46485, Reactome event summaries, and primary PubMed caches fetched with `just fetch-pmid`.

TESK2 was first cloned as a TESK1/LIMK-related kinase whose mRNA is enriched in testis and prostate; the cloning paper inferred a spermatogenesis role from expression in developing rat testis and round spermatids [PMID:10512679]. The subsequent biochemical paper showed that TESK2, like TESK1, phosphorylates cofilin specifically at Ser-3 and induces actin stress fibers and focal adhesions [PMID:11418599]. The cofilin Ser-3 kinase activity and actin cytoskeleton organization are therefore the defensible core assertions.

TESK2 is experimentally nuclear in HeLa-cell expression assays: wild-type TESK2 was mainly nuclear, kinase-inactive TESK2 redistributed to the cytoplasm, and a C-terminal deletion hyperactivated the kinase and perturbed both cytoplasmic actin and nuclei [PMID:11418599]. The existing nucleus/nucleoplasm rows can be kept if supported by direct localization or the human-protein-atlas GO_REF rows; the ancestral cytoplasm IBA is plausible for the family but direct TESK2 localization points mainly to the nucleus.

The focal-adhesion and spermatogenesis GO rows are orthology/expression inferences rather than direct human functional assays. They are plausible for a TESK2 cofilin kinase, but they should remain non-core unless a row's evidence directly demonstrates the process.

## 2026-12-01 AI review follow-up

- Addressed the first AI review round by tightening action/reason consistency, rechecking exact primary-paper or curated UniProt support for rows touched in the review, and avoiding directional ciliogenesis claims where the cached PMID:25849865 abstract does not state the specific direction or localization step.
