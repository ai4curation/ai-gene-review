# CYP26A1 curation notes

## Evidence corpus

Deep research through the configured Perplexity provider was attempted on 2026-12-12, but the wrapper reported that only `claude_code` was available. I proceeded with a manual evidence corpus from the fetched UniProt record, fetched GOA rows, cached PAINT/phylogeny files, Reactome events, the existing retinoic acid metabolism module, and the cached primary publications already cited by UniProt/GOA.

## Row-level interpretation

CYP26A1 is the high-capacity, atRA-inducible CYP26 paralog. PMID:9228017 cloned hP450RAI/CYP26A1 and states that it generates `4-OH-RA, 4-oxo-RA, and 18-OH-RA`; PMID:9716180 found that the human CYP26 cDNA in RA-sensitive T-47D cells was identical to hCYP26 and that its hydroxylation activity was highly specific for all-trans-RA; and PMID:22020119 measured recombinant CYP26A1 and CYP26B1 side by side and found that both formed the same primary and sequential all-trans-RA metabolites. These data support accepting retinoic acid binding, retinoic acid 4-hydroxylase activity, all-trans retinoic acid 4- and 18-hydroxylase activity where present, and retinoic acid catabolic process as the core CYP26A1 function.

GO:0004497 monooxygenase activity, GO:0016705 paired-donor oxidoreductase activity and GO:0016709 NAD(P)H-dependent paired-donor oxidoreductase activity describe generic cytochrome P450 chemistry; they are true for CYP26A1, but too general once the review accepts retinoic-acid 4- and 18-hydroxylase activities. GO:0019825 oxygen binding is also broad but is not an ancestor of the accepted hydroxylase terms, so it is kept as over-annotated rather than too general. The GO:0005506 iron ion binding and GO:0020037 heme binding rows are retained because the conserved heme iron is the P450 redox center.

Reactome R-HSA-211916 covers vitamins generally, while the CYP26-specific events cover retinoic acid catabolism. The GO:0006766 vitamin metabolic process row is therefore too general once GO:0034653 retinoic acid catabolic process is accepted. The same reasoning applies to GO:0042573 retinoic acid metabolic process rows: CYP26A1 executes the catabolic arm.

PMID:26937021 showed that tazarotenic acid is oxidatively metabolized by recombinant CYP26A1 and CYP26B1. Tazarotenic acid is an exogenous retinoid drug, so GO:0006805 xenobiotic metabolic process is real but non-core.

The PANTHER PTN002386488 node transfers both retinoic acid catabolism and central nervous system development within the CYP26 vertebrate clade. Retinoic acid catabolism is the core conserved chemistry. Central nervous system development is a downstream developmental output of local RA clearance; it is kept as non-core.

The GO_REF:0000107 kidney-development row is an Ensembl transfer from rat Cyp26a1; this CYP26A1 evidence corpus did not identify human CYP26A1 literature supporting a direct kidney-development annotation.
