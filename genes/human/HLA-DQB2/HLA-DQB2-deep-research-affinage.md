---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/HLA-DQB2
affinage_run_date: 2026-06-10T01:55:22
uniprot_accession: P05538
self_evaluation_pairwise: win
n_discoveries: 8
citation_count: 8
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for HLA-DQB2 (human)

## Current model (mechanistic narrative)

HLA-DQB2 encodes a non-classical MHC class II beta-chain whose expression is restricted to specialized antigen-presenting cells, most prominently human Langerhans cells, where the HLA-DQβ2 protein is detectable at the protein level and localizes to early endosomes [PMID:22407913]. The HLA-DQβ2 chain pairs with HLA-DQα2 to form heterodimers whose endosomal trafficking depends on association with the invariant chain; these heterodimers reach the cell surface and mediate staphylococcal superantigen stimulation of T cells, while HLA-DQα2 can also form ER-competent mixed heterodimers with HLA-DQβ1 [PMID:22407913]. Unlike the highly polymorphic classical DQB1 locus, HLA-DQB2 is markedly conserved across human haplotypes and is preserved as an expressible gene across primates diverging over 40 million years, consistent with selective pressure on a functional product [PMID:2564844, PMID:1730881]. Beyond Langerhans cells, HLA-DQB2 is upregulated in pathogenic CD1a+CD207+ dendritic cells of Langerhans cell histiocytosis lesions and marks BRAFV600E-enriched circulating dendritic-cell precursors [PMID:31899802]. An exon-4-deleted transcript variant produces a soluble form (sDQB2) measurable in serum, elevated levels of which associate with subsequent decline in kidney graft function [PMID:35083872].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0005198 structural molecule activity
- **localization:** GO:0005768 endosome, GO:0005886 plasma membrane
- **pathway (Reactome):** R-HSA-168256 Immune System
- **partners:** HLA-DQA2, CD74
- **complexes:** HLA-DQ (DQα2/β2 heterodimer)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 1989 | Medium | HLA-DQB2 (formerly DX beta) exhibits little to no polymorphism across many haplotypes, in contrast to the adjacent DQB1 genes. DNA sequence comparison and oligonucleotide hybridization across a large number of haplotypes demonstrated that DQ2 genes are highly conserved, suggesting either an unusually invariant MHC region or strong selective pressure to conserve the amino acid sequence of a putative protein product. | PMID:2564844 | Immunogenetics |
| 1992 | Medium | The HLA-DQB2 locus is conserved in nonhuman primates (chimpanzee, gorilla, gibbon, owl monkey), with some primate DQB2 sequences encoding a predicted protein 100% homologous to human DQB2. The ancestral DQ gene duplication event generating the DQB2 locus occurred at least 40 million years ago. Notably, in the owl monkey, cDNA amplification indicated that DQB2 (not DQB1) may be the transcribed gene, suggesting that DQB2 can be expressed as a functional transcript. | PMID:1730881 | Journal of immunology (Baltimore, Md. : 1950) |
| 1995 | Medium | Three allelic variants of HLA-DQB2 were identified and sequenced by PCR/SSCP. Each contained a characteristic 3-base deletion compared to DQB1. The alleles differed from each other by single-base substitutions. Use of the restriction enzyme AluI to eliminate DQB2 bands during DQB1 typing was shown to be theoretically inappropriate because it would also degrade the DQB1*0401 gene. | PMID:8551694 | Nihon hoigaku zasshi = The Japanese journal of legal medicine |
| 2012 | High | HLA-DQA2 and HLA-DQB2 genes are specifically expressed in human Langerhans cells (LCs) but not in monocyte-derived dendritic cells, blood CD1c+ or plasmacytoid dendritic cells. The HLA-DQβ2 protein was detected by Western blotting in LCs, and immunofluorescence revealed its localization in early endosomes. HLA-DQα2 and HLA-DQβ2 chains form heterodimers that require association with the invariant chain to reach endosomal compartments. HLA-DQα2/β2 heterodimers are expressed at the cell surface and can mediate staphylococcal superantigen stimulation of T cells. Additionally, HLA-DQα2 and HLA-DQβ1 chains form mixed heterodimers that efficiently exit the endoplasmic reticulum. | PMID:22407913 | Journal of immunology (Baltimore, Md. : 1950) |
| 2020 | Medium | HLA-DQB2 expression is significantly increased in LCH lesion CD1a+CD207+ dendritic cells compared with circulating CD1c+ myeloid dendritic cells from healthy donors. HLA-DQB2 antigen was identified on LCH lesion CD1a+CD207- and CD1a+CD207+ DCs as well as on CD1c+(CD1a+CD207-) mDCs, but not in other lesion myeloid subpopulations. HLA-DQB2+CD1c+ blood cells were highly enriched for the BRAFV600E mutation in patients with BRAFV600E+ peripheral blood mononuclear cells, supporting a model in which blood CD1c+HLA-DQB2+ mDCs migrate to lesion sites and differentiate into pathogenic CD1a+CD207+ DCs. | PMID:31899802 | Blood advances |
| 2022 | Medium | HLA-DQB2 has at least two transcript variants: v1 encoding the full-length beta-chain, and v2 lacking exon 4 that could give rise to a soluble protein (sDQB2). High posttransplant serum levels of soluble HLA-DQB2 (≥1.52 ng/ml), measured by ELISA, were associated with subsequent ≥30% decline in kidney graft function in recipients of kidneys from young donors (40% incidence vs. 0% in lower sDQB2 group, p=0.007). Expression of HLA-DQB2 variant 1 in preimplantation biopsies was not significantly associated with 4-year graft function. | PMID:35083872 | International journal of immunogenetics |
| 2024 | Low | In human lung immune cells, HLA-DQA2 and HLA-DQB2 are most highly expressed in B cells (not other immune cell types), and HLA-DQB2 expression in B cells increases after anti-IgM/IgG treatment. HLA-DQB2 protein was identified in lung B cells from a donor with asthma by immunohistochemistry, supporting a role for HLA-DQB2 in a novel antigen presentation pathway in lung B cells relevant to asthma. | PMID:39386483 | bioRxiv : the preprint server for biology |
| 2024 | Low | A novel somatic HLA-DQB2::MET gene fusion was detected by next-generation sequencing in a patient with metastatic lung adenocarcinoma, placing the HLA-DQB2 locus as the 5' fusion partner in an oncogenic MET rearrangement. The patient showed prolonged response (>12 months stable disease) to the MET inhibitor tepotinib, demonstrating that this fusion activates MET signaling. | PMID:38854944 | Translational lung cancer research |

## Citations

- PMID:1730881
- PMID:22407913
- PMID:2564844
- PMID:31899802
- PMID:35083872
- PMID:38854944
- PMID:39386483
- PMID:8551694
