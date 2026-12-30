# FOXO4 notes

## Research status

Automated deep research was attempted with the Falcon provider and a Perplexity Lite
fallback on 2026-12-12, but neither provider was available in this worker environment.
The review below therefore uses the seeded GOA rows, the Swiss-Prot record, the generated
PANTHER phylogenetic extract, Reactome event summaries, and cached primary publications.

## Literature synthesis

FOXO4 is the AFX/Forkhead box O4 member of the FOXO subfamily. Its core activity is
sequence-specific DNA-binding transcription-factor activity through the conserved
forkhead/winged-helix DNA-binding domain; an NMR study reported the high-resolution
solution structure of "the DNA binding domain of AFX" and placed it in the small AFX/FKHR/
FKHRL1 FOXO subfamily [source: PMID:11352721 "we report the high-resolution NMR solution structure of the DNA binding domain of AFX"].

Like FOXO1 and FOXO3, FOXO4 is a signal-regulated transcription factor downstream of
PI3K/AKT. Kops et al. showed that protein kinase B phosphorylates AFX/FOXO4 and inhibits
its transcriptional activity, placing FOXO4 in the PI3K-dependent signaling route to the
nucleus [source: PMID:10217147 "protein kinase B phosphorylates AFX, a human orthologue of daf-16, both in vitro and in vivo"]. Mutation and localization work then mapped the
conserved PKB sites, with phospho-deficient FOXO4 mutants staying predominantly nuclear
and showing higher transcriptional activity [source: PMID:16272144 "FOXO4 proteins mutated at these two sites showed 3- to 5-fold higher transcriptional activity than that of the wild type"].

The best-supported direct human FOXO4 outputs are promoter binding and transcriptional
control. AFX/FOXO4 activates p27/Kip1 and blocks G1 cell-cycle progression
[source: PMID:10783894 "AFX transcriptionally activates p27kip1, resulting in increased protein levels"], Ral-dependent phosphorylation is required for AFX-mediated transcription and
G1 arrest [source: PMID:11689711 "inhibition of the Ral signaling pathway abolishes both AFX-mediated transcription and regulation of p27(Kip1)"], nuclear FOXO4 suppresses
hypoxia responses by down-regulating HIF-1 alpha [source: PMID:12761217 "Nuclear expression of FOXO4 results in the suppression of various responses to hypoxia"], and FOXO4 regulates
PSMD11 expression to increase proteasome activity in human embryonic stem cells
[source: PMID:22972301 "FOXO4 ... regulates proteasome activity by modulating the expression of PSMD11 in hESCs"].

FOXO4 also receives stress-regulated cofactor and post-translational inputs rather than
acting as an unmodified constitutive activator. CBP acetylates FOXO factors and SIRT1
deacetylates them after peroxide stress [source: PMID:15126506 "Binding of CBP and acetylation are induced after treatment of cells with peroxide stress"], beta-catenin binds FOXO and
enhances FOXO activity under oxidative stress [source: PMID:15905404 "beta-Catenin binds directly to FOXO and enhances FOXO transcriptional activity in mammalian cells"], and
USP7 interacts with and deubiquitinates FOXO after oxidative stress to tune transcription
of endogenous promoters [source: PMID:16964248 "USP7/HAUSP ... interacts with and deubiquitinates FOXO in response to oxidative stress"].

Several GOA rows describe real but contextual FOXO4 phenotypes. FOXO4 represses smooth
muscle differentiation through myocardin/SRF binding [source: PMID:16054032 "Foxo4 represses SMC differentiation by interacting with and inhibiting the activity of myocardin"], but
that is a tissue-context output of the same transcription-factor activity. The HIF1A/VEGF
paper supports FOXO4-dependent repression of hypoxia-inducible genes, not a direct evolved
role in angiogenesis. The PSMD11 paper supports a requirement for FOXO4 in a specific
human embryonic stem-cell differentiation assay, but stem-cell differentiation is again
a downstream context rather than the molecular role of FOXO4 itself.

The Ensembl-propagated rat terms for smooth-muscle migration, nutrient response, and
water-immersion restraint stress should not be elevated to core human FOXO4 biology. They
come through a rat FOXO4 orthology projection; the direct human evidence reviewed here
supports FOXO4 as an AKT-regulated forkhead transcription factor and myocardin repressor,
not as a conserved effector of the whole-organism water-immersion restraint-stress paradigm.
