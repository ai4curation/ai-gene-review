---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/ATP6V0A2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q9Y487
self_evaluation_pairwise: win
faith_pct: 83.33333333333333
n_discoveries: 9
citation_count: 9
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for ATP6V0A2 (human)

## Current model (mechanistic narrative)

ATP6V0A2 encodes the a2 subunit of the vacuolar H+-ATPase, a six-transmembrane membrane protein that drives bafilomycin-sensitive proton translocation into intracellular organelles and localizes to the Golgi apparatus [PMID:16113235, PMID:22773132]. Through this acidifying activity it maintains Golgi structural integrity and membrane dynamics: loss of function distends Golgi cisternae, produces abnormal lysosomes and multivesicular bodies, and delays brefeldin A-induced Golgi collapse, while impairing secretion of tropoelastin and extracellular deposition of mature elastin and increasing apoptosis of elastogenic cells [PMID:19321599, PMID:22773132]. By sustaining luminal pH, ATP6V0A2 supports Golgi-dependent glycosylation, and its reduction in senescent fibroblasts reproduces senescence-associated glycosylation changes [PMID:26611489]. The disease-causing P405L missense mutation destabilizes the protein and disrupts post-ER Golgi trafficking without affecting its association with the V0 assembly factor VMA21 [PMID:29311258]. Beyond the Golgi, ATP6V0A2 maintains lysosomal acidification in cardiomyocytes, where its loss triggers ferroptosis and its re-expression restores lysosomal pH and protects against oxidative cardiotoxicity [PMID:39048556]. Loss-of-function mutations in ATP6V0A2 cause autosomal recessive cutis laxa type 2 [PMID:19321599, PMID:29311258].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005215 transporter activity, GO:0140657 ATP-dependent activity
- **localization:** GO:0005794 Golgi apparatus, GO:0005764 lysosome
- **pathway (Reactome):** R-HSA-5653656 Vesicle-mediated transport, R-HSA-1430728 Metabolism
- **partners:** VMA21
- **complexes:** V-ATPase

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2005 | Medium | Human TJ6 (ATP6V0A2) encodes a membrane protein with six predicted transmembrane-spanning regions; overexpression in HEK 293 cells increased H+ uptake into intracellular organelles in a bafilomycin-sensitive manner, establishing it as a functional vacuolar ATPase (V-ATPase) proton pump regulatory subunit (a2 subunit). The protein also contains a putative ITAM sequence (residues 452–466), but it was a poor substrate for tyrosine-phosphorylating enzymes, suggesting the ITAM is non-functional in PTK-mediated signaling. | PMID:16113235 | International immunology |
| 2009 | High | Loss-of-function mutations in ATP6V0A2 (via siRNA knockdown or patient ARCL2 cells) result in distended Golgi cisternae, accumulation of abnormal lysosomes and multivesicular bodies, impaired secretion and intracellular retention of tropoelastin (TE) in the Golgi, reduced extracellular deposition of mature elastin, and increased apoptosis of elastogenic cells. Fibrillin-1 microfibril assembly and secreted lysyl oxidase activity were unaffected. | PMID:19321599 | Human molecular genetics |
| 2012 | High | ATP6V0A2 localizes to the Golgi apparatus; loss of ATP6V0A2 protein in patient dermal fibroblasts or ATP6V0A2-deficient HeLa cells delays brefeldin A-induced Golgi collapse, implicating ATP6V0A2 in membrane fusion/Golgi dynamics. Patient fibroblasts also displayed elevated TGF-β signaling and increased TGF-β1 secretion. This Golgi collapse delay was not observed in cells deficient for ARCL-associated proteins GORAB or PYCR1, placing ATP6V0A2 in a distinct pathway. | PMID:22773132 | Human genetics |
| 2015 | Medium | Reduced ATP6V0A2 expression in senescent human diploid fibroblasts (TIG-1) causes Golgi dispersal and altered glycosylation patterns (detected by FITC-lectin staining and glycoblotting). siRNA-mediated reduction of ATP6V0A2 in young TIG-1 cells recapitulated the glycosylation changes seen in senescent cells, establishing ATP6V0A2 as a mediator of Golgi-dependent glycosylation maintenance and a regulator of cellular senescence. | PMID:26611489 | Scientific reports |
| 2018 | High | The disease-causing missense mutation a2P405L (causing cutis laxa) renders the ATP6V0A2 protein unstable (shown by cycloheximide chase), degraded through both proteasomal and lysosomal pathways, and causes defective Golgi trafficking. The protein remains fully N-glycosylated. Co-immunoprecipitation showed no significant change in its association with the V0 assembly factor VMA21 (unlike a4R449H). This places P405L-induced instability at the level of post-ER Golgi trafficking failure. | PMID:29311258 | The Journal of biological chemistry |
| 2018 | Low | ATP6V0A2 is required for acrosomal acidification in sperm; lower expression of ATP6V0A2 was found in asthenozoospermic males by 2D-DIGE/mass spectrometry and confirmed by western blot and ELISA, and is proposed to be responsible for acrosomal de-acidification and reduced sperm motility. | PMID:30550884 | Life sciences |
| 2024 | Medium | ATP6V0A2 is required for lysosomal acidification in cardiomyocytes; epirubicin downregulates ATP6V0A2, disrupts lysosomal acidification, and triggers ferroptosis. Overexpression of ATP6V0A2 restored lysosomal acidification, reduced oxidative stress and lipid peroxidation accumulation, and protected cardiomyocytes from ferroptosis-driven epirubicin-induced cardiotoxicity both in vitro and in vivo. | PMID:39048556 | Cell death discovery |
| 2018 | Low | ATP6V0A2 mutations increase pH in secretory vesicles, thereby impairing glycosyltransferase activity and organelle trafficking. A novel frameshift mutation (c.2085_2088del) in ATP6V0A2 was identified in patients with bleeding diathesis and defective wound healing, expanding the known functional consequences of ATP6V0A2 loss beyond glycosylation and elastic fiber defects to include platelet abnormalities. | PMID:30474613 | Turkish journal of haematology |
| 2024 | Low | A non-canonical splicing-site variant (c.117+5G>T) in ATP6V0A2 was shown by minigene assay to disrupt pre-mRNA splicing, establishing that splicing integrity is required for normal ATP6V0A2 function. | PMID:38598037 | Molecular biology reports |

## Citations

- PMID:16113235
- PMID:19321599
- PMID:22773132
- PMID:26611489
- PMID:29311258
- PMID:30474613
- PMID:30550884
- PMID:38598037
- PMID:39048556
