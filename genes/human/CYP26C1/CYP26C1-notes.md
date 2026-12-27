# CYP26C1 curation notes

## Evidence corpus

Deep research through the configured Perplexity provider was attempted for CYP26A1 on 2026-12-12 and failed because the wrapper reported that only `claude_code` was available. I used the same manual CYP26 evidence corpus for CYP26C1: the fetched UniProt record, fetched GOA rows, PAINT phylogeny, Reactome records, and the cached primary publications.

## Row-level interpretation

PMID:14532297 cloned CYP26C1 and showed that transiently transfected cells expressing CYP26C1 converted all-trans-RA to polar metabolites like CYP26A1 and CYP26B1. Its competition experiments reported all-trans-RA as the preferred substrate while also showing that CYP26C1 recognizes and metabolizes 9-cis-RA, distinguishing it from CYP26A1 and CYP26B1. These data support retinoic acid binding, retinoic acid 4-hydroxylase activity, retinoic acid catabolism and the Reactome 9-cis-RA branch.

UniProt lists CYP26C1 as a membrane, single-pass membrane protein rather than as endoplasmic reticulum membrane specifically. The Reactome source rows do supply the ER membrane. Reactome R-HSA-211923, R-HSA-5362525 and R-HSA-5602050 list GO:0005789 endoplasmic reticulum membrane as their reaction compartment in the ContentService query payload cached in CYP26C1-reactome-contentservice.yaml. Reactome R-HSA-212007 does too. The ContentService participant lookup for R-HSA-212007 returned a DefinedSet displayed as `CYP26A1,B1,C1 [endoplasmic reticulum membrane]` with UniProt reference entities Q6V0L0, Q9NR63 and O43174; therefore the event participant set includes CYP26C1 despite the stale event display name and summary. R-HSA-211923 also reports the catalyst activity as `retinoic acid 4-hydroxylase activity of CYP26C1 [endoplasmic reticulum membrane]`, and R-HSA-5362525 reports `retinoic acid 4-hydroxylase activity of CYP26A1,B1,C1 [endoplasmic reticulum membrane]`.

The GO:0016020 membrane row is kept as too general because the review retains endoplasmic reticulum membrane rows for the CYP26C1 Reactome events.

Mouse Cyp26c1 developmental rows for CNS development, anterior/posterior pattern specification and neural crest development are plausible outputs of local RA catabolism and are retained as non-core. The organelle fusion ISS row is removed: it is far from the demonstrated CYP26C1 retinoic-acid-catabolism mechanism and the human CYP26C1 paper does not support an organelle-fusion role.
