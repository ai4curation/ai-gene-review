# ACTN4 curation notes

Falcon deep research could not be generated locally because `just deep-research-falcon human ACTN4` failed with `agentapi not found in PATH`; this manual note records the evidence used for the review.

## Core actin function

- Honda et al. 1998 cloned human actinin-4 as a nonmuscle alpha-actinin isoform and showed direct binding to actin-agarose: "Immunoblot analysis with mAb NCC-Lu-632 revealed the retention of actinin-4 on actin-agarose beads" [PMID:9508771].
- The same paper localized actinin-4 to actin stress fibers and also to diffuse cytoplasmic and nuclear pools in epithelial cancer cell lines: "actinin-4 protein was colocalized with actin stress fibers and was dispersed in the cytoplasm and nucleus" [PMID:9508771].
- Menez et al. 2004 expressed wild-type human ACTN4 in lung carcinoma cells and reported that it stained the actin cytoskeleton and cell-surface ruffles, whereas a tumor-derived mutant remained cytoplasmic and lost the ability to promote migration [PMID:15048094].
- Ehrlicher et al. 2015 assayed cellular ACTN4 mechanics and found that the disease mutant K255E "roughly triples the wild-type binding affinity of ACTN4 to F-actin in cells" and increased cellular contractile stress in traction force microscopy [PMID:25918384].

## Nuclear coactivator activity

- Khurana et al. 2012 showed that ACTN4 binds RARA and potentiates RARA-dependent transcription; the LXXLL mutant lost both RARA and PPARG binding/coactivation, and the authors concluded that ACTN4 is a bona fide nuclear-receptor coactivator [PMID:22351778].
- Zhao et al. 2015 showed a separate nuclear coactivator role for canonical NF-kappaB. TNFalpha increased ACTN4 and p65 recruitment to IL-1 beta and IL-8 promoters, and ACTN4 knockdown reduced TNFalpha-mediated induction of NF-kappaB target genes [PMID:25411248].

## Peripheral interactions and locations

- Vallenius et al. 2000 showed that CLP-36/PDLIM1 uses its PDZ domain to associate with the spectrin-like repeats of nonmuscle alpha-actinin-1 and alpha-actinin-4 [PMID:10753915].
- Chen et al. 2006 identified actinin-4 in ZO-1 PDZ pulldowns and confirmed ZO-1/actinin-4 association by coimmunoprecipitation from cultured cells and tissues [PMID:16944923].
- Bois et al. 2005 structurally characterized vinculin binding to an alpha-helix in the fourth spectrin repeat of alpha-actinins [PMID:15988023].
- Kim et al. 2002 showed that the Ca2+-dependent inhibition of NHE3 needs an NHE3-E3KARP-alpha-actinin-4 complex; NHE3 is indirectly connected to ACTN4 through E3KARP [PMID:11948184].
- Jonson et al. 2007 isolated IGF2BP1/IMP1-containing mRNP granules; UniProt uses that paper to curate ACTN4 as part of an IGF2BP1-dependent mRNP granule complex [PMID:17289661; file:human/ACTN4/ACTN4-uniprot.txt].

## Over-annotations

- PAN binding is an in vitro interaction with puromycin aminonucleoside, a toxic adenosine analog used to induce nephrosis in animals, rather than an evolved nucleoside-binding activity [PMID:12411747].
- Pseudopodium and integrin-binding TAS rows from early neutrophil work predate the cloning of ACTN4 and describe alpha-actinin as a class rather than actinin-4 specifically [PMID:8104223; PMID:1629252].
- The SCN5A/Nav1.5 paper is principally an ACTN2 study: its abstract identifies alpha-actinin-2 as the channel partner, and ACTN4 appears only as a heterologous isoform tested for binding, with no ACTN4-specific channel trafficking or electrophysiology result [PMID:19943616].
- The PTHR11915 PAINT nodes for F-actin binding and actin-cytoskeleton organization are compatible with ACTN4, but the Z-disc and muscle-development node is dominated by muscle alpha-actinin evidence and over-propagates sarcomeric biology onto nonmuscle ACTN4.

## Force-dependent binding to F-actin

Mulla et al. measured binding between individual ACTN4 molecules and actin filaments in a cell-free assay [source: PMID:36008604 "To directly test this idea, we tethered single α-actinin-4 molecules to polystyrene beads via DNA handles, and probed their binding to fluorescently tagged actin filaments, which fully coated another set of beads (Figure 1c)."].

Wild-type ACTN4 stayed attached longest at intermediate force [source: PMID:36008604 "The bond lifetime for the wild type α-actinin-4 showed a load dependence consistent with catch bond behavior: short lifetimes at low loads, peaking at an intermediate load (around 4 pN), and decreasing for further increasing loads (Figure 1f, red data)."]. K255E reversed that force dependence over the low-to-intermediate range [source: PMID:36008604 "By contrast, the K255E point mutant showed slip bond behavior, with a lifetime higher than the wild type variant at low loads, consistent with the biochemical data (Figure 1e, and Extended Data Figure 1 and 2), and monotonically decreasing for increasing tensions (Figure 1f, blue data)."].

## ACTN4 and fibroblast spreading

Ehrlicher et al. compared fibroblasts from four human donors, two homozygous for wild-type ACTN4 and two heterozygous for K255E. Figure 3B measures spread area. The K255E cells covered roughly twice the area of the wild-type cells. K255E increases actin-binding affinity, so this comparison leaves the direction of wild-type regulation open. [Ehrlicher et al., Figure 3](https://doi.org/10.1073/pnas.1505652112)

Shao et al. followed mouse lung fibroblasts over time after plating on fibronectin. Actn4-depleted cells spread sooner, and re-expression of human wild-type ACTN4-eGFP slowed them to near-wild-type kinetics. Human ACTN1-eGFP also rescued spreading. The ACTN4 rescue supports GO:1900025 as a context-specific consequence of actin crosslinking. [Shao et al., Figure 2](https://doi.org/10.1371/journal.pone.0013921)
