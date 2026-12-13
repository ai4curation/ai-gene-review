# CYP26B1 curation notes

## Evidence corpus

Deep research through the configured Perplexity provider was attempted for CYP26A1 on 2026-12-12 and failed because the wrapper reported that only `claude_code` was available. I used the same manual CYP26 evidence corpus for CYP26B1: the fetched UniProt record, fetched GOA rows, PAINT phylogeny, Reactome records, and the cached primary publications.

## Row-level interpretation

CYP26B1/P450RAI-2 hydroxylates all-trans retinoic acid. PMID:10823918 identified the human enzyme and states in its abstract that transiently transfected P450RAI-2 converted all-trans-RA to 4-oxo-, 4-OH- and 18-OH-all-trans-RA. PMID:22020119 compared CYP26A1 and CYP26B1 as recombinant enzymes and found the same primary and sequential all-trans-RA metabolites, with CYP26B1 showing a lower Km and lower Vmax than CYP26A1 for 4-OH-RA formation. These data support the retinoic acid binding, retinoic acid 4-hydroxylase, all-trans retinoic acid 18-hydroxylase and retinoic acid catabolic process rows.

PMID:22019272 identified human CYP26B1 mutations that impair localized retinoic-acid degradation and cause skeletal and craniofacial anomalies. The same paper uses inhibitor-treated mouse embryos and cyp26b1 mutant zebrafish to connect elevated retinoic acid with endochondral fusions and craniosynostosis-related osteoblast defects. This supports bone morphogenesis and other developmental-context rows as real but downstream of RA catabolism rather than as independent core functions.

PMID:26937021 showed CYP26B1 oxidation of tazarotenic acid. That xenobiotic substrate is kept as a supported secondary activity.

PMID:22899867 is cached as abstract-only and its abstract covers human gonadal expression of meiotic regulators, but it does not mention cytoplasm or a CYP26B1 localization assay. The GO:0005737 cytoplasm row is still too general because the review accepts the more specific ER-membrane location that GO places under cytoplasm.

The PMID:32814053 JPH3 interaction is a bare protein-binding IPI from a large yeast two-hybrid interactome; it does not define CYP26B1 function and is removed under the project protein-binding policy.

The GO_REF:0000107 kidney-development row is an Ensembl transfer from rat Cyp26b1; this CYP26B1 evidence corpus did not identify human CYP26B1 literature supporting a direct kidney-development annotation.

The GO_REF:0000107 tongue-development rows are Ensembl transfers from mouse Cyp26b1; this CYP26B1 evidence corpus supports skeletal and craniofacial effects but did not identify tongue-specific human CYP26B1 support.
