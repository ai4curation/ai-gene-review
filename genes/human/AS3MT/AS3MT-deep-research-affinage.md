---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/AS3MT
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9HBK9
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 22
citation_count: 22
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for AS3MT (human)

## Current model (mechanistic narrative)

AS3MT is an S-adenosylmethionine (SAM)-dependent arsenite methyltransferase that catalyzes the central biotransformation step in human inorganic arsenic metabolism, transferring methyl groups from SAM onto arsenic-glutathione conjugates such as arsenic triglutathione and monomethylarsonic diglutathione rather than onto free trivalent arsenicals [PMID:15526190]. Catalysis depends on cellular reductant systems (thioredoxin/thioredoxin reductase/NADPH or glutaredoxin/GSH), with glutathione enhancing but not substituting for these systems [PMID:15025511], and proceeds through a set of four conserved cysteines in which Cys156/Cys206 form the As(III) binding site and Cys32/Cys61 form a disulfide bond required for the first methylation, generating an enzyme-bound MMA(III) intermediate that is retained until a second methylation produces DMA(III) [PMID:25325836]. The enzyme also undergoes automethylation of conserved cysteines (Cys33/Cys62) from SAM, a modification antagonized by arsenite and consistent with a catalytically competent conformation [PMID:35244730]. AS3MT is the major arsenic-methylating activity in human hepatic cells [PMID:16841956] and the primary genetic locus determining the human-specific pattern of arsenic metabolism [PMID:32779937], and numerous coding polymorphisms (e.g. T306I, M287T, A173W) shift activity, substrate affinity, and protein stability [PMID:16407288, PMID:28537708]. Through its methylated metabolites, AS3MT drives toxicologically important phenotypes: ROS production and atherosclerosis in vivo [PMID:28728140], arsenic genotoxicity preceding cellular transformation [PMID:33141059], and accumulation of dimethylated arsenicals with increased cytotoxicity [PMID:21537954]. By consuming SAM during arsenic metabolism, AS3MT indirectly depletes the methyl pool, causing histone/LINE1 hypomethylation and impaired spermatogenesis [PMID:36064055] and loss of m6A-dependent miR-142-5p maturation that derepresses SREBP1 to promote hepatic steatosis [PMID:37301390]. Independently of catalysis, a human-specific splice isoform AS3MTd2d3 that lacks methyltransferase activity localizes to the centrosome, disrupts mitotic spindle orientation in cortical neural stem cells via NPM1, and perturbs cortical cell-fate decisions, linking AS3MT to schizophrenia risk [PMID:27158905, PMID:40153497].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein, GO:0140098 catalytic activity, acting on RNA
- **localization:** GO:0005829 cytosol, GO:0005815 microtubule organizing center
- **pathway (Reactome):** R-HSA-1430728 Metabolism, R-HSA-1266738 Developmental Biology, R-HSA-1643685 Disease
- **partners:** NLRP3, METTL14, NPM1, C-FOS
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2004 | High | Human recombinant AS3MT (Cyt19) catalyzes methyl group transfer from S-adenosyl-L-methionine (SAM) to arsenic-glutathione complexes (arsenic triglutathione, ATG, and monomethylarsonic diglutathione, MADG) rather than to free inorganic arsenite or MMA(III). ATG and MADG are the preferred substrates, and the pathway proceeds via glutathione conjugates rather than free trivalent arsenicals. | PMID:15526190 | Archives of toxicology |
| 2004 | High | Recombinant rat Cyt19 (AS3MT orthologue) requires reductant systems (thioredoxin/thioredoxin reductase/NADPH, glutaredoxin/GSH/glutathione reductase/NADPH, or lipoic acid/thioredoxin reductase/NADPH) to support arsenite methylation. Glutathione alone is insufficient but enhances activity in combination with other reductants. Aurothioglucose (thioredoxin reductase inhibitor) reduces AS3MT activity in thioredoxin-supported reactions. | PMID:15025511 | Chemical research in toxicology |
| 2006 | High | AS3MT pharmacogenetic variants alter enzyme activity: the A173W allozyme shows ~31% of wild-type activity and ~20% of wild-type protein level; the M287T allozyme shows ~350% of wild-type activity; the T306I allozyme shows ~5% of wild-type activity. Apparent Km values for SAM and arsenite differ among allozymes, indicating distinct kinetic consequences of each variant. | PMID:16407288 | The Journal of biological chemistry |
| 2006 | High | shRNA knockdown of AS3MT in HepG2 cells reduces AS3MT mRNA and protein by ~83-88% and decreases cellular iAs methylation capacity by ~70%, establishing AS3MT as the major but not sole arsenic methylating enzyme in human hepatic cells. | PMID:16841956 | Chemical research in toxicology |
| 2014 | High | Human AS3MT (hAS3MT) uses four conserved cysteines for catalysis: Cys156 and Cys206 form the As(III) binding site, while Cys32 and Cys61 form a disulfide bond required for initial iAs(III) methylation but not for MMA(III) methylation. Non-conserved cysteines (Cys72, Cys85, Cys250) are dispensable for activity. The first methylation product MMA(III) remains enzyme-bound until it is methylated a second time to DMA(III), and As(GS)3 binds faster than free inorganic As(III). | PMID:25325836 | Chemical research in toxicology |
| 2015 | Medium | Ten novel non-competitive small molecule inhibitors of hAS3MT were identified. In silico docking against an AS3MT orthologue crystal structure suggests they bind in a cleft between domains distant from the As(III) and SAM binding sites, indicating the presence of an allosteric regulatory site. | PMID:26577531 | Chemical research in toxicology |
| 2017 | High | Five additional rare exonic variants in hAS3MT (H51R, C61W, I136T, W203C, R251H), together with three previously identified variants (R173W, M287T, T306I), each reduce enzyme activity through decreased substrate affinity, lower catalytic rate, or reduced protein stability, as determined by purification and kinetic characterization of each polymorphic enzyme. | PMID:28537708 | Chemical research in toxicology |
| 2017 | High | AS3MT is required for arsenic-induced reactive oxygen species production and promotion of atherosclerosis in vivo. Using AS3MT/apoE double knockout mice, arsenic biotransformation by AS3MT (producing methylated arsenicals) was shown to be necessary for proatherogenic effects of inorganic arsenite. AS3MT is expressed and functional in multiple plaque-resident cell types, and bone marrow transplantation studies indicated that AS3MT activity in extrahepatic tissues is required for arsenic-enhanced atherosclerosis. | PMID:28728140 | Environmental health perspectives |
| 2020 | High | Humanization of the mouse As3mt/Borcs7 locus with human AS3MT/BORCS7 confers a human-like pattern of iAs metabolism, with less efficient iAs methylation and tissue/urinary profiles resembling humans. The humanized mice express both full-length AS3MT (catalytically active for iAs methylation) and the human-specific AS3MTd2d3 splicing variant. This establishes AS3MT as the primary genetic locus responsible for the unique pattern of iAs metabolism in humans. | PMID:32779937 | Environmental health perspectives |
| 2022 | High | AS3MT undergoes automethylation on cysteine residues (specifically C33 and C62 identified by Flag-AS3MT immunoprecipitation coupled to MS/MS in vivo) in the absence of iAs, forming S-methylcysteines from SAM. This automethylation is enhanced by GSH and DTT, is decreased upon addition of iAs, and site-directed mutagenesis showed that three of the four conserved cysteines are required. Automethylated AS3MT retains the ability to methylate iAs in vitro, suggesting automethylation represents an active enzyme conformation. | PMID:35244730 | Archives of toxicology |
| 2022 | Medium | AS3MT interacts physically with NLRP3 to activate the inflammasome during arsenic-induced hepatic insulin resistance. AS3MT also strengthens the association of METTL14 methyltransferase with NLRP3 mRNA, stabilizing m6A-modified NLRP3 mRNA and thereby increasing NLRP3 protein levels. This reveals a non-catalytic post-transcriptional function of AS3MT. | PMID:35226250 | Cell biology and toxicology |
| 2022 | Medium | AS3MT-mediated consumption of SAM during arsenic exposure reduces available SAM for DNA and histone methylation, leading to hypomethylation of histones and LINE1 elements, elevated LINE1 expression, defective DSB repair, and meiotic arrest causing germ cell apoptosis and impaired spermatogenesis. AS3MT knockdown (shRNA) or heterozygous As3mt mice show reduced spermatogenic impairment; SAM or folic acid/vitamin B12 supplementation rescues the phenotype. | PMID:36064055 | Environmental pollution |
| 2023 | Medium | AS3MT consumes SAM during arsenic metabolism, depleting SAM available for m6A modification of pre-miR-142. Reduced m6A blocks maturation of miR-142-5p, which targets SREBP1. Loss of miR-142-5p-mediated repression elevates SREBP1 and lipogenic genes, causing hepatic lipid accumulation (NAFLD). AS3MT deficiency or SAM/folate/vitamin B12 supplementation blocks this pathway. | PMID:37301390 | The Science of the total environment |
| 2021 | Medium | The transcriptional core promoter of human AS3MT contains a GC box bound by the stress-related transcription factor Sp1, indicating that Sp1 is involved in tissue/cell-type specific regulation of AS3MT gene expression. Luciferase reporter assays defined the minimal promoter region. | PMID:33956289 | Cell biology and toxicology |
| 2011 | Medium | Overexpression of human AS3MT in T-REx-CHO cells (tet-inducible) results in accumulation of dimethylated arsenicals as the predominant metabolite and increased cytotoxicity compared to cells without AS3MT expression. AS3MT expression enhances cellular arsenic retention and susceptibility to arsenite toxicity. | PMID:21537954 | Archives of toxicology |
| 2016 | Medium | A human-specific AS3MT isoform (AS3MTd2d3), lacking exons 2 and 3, does not possess arsenite methyltransferase activity. Its expression in the brain is increased by schizophrenia risk alleles spanning a VNTR in exon 1 of AS3MT, which predicts promoter activity in luciferase assays and is associated with DNA methylation within the AS3MT gene. AS3MTd2d3 is upregulated during human stem cell differentiation toward neuronal fates. | PMID:27158905 | Nature medicine |
| 2022 | Medium | CRISPR-Cas9 knockout of AS3MT in SH-SY5Y neuronal cells leads to significant changes in gene expression in pathways associated with neuronal development, inflammation, extracellular matrix formation, and RNA processing, including dysregulation of other schizophrenia-implicated genes. No morphological changes in cell size or neurite length were detected after neuronal differentiation. | PMID:35719055 | American journal of medical genetics. Part B, Neuropsychiatric genetics |
| 2025 | High | The schizophrenia-associated AS3MTd2d3 isoform localizes to the centrosome, disrupting mitotic spindle orientation and differentiation of cortical neural stem cells in the developing neocortex and in organoids. This is mediated in part through NPM1 (Nucleophosmin 1). Transgenic mice ectopically expressing AS3MTd2d3 in cortical neural stem cells exhibit enlarged ventricles, deficits in sensorimotor gating and sociability, cell fate imbalances, and altered excitatory neuron composition. Hydrophobic residues exposed in AS3MTd2d3 (absent in full-length AS3MT due to alternative splicing) are critical for this pathogenic function. | PMID:40153497 | Science advances |
| 2021 | Medium | In single-molecule in situ hybridization of human dorsolateral prefrontal cortex, pan-AS3MT transcripts are preferentially expressed in GABAergic neurons rather than glutamatergic neurons, and this cell-type specificity is shared with the schizophrenia risk-associated AS3MTd2d3 splice variant. | PMID:33649454 | Molecular psychiatry |
| 2006 | Medium | AS3MT (Cyt19) mRNA and protein are expressed at highest levels in rat liver compared to other tissues, with intermediate expression in heart and testis. Arsenic methylation activity (production of methylated arsenicals) is detected in liver cytosol. | PMID:21783745 | Environmental toxicology and pharmacology |
| 2020 | Medium | AS3MT knockdown in mouse embryonic fibroblasts (MEF) by shRNA before arsenic-induced transformation reduces DNA damage, and As3mt expression increases in parallel with DNA damage prior to transformation. This establishes As3mt as contributing to the genotoxic effects of arsenic upstream of cellular transformation. | PMID:33141059 | Toxicology and applied pharmacology |
| 2022 | Medium | AS3MT specifically binds to c-Fos protein, inhibiting c-Fos/c-Jun complex formation. siRNA-mediated knockdown of AS3MT enhances phosphorylation of Ser392 of p53 by upregulating p38 MAPK expression, activating p53 signaling and its downstream targets (p21, Fas, PUMA, Bax), resulting in inhibited proliferation and promoted apoptosis in arsenic-exposed lung cells. | PMID:36399430 | Environmental toxicology |

## Citations

- PMID:15025511
- PMID:15526190
- PMID:16407288
- PMID:16841956
- PMID:21537954
- PMID:21783745
- PMID:25325836
- PMID:26577531
- PMID:27158905
- PMID:28537708
- PMID:28728140
- PMID:32779937
- PMID:33141059
- PMID:33649454
- PMID:33956289
- PMID:35226250
- PMID:35244730
- PMID:35719055
- PMID:36064055
- PMID:36399430
- PMID:37301390
- PMID:40153497
