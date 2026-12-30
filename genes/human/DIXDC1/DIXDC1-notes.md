# DIXDC1 manual evidence notes

Manual review performed 2026-12-12 after the local deep-research provider was unavailable; evidence was read from the cached GOA, UniProt, PAINT, and PMID records.

- DIXDC1 is a DIX-domain scaffold in the DIXIN subfamily of PTHR10878; it lacks the DVL PDZ/DEP architecture and does not inherit the DVL-branch frizzled-binding IBD.
- GO:0005515 protein binding rows are removed under the project protein-binding policy; the removals do not dispute the physical interaction evidence.
- PTHR10878 places `canonical Wnt signaling pathway` and `cytosol` at the family root PTN000093945; DIXDC1 is an explicit seed for both root assertions.
- PMID:21189423 showed that Ccd1/DIXDC1 up-regulates canonical Wnt signaling by controlling DVL DIX-domain polymer size. [source: PMID:21189423 "Here we show that Ccd1 up-regulates canonical Wnt signaling via acting synergistically with Dvl."] (PMID:21189423:)
- PMID:16814745 showed that long DIXDC1 localizes to actin stress fibers and focal adhesions and directly binds filamentous actin. [source: PMID:16814745 "l-DIXDC1 can directly bind to filamentous actin both in vitro and in vivo"] (PMID:16814745:)
- PMID:19375513 showed endogenous DIXDC1 colocalized with gamma-tubulin at centrosomes in HEK293 cells and co-immunoprecipitated with gamma-tubulin. [source: PMID:19375513 "endogenous DIXDC1 was also co-localized with gamma-tubulin at the centrosomes in HEK293 cells."] (PMID:19375513:)
- The GO:0005737 cytoplasm rows are too general for DIXDC1 because this review keeps the more specific GO:0005829 cytosol, GO:0001725 stress fiber, GO:0005925 focal adhesion, and GO:0005813 centrosome locations.
- The GO:0016055 Wnt signaling pathway row is too general for DIXDC1 because this review keeps the more specific GO:0060070 canonical Wnt signaling pathway assertion.
- Mouse Dixdc1 Ensembl-propagated GO:0021795, GO:0021799, GO:0021846, GO:0021869, GO:0030177, GO:0045665, and GO:0070507 rows are kept as non-core because they represent neurodevelopmental outputs of DIXDC1/Ccd1 signaling rather than the direct actin, gamma-tubulin, or canonical-Wnt scaffold functions.
- Mouse Dixdc1 SynGO-propagated GO:0098794, GO:0098885, and GO:0098978 rows are kept as non-core because they represent postsynaptic contexts of DIXDC1/Ccd1 actin remodeling rather than the direct actin, gamma-tubulin, or canonical-Wnt scaffold functions.
