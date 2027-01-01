# CAP2 notes

## 2026-12-06 family review

CAP2 is the CAP1 paralog in PTHR10652. The core human claim is actin-filament turnover: the UniProt record curates `FUNCTION: Involved in the regulation of actin polymerization.`, and the patient splice variant in PMID:30518548 reduced CAP2 protein in fibroblasts and showed that "the mutation affects the kinetics of repolymerization of actin in patient fibroblasts." PMID:34862840 independently described neonatal cardiomyopathy with a homozygous CAP2 frameshift and reports that the pathogenic variant "appears to cause loss of both CAP2 protein and mRNA."

The historical PMID:7962207 rows are heterologous yeast-complementation results. That paper cloned human CAP2 and found that "Expression of either human CAP or CAP2 in S. cerevisiae cap- strains suppresses phenotypes associated with deletion of the C-terminal domain of CAP, but does not restore hyper-activation of adenylyl cyclase by RAS2val19." In S. pombe, "expression of human CAP, but not CAP2, suppresses the propensity to sporulate due to deletion of the N-terminal domain of CAP in S. pombe." Those statements support conservation of the C-terminal actin/morphology module, but not a CAP2 adenylate-cyclase function or a mammalian cell-polarity process.

PTHR10652:SF2 is the official CAP2 subfamily. Human CAP2 sits under PTN008950125, the Tetrapoda node inside the vertebrate CAP2 branch; a PAINT `ADD_IRD` there would stop the yeast-seeded `GO:0008179` adenylate cyclase binding projection from reaching human CAP2.

The Ensembl postsynaptic-density and presynaptic-actin rows come from mouse Cap2. CAP2 is a real actin regulator, but the human papers checked here establish cardiac/muscle and patient-fibroblast actin phenotypes rather than a human presynaptic role, so those rows are left `UNDECIDED`.
