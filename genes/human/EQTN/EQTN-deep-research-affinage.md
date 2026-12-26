---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/EQTN
affinage_run_date: 2026-06-09T23:54:43
uniprot_accession: Q9NQ60
self_evaluation_pairwise: win
n_discoveries: 12
citation_count: 12
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for EQTN (human)

## Current model (mechanistic narrative)

Equatorin (EQTN/SPACA8/AFAF/C9orf11) is a sperm-specific type 1 transmembrane N,O-sialoglycoprotein that integrates into the acrosomal membrane during spermiogenesis and is essential for the acrosome reaction and sperm–egg interaction [PMID:9674989, PMID:19605790, PMID:24480441]. The protein is first expressed in round spermatids and deposited onto nascent acrosomal membranes, where it associates with the electron-dense acrosomal matrix and participates in acrosome remodeling, though it is dispensable for acrosome biogenesis itself [PMID:16831425, PMID:23564009, PMID:24480441]. On intact sperm equatorin is sequestered facing the acrosomal lumen and becomes exposed only after the acrosome reaction, during which it undergoes a staged redistribution from the anterior acrosome to the equatorial segment accompanied by a reduction in molecular mass [PMID:11673259, PMID:19605790, PMID:20032212]. Mechanistically, equatorin acts upstream of acrosomal calcium efflux and physically interacts with the SNARE proteins SNAP25 and Syntaxin1a to support the membrane fusion underlying acrosomal exocytosis; in transfected cells it also modulates endosomal trafficking, down-regulating transferrin endocytosis [PMID:19285662, PMID:24480441]. Its extracellular gamete-interaction domain is heavily O-glycosylated near threonine 138 by Galnt3-dependent mucin-type glycosylation, a modification required for the MN9 fertility-blocking epitope and for normal sperm–egg adhesion [PMID:19605790, PMID:23052838, PMID:37943980]. Loss of Eqtn causes subfertility marked by defective induced acrosome exocytosis and reduced attachment of sperm to the oolemma, with aberrant behavior of the partner protein SPESP1 and a more severe phenotype in Eqtn/Spesp1 double knockouts, while fertility is restored by transgenic rescue [PMID:24480441, PMID:30328350].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity
- **localization:** GO:0031410 cytoplasmic vesicle, GO:0005886 plasma membrane, GO:0005768 endosome
- **pathway (Reactome):** R-HSA-1474165 Reproduction, R-HSA-5653656 Vesicle-mediated transport
- **partners:** SNAP25, STX1A, SPESP1
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1998 | High | Equatorin (MN9 antigenic molecule) localized at the equatorial segment of the acrosome is required for sperm-oocyte fusion in mice. The MN9 antibody did not affect sperm motility, zona binding, or zona penetration, but significantly inhibited fertilization by blocking sperm-oocyte fusion, as evidenced by accumulation of sperm in the perivitelline space with unreleased cortical granules beneath the oolemma. | PMID:9674989 | Biology of reproduction |
| 2000 | Low | C9orf11 (an alias for EQTN) encodes a protein of 294 amino acids (predicted 32.8 kDa) with a putative leucine zipper at the C-terminal end, organized in eight exons spanning ~13 kb on chromosome 9p21. Expression analysis showed C9orf11 is highly expressed in testis with minor expression in other tissues. | PMID:11118625 | Biochimica et biophysica acta |
| 2001 | Medium | Equatorin in the posterior acrosome is not exposed on intact spermatozoa but becomes detectable after acrosome reaction (spontaneous or induced). After sperm-egg fusion during IVF, equatorin dissociates from the sperm head equatorial region, remains near decondensing male pronuclei, is pushed away during pronuclear apposition, and is inherited by one proembryonic cell after first cleavage, disappearing after the second cleavage. | PMID:11673259 | Biology of reproduction |
| 2006 | Medium | Afaf (EQTN/SPACA8), a novel membrane protein, is expressed abundantly in round spermatids and localizes to the inner and outer membranes of forming acrosomes during spermiogenesis, then declines in maturing acrosomes. In transfected HeLa cells, Afaf localizes to the plasma membrane and EEA1-positive early endosomes, suggesting involvement of early endosomes and plasma membrane in acrosome biogenesis. | PMID:16831425 | FEBS letters |
| 2009 | Medium | Afaf (EQTN) participates in calcium-triggered acrosomal exocytosis by acting upstream of calcium efflux from the acrosome interior. Afaf interacts with SNAP25 (a SNARE complex component critical for exocytosis and endosomal trafficking), as demonstrated by co-immunoprecipitation and co-localization. Afaf antibodies inhibit sperm penetration of eggs and reduce in vitro fertilization rates. Afaf also regulates endocytic pathway by down-regulating transferrin endocytosis in HeLa cells. | PMID:19285662 | Fertility and sterility |
| 2009 | High | Equatorin is a highly glycosylated, sperm-specific type 1 transmembrane N,O-sialoglycoprotein. The gamete interaction-related domain recognized by the MN9 antibody is post-translationally modified near threonine 138, most likely via O-glycosylation. The MN9 epitope (N-terminus) localizes on the acrosomal membrane facing the acrosomal lumen as shown by immunogold electron microscopy. | PMID:19605790 | Biology of reproduction |
| 2009 | Medium | During the acrosome reaction on zona pellucida, equatorin undergoes a defined progression: it spreads from the peripheral anterior acrosome to the equatorial segment in four stages (initial, early, advanced, final). Equatorin decreases in molecular mass from 40–60 kDa to 35 kDa as the acrosome reaction progresses, and accumulates on hybrid vesicles surrounded by amorphous substances at the advanced stage. | PMID:20032212 | Reproduction (Cambridge, England) |
| 2012 | Medium | Galnt3-mediated mucin-type O-glycosylation of equatorin is required for the MN9 antibody epitope recognition. In Galnt3-deficient mice, the O-glycosylated moiety of equatorin (recognized by MN9 antibody, which inhibits sperm-egg interaction) was drastically reduced, linking Galnt3-catalyzed O-glycosylation of equatorin to the fertilization process. | PMID:23052838 | Histochemistry and cell biology |
| 2013 | High | During spermatogenesis, equatorin mRNA is first detected in round spermatids but disappears in early elongating spermatids. The protein (~65 kDa in testis) is first detected on nascent acrosomal membrane at step 3 round spermatids, actively integrates into acrosomal membranes in subsequent steps, and participates in acrosome remodeling in elongating spermatids. Immunogold EM showed the epitope region lying 5–70 nm from the acrosomal membrane, associated with the electron-dense acrosomal matrix. | PMID:23564009 | Cell and tissue research |
| 2014 | High | Equatorin (Eqtn) is not required for acrosome biogenesis but is essential for the acrosome reaction. Eqtn-knockout males are subfertile (~50% of plugged females pregnant vs >90% for controls). Eqtn-deficient sperm have normal motility and morphology but dramatically reduced fertilization rates and induced acrosome exocytosis rates. Equatorin protein interacts with Syntaxin1a and SNAP25 (SNARE complex components), but loss of Eqtn does not affect protein levels of these partners. | PMID:24480441 | Biochemical and biophysical research communications |
| 2018 | High | EQTN-knockout males have reduced fertility and reduced sperm-egg adhesion. Eqtn−/− sperm can travel to the oviduct and penetrate the zona pellucida but show significant reduction in sperm attached to zona-free oocytes. SPESP1 behaved aberrantly in Eqtn−/− sperm during the acrosome reaction. EQTN/SPESP1-double KO males showed more severe fertility impairment than single Eqtn−/− males. Fertility was rescued in Eqtn−/−-Tg(Eqtn) males. IZUMO1 and egg CD9 behaved normally in Eqtn−/− sperm. | PMID:30328350 | Reproduction (Cambridge, England) |
| 2023 | Medium | Equatorin (EQTN) is among the most highly O-glycosylated proteins in human sperm and seminal plasma, detected in a comprehensive O-glycoproteome map. EQTN was identified as one of three highly abundant, highly complex, and highly O-glycosylated proteins, with multiple novel O-glycosites identified for the first time, primarily modified by core 1 O-glycans. | PMID:37943980 | Journal of proteome research |

## Citations

- PMID:11118625
- PMID:11673259
- PMID:16831425
- PMID:19285662
- PMID:19605790
- PMID:20032212
- PMID:23052838
- PMID:23564009
- PMID:24480441
- PMID:30328350
- PMID:37943980
- PMID:9674989
