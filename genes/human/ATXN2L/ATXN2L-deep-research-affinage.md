---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATXN2L
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8WWM7
self_evaluation_pairwise: win
faith_pct: 85.71428571428571
n_discoveries: 10
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATXN2L (human)

## Current model (mechanistic narrative)

ATXN2L is a perinuclear/cytoplasmic RNA-binding protein that organizes ribonucleoprotein assemblies controlling mRNA translation and is essential for embryonic development [PMID:32698485, PMID:40220918, PMID:41273724]. Through liquid-liquid phase separation it forms granules that recruit eukaryotic initiation factors and promote translation of target mRNAs such as ADAM9, an activity augmented by co-localization with stress granules [PMID:41273724]. It associates with a broad network of RNA-binding proteins—most prominently NUFIP2, along with PABPN1, LARP1, PTBP1, FMR1, HNRNPK and others—and with actin-complex components including SYNE2; oxidative stress remodels these associations, and loss of ATXN2L depletes NUFIP2 and SYNE2 at the proteome level [PMID:40220918]. ATXN2L is asymmetrically dimethylated by PRMT1, which physically associates with it and controls its nuclear localization independently of its stress-granule recruitment [PMID:25748791]. Its Lsm/LsmAD and PAM2 domains contribute to alternative splicing regulation and neuronal locomotor behavior despite the protein's perinuclear distribution [PMID:41090760], and its interaction with HDAC3 modulates the NRG1-ErbB2-PI3K-AKT axis in the context of Schwann cell myelination [PMID:36218239]. In cancer settings ATXN2L promotes migration, EMT and chemoresistance downstream of EGF-driven PI3K/Akt signaling, and supports tumor progression [PMID:30787271, PMID:41273724]. Notably, ATXN2L acts independently of its paralog ATXN2, as neither protein cross-regulates the other [PMID:32698485].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0003723 RNA binding, GO:0045182 translation regulator activity, GO:0060090 molecular adaptor activity
- **localization:** GO:0005829 cytosol, GO:0005634 nucleus
- **pathway (Reactome):** R-HSA-8953854 Metabolism of RNA, R-HSA-392499 Metabolism of proteins, R-HSA-8953897 Cellular responses to stimuli
- **partners:** NUFIP2, PRMT1, HDAC3, SYNE2, HNRNPK, PABPN1, LARP1, PTBP1
- **complexes:** stress granule

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2015 | Medium | ATXN2L is asymmetrically dimethylated in vivo, and this arginine methylation is mediated by PRMT1, which physically associates with ATXN2L. Methylation inhibition alters ATXN2L nuclear localization, but mutation of arginine-glycine-rich motifs or methylation inhibition does not alter ATXN2L localization to stress granules. | PMID:25748791 | Experimental cell research |
| 2020 | High | Constitutive deletion of Atxn2l exons 5-8 (encoding Lsm, LsmAD, and PAM2 domains) in mice causes mid-gestational embryonic lethality with brain lamination defects and apoptosis, demonstrating that ATXN2L is essential for embryonic development. ATXN2L-null mouse embryonic fibroblasts show increased multinucleated giant cells. Neither ATXN2L depletion dysregulates ATXN2 nor vice versa. | PMID:32698485 | International journal of molecular sciences |
| 2017 | Medium | A chromosomal translocation t(9;13;16) creates an ATXN2L-JAK2 fusion gene encoding a chimeric protein containing all domains of ATXN2L fused to the catalytic (kinase) domain of JAK2, identified in cutaneous CD4+ T-cell lymphoma. | PMID:29262599 | Oncotarget |
| 2019 | Medium | In gastric cancer cells, ATXN2L promotes cell migration and invasion via epithelial-to-mesenchymal transition, confers intrinsic and acquired oxaliplatin resistance (silencing ATXN2L increases ROS and apoptosis in resistant cells), and its expression is upregulated by EGF via PI3K/Akt signaling. | PMID:30787271 | Cell death & disease |
| 2022 | Medium | HDAC3 interacts with ATXN2L (confirmed by co-immunoprecipitation and LC-MS/MS) and antagonizes the NRG1-ErbB2-PI3K-AKT signaling axis through this interaction to regulate Schwann cell myelination in diabetic peripheral neuropathy. | PMID:36218239 | Phytotherapy research : PTR |
| 2025 | High | ATXN2L primarily interacts with a set of RNA-binding proteins including NUFIP2, PABPN1, MCRIP2, RBMS1, LARP1, PTBP1, FMR1, RPS20, FUBP3, MBNL2, ZMAT3, SFPQ, CSDE1, HNRNPK, and HNRNPDL (stronger than established interactors ATXN2, PABPC1, LSM12, and G3BP2), as well as actin complex components SYNE2, LMOD1, ACTA2, FYB, and GOLGA3. Oxidative stress increases HNRNPK but decreases SYNE2 association with ATXN2L. ATXN2L-null fibroblasts show depletion of NUFIP2 and SYNE2 at the proteome level. In the SCA2 mouse model, NUFIP2 and SYNE1 accumulate during ATXN2 aggregation. | PMID:40220918 | Neurobiology of disease |
| 2025 | Medium | Conditional deletion of ATXN2L LsmAD and PAM2 domains (exons 10-17) in CamK2a+ frontal cortex neurons reduces spontaneous horizontal movement and causes proteome dysregulations enriched in the alternative splicing pathway, suggesting that the Lsm/LsmAD domains of ATXN2L serve a role in splice regulation despite the protein's perinuclear localization. | PMID:41090760 | Cells |
| 2025 | Medium | ATXN2L undergoes liquid-liquid phase separation (LLPS) to form granules that recruit eukaryotic initiation factors (eIFs) and promote mRNA translation of downstream targets such as ADAM9; co-localization with stress granules further enhances ADAM9 translation. Knockdown or knockout of ATXN2L suppresses HCC progression. | PMID:41273724 | Cell reports |
| 2025 | Low | FOXL1 (delivered via BMSC exosomes) acts as an RNA-binding protein that stabilizes METTL3, which in turn increases ATXN2L mRNA expression through m6A methylation, thereby protecting retinal microvascular endothelial cells against high glucose-induced inflammation, apoptosis, and oxidative stress. | PMID:40533826 | Diabetology & metabolic syndrome |
| 2025 | Low | Cytoplasmic HSATIII RNA-translated MEWNG-rich proteins form complexes with stress granule proteins including ATXN2L, as detected during thermal stress recovery. | PMID:bio_10.1101_2025.11.12.688122 | bioRxiv |

## Citations

- PMID:25748791
- PMID:29262599
- PMID:30787271
- PMID:32698485
- PMID:36218239
- PMID:40220918
- PMID:40533826
- PMID:41090760
- PMID:41273724
- PMID:bio_10.1101_2025.11.12.688122
