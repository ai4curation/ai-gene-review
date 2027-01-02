---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/CCKAR
affinage_run_date: 2026-06-09T22:57:17
uniprot_accession: P32238
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 15
citation_count: 15
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for CCKAR (human)

## Current model (mechanistic narrative)

CCKAR (CCK1R) is a G protein-coupled receptor for sulfated cholecystokinin peptides that integrates gut-derived hormonal signals into the control of digestion, metabolism, and behavior [PMID:33260332, PMID:36436379]. It is selectively activated by sulfated CCK-8 but not by CCK-4, a ligand-selectivity profile that distinguishes it from CCK2R [PMID:36436379]. Peripherally, CCKAR drives gallbladder contraction and emptying and restrains intestinal cholesterol absorption by promoting small intestinal transit; genetic loss in mice causes biliary sludge, microlithiasis, and enhanced cholesterol cholelithogenesis, identifying Cckar as the gallstone susceptibility locus Lith13 [PMID:33260332]. CCKAR is also essential for pancreatic regeneration and for normal glucose and insulin homeostasis: complete loss of the receptor in OLETF rats produces a NIDDM-like phenotype with hyperglycemia, hyperinsulinemia, and obesity [PMID:9332364, PMID:12889510]. Centrally and in vagal afferents, CCKAR signaling mediates satiety: it is required for the food-intake-reducing effects of CCK at both vagal afferents and the NTS, where blockade attenuates feeding suppression and c-Fos activation in NTS, arcuate, and paraventricular nuclei [PMID:12678836, PMID:24564397]. CCKAR-expressing neuronal populations control discrete behaviors — VMHvl CCKAR neurons govern reproductive-state-dependent female sexual behavior [PMID:35896109], and mPOA GABAergic CCKAR neurons mediate chronic-stress-induced anxiety and aggression through increased neuronal excitability [PMID:40933818]. Receptor function is modulated by membrane environment and allosteric ligands: cholesterol selectively impairs CCK1R activity through a Y140-dependent site [PMID:26138469], while a positive allosteric modulator enhances CCK binding by slowing hormone off-rate at a Thr211-containing site without triggering internalization [PMID:34950108]. In tumor cells, CCKAR signals through an AKT pathway to sustain collagen production [PMID:41052334].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060089 molecular transducer activity, GO:0048018 receptor ligand activity
- **localization:** GO:0005886 plasma membrane, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-162582 Signal Transduction, R-HSA-112316 Neuronal System
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1997 | High | The OLETF rat carries a homozygous 6847-bp deletion in the CCKAR gene that removes the promoter region and first two exons, resulting in complete loss of CCKAR expression. These naturally occurring knockout animals develop hyperglycemia, hyperinsulinemia, and mild obesity, establishing that CCKAR loss is sufficient to produce a NIDDM-like metabolic phenotype. | PMID:9332364 | Gene |
| 2001 | High | Genetic introgression of the CCKAR null allele from OLETF rats into an F344 background demonstrated that loss of CCK-AR is causally responsible for impaired pancreatic regeneration after pancreatectomy and for post-surgical hyperglycemia and reduced insulin levels, establishing CCKAR as essential for pancreatic proliferation and blood glucose/insulin regulation. | PMID:12889510 | Research communications in molecular pathology and pharmacology |
| 2003 | Medium | The satiety/food-intake-reducing effect of CCK peptides is dependent on agonist-induced activation of peripheral CCK1R (CCKAR), as demonstrated using subtype-selective agonists and antagonists in rodent models. | PMID:12678836 | Current topics in medicinal chemistry |
| 2004 | Medium | CCK1R protein is widely distributed throughout the rat neuroaxis, with relatively higher immunoreactivity in the rhinencephalon and diencephalon; immunoreactivity appears in both neuronal somata (cytoplasmic) and processes, as demonstrated by a validated anti-CCK1R C-terminal peptide antibody. | PMID:15050723 | Neuroscience letters |
| 2014 | Medium | Both peripheral (vagal afferent) and NTS-local CCK1R signaling are required for the satiating effects of intraperitoneal CCK-8 and fourth-ventricular Apolipoprotein AIV; blockade of CCK1R in the NTS attenuated food intake reduction and c-Fos activation in NTS, arcuate nucleus, and paraventricular nucleus. | PMID:24564397 | Endocrinology |
| 2015 | High | Membrane cholesterol selectively impairs CCK1R function but not CCK2R function; mutation of residue Y140 in CCK1R abolishes cholesterol sensitivity, identifying Y140 as a key site mediating cholesterol's negative impact on receptor function. | PMID:26138469 | American journal of physiology. Gastrointestinal and liver physiology |
| 2015 | Medium | Loss of both CCKAR and CCKBR in compound homozygous knockout mice causes additive defects in cortical development including abnormalities in midline/corpus callosum formation and cortical interneuron migration, demonstrating functionally synergistic roles of CCK receptors in mammalian brain development. | PMID:25875176 | PloS one |
| 2020 | High | Knockout of the Cckar gene in mice enhances cholesterol cholelithogenesis through two mechanisms: (1) impaired gallbladder contraction and emptying leading to biliary sludge/microlithiasis, and (2) increased intestinal cholesterol absorption due to delayed small intestinal transit. The Cckar gene was identified as the gallstone susceptibility gene Lith13 by quantitative trait locus analysis. | PMID:33260332 | Genes |
| 2021 | High | A positive allosteric modulator (Compound 1) selectively enhances CCK action at CCK1R but not CCK2R by slowing the off-rate of bound CCK hormone and increasing its binding affinity; the compound covalently labeled CCK1R Thr211 (identified by photolabile analog), localizing its binding site. It does not stimulate CCK1R internalization and retains activity in high-cholesterol environments. | PMID:34950108 | Frontiers in endocrinology |
| 2022 | High | VMHvl neurons expressing CCKAR (VMHvllCckar cells) are essential controllers of female sexual behaviors: inactivation of these cells diminishes interest in males and sexual receptivity, while activation has the opposite effect. These cells show reproductive-state-dependent changes in spontaneous activity and excitability (highest during estrus), linked to changes in synaptic inputs. | PMID:35896109 | Neuron |
| 2022 | Medium | Chicken CCK1R is potently activated by sulfated CCK-8 but not by CCK-4, demonstrating a ligand-selectivity profile distinct from CCK2R (which responds to both CCK-8S and CCK-4 with similar efficiency), as shown by cell-based luciferase reporter and Western blot assays. | PMID:36436379 | Poultry science |
| 2025 | Medium | CCKAR directly promotes collagen production by tumor cells in vitro and in vivo; CCKAR signals through an AKT pathway to sustain collagen expression. attIL12-TIL-mediated downregulation of CCKAR combined with IFNγ production reduces collagen expression by suppressing both TGFβ-stimulated SMAD activation and CCKAR-AKT signaling, thereby increasing T cell infiltration. | PMID:41052334 | Proceedings of the National Academy of Sciences of the United States of America |
| 2025 | Medium | CCKAR expressed in mPOA GABAergic neurons mediates anxiety-like behaviors and aggression induced by chronic social stress in male mice; knockdown of CCKAR in mPOAGad2 neurons reduces anxiety and aggression, overexpression promotes them, and a CCKAR agonist (A71623) increases excitability of mPOAGad2 neurons while a CCKAR antagonist (MK-329) decreases it. | PMID:40933818 | National science review |
| 2025 | Medium | A right-biased cluster of vagal sensory neurons co-expressing Cckar and Chrna3 is preferentially present in the right nodose ganglia of rats and mice; this population also expresses Glp1r and Sctr, consistent with a gut-innervating chemosensing subtype that may underlie asymmetric vagal encoding of interoceptive rewards. | PMID:41196683 | Cell reports |
| 2025 | Medium | CCK-induced thermogenesis requires CCK-AR-expressing vagal sensory neurons as the afferent input: pharmacological blockade of CCK-AR, subdiaphragmatic vagotomy, or vagal CCK-AR knockdown each significantly attenuated CCK-8-induced increases in rectal temperature and iBAT sympathetic nerve activity. The central integrative hub involves PVH oxytocin neurons (chemogenetic inhibition blocks thermogenesis), and the efferent output is via iBAT sympathetic nerves/β3-adrenergic receptors. | PMID:39554115 | bioRxiv |

## Citations

- PMID:12678836
- PMID:12889510
- PMID:15050723
- PMID:24564397
- PMID:25875176
- PMID:26138469
- PMID:33260332
- PMID:34950108
- PMID:35896109
- PMID:36436379
- PMID:39554115
- PMID:40933818
- PMID:41052334
- PMID:41196683
- PMID:9332364
