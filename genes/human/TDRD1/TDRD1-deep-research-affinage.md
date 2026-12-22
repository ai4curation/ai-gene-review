---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/TDRD1
affinage_run_date: 2026-06-10T10:51:54
uniprot_accession: Q9BXT4
self_evaluation_pairwise: win
n_discoveries: 9
citation_count: 10
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for TDRD1 (human)

## Current model (mechanistic narrative)

TDRD1 is a multi-Tudor domain scaffold protein essential for the assembly of germ-cell nuage and the piRNA pathway that silences transposons during spermatogenesis [PMID:17038506, PMID:39029469]. It localizes to intermitochondrial cement downstream of MVH/DDX4, and its targeted disruption abolishes intermitochondrial cement and causes male sterility, while leaving chromatoid bodies intact [PMID:17038506]. TDRD1 assembles ribonucleoprotein complexes at nuage with TDRD6 and TDRD7 and engages PIWI-family proteins, binding MILI and MIWI in mouse testis and Ziwi/Zili in zebrafish through sequence-specific recognition of symmetrically dimethylated arginines (sDMAs) by its tandem Tudor domains [PMID:17141210, PMID:19735482, PMID:21743441]. Crystallographic and biophysical analysis shows the four extended Tudor domains differ in affinity for methylated MILI peptides—TD2 and TD3 binding most strongly through an aromatic cage—and adopt a flexible, elongated architecture [PMID:22996915]. TDRD1 complexes contain piRNAs and longer Piwi-pathway target transcripts, and its loss impairs piRNA-pathway activity and nuage formation [PMID:21743441]. Mechanistically, TDRD1 is recruited to mitochondria by MILI and then drives intermitochondrial cement assembly via liquid-liquid phase separation powered by cooperation between its tetramerizing coiled-coil and sDMA-binding Tudor domains; phase-separation-deficient mice show disrupted cement, impaired piRNA biogenesis, transposon de-repression and spermatogenic arrest [PMID:39029469]. TDRD1 expression is transcriptionally controlled in germline and cancer contexts—activated by TCF7L2/Wnt during spermatogonial stem cell formation and by ERG in prostate cancer through promoter demethylation [PMID:23319146, PMID:23555854, PMID:35790000]. In prostate cancer cells, aberrantly expressed TDRD1 binds methylated Sm proteins in a PRMT5-dependent manner and the Cajal body scaffold Coilin, supporting snRNP biogenesis, Cajal body integrity and cell proliferation [PMID:37041411].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0060090 molecular adaptor activity, GO:0003723 RNA binding, GO:0008092 cytoskeletal protein binding
- **localization:** GO:0005739 mitochondrion, GO:0005730 nucleolus, GO:0005829 cytosol
- **pathway (Reactome):** R-HSA-8953854 Metabolism of RNA, R-HSA-1474165 Reproduction
- **partners:** MILI, MIWI, TDRD6, TDRD7, ZIWI, ZILI, COILIN, PRMT5
- **complexes:** intermitochondrial cement/nuage piRNA RNP, Cajal body (Coilin scaffold)

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2006 | High | TDRD1/MTR-1 localizes to nuage/germinal granules (intermitochondrial cement) in male germ cells, and its intracellular localization is downstream of MVH/DDX4 (mouse vasa homologue). Targeted mutation of Tdrd1 causes male sterility with loss of intermitochondrial cement but retention of chromatoid bodies, establishing TDRD1 as essential for intermitochondrial cement formation downstream of MVH. | PMID:17038506 | Proceedings of the National Academy of Sciences of the United States of America |
| 2006 | High | TDRD1/MTR-1 forms a ribonucleoprotein complex together with TDRD6 and TDRD7/TRAP at nuage in male germ cells. Their co-localization to nuage is disrupted in Mvh/Ddx4 mutants. Over-expression of truncated single Tudor domain forms acts as dominant negatives detrimental to meiotic spermatocytes, indicating the repeated Tudor domain architecture is functionally essential. | PMID:17141210 | Developmental biology |
| 2009 | High | TDRD1/MTR-1 physically binds both MILI and MIWI (mouse PIWI proteins) in adult testis. Complex formation among MILI, MIWI, and TDRD1 is critical for their integrated subcellular localization; in MIWI-null round spermatids, MILI and TDRD1 localizations are altered and chromatoid body formation is impaired. | PMID:19735482 | Genes to cells : devoted to molecular & cellular mechanisms |
| 2011 | High | Zebrafish Tdrd1 binds both Piwi proteins Ziwi and Zili via sequence-specific interactions between its Tudor domains and symmetrically dimethylated arginines (sDMAs) on Zili. Tdrd1 complexes contain piRNAs and longer RNA molecules (Tdrd1-associated transcripts, TATs) likely representing cleaved Piwi pathway targets and piRNA biogenesis intermediates. Tdrd1 is required for efficient Piwi-pathway activity and proper nuage formation. | PMID:21743441 | The EMBO journal |
| 2012 | High | The four extended Tudor domains (TDs) of murine TDRD1 show differential binding affinity for symmetrically dimethylated arginine (sDMA)-containing peptides from MILI: TD2 and TD3 preferentially bind consecutive MILI peptides, TD4 has lower affinity, and TD1 has very weak affinity but can be restored by a single point mutation restoring the consensus aromatic cage. Crystal structure of TD3 bound to a methylated MILI peptide reveals an unexpected peptide orientation with contacts outside the aromatic cage. SAXS data show the four tandem Tudor domains adopt a flexible, elongated shape. | PMID:22996915 | RNA (New York, N.Y.) |
| 2013 | Medium | ERG transcription factor directly activates TDRD1 transcription in prostate cancer by binding a functional ERG binding site in the TDRD1 promoter. ERG governs loss of DNA methylation at the TDRD1 promoter-associated CpG island, and demethylation of the promoter in ERG-negative cancer cells by DNA methyltransferase inhibitors induces TDRD1 expression. | PMID:23319146, PMID:23555854 | International journal of cancer / PloS one |
| 2022 | Medium | TCF7L2 (Wnt pathway transcription factor) binds to and activates the TDRD1 promoter to regulate TDRD1 expression during spermatogonial stem cell (SSC) formation; this binding depends on low DNA methylation at the promoter CpG sites. Overexpression of TDRD1 promotes SSC formation while knockdown has the opposite effect, placing TDRD1 downstream of Wnt/TCF7L2 in SSC biogenesis. | PMID:35790000 | Journal of cellular physiology |
| 2023 | Medium | In prostate cancer cells, TDRD1 interacts with multiple subunits of the snRNP biogenesis machinery. In the cytoplasm, TDRD1 binds methylated Sm proteins in a PRMT5-dependent manner; in the nucleus, TDRD1 interacts with Coilin, the scaffold protein of Cajal bodies. Ablation of TDRD1 disrupts Cajal body integrity, impairs snRNP biogenesis, and reduces prostate cancer cell proliferation. | PMID:37041411 | Oncogene |
| 2024 | High | TDRD1 drives intermitochondrial cement (IMC) assembly via liquid-liquid phase separation. Phase separation is driven by cooperation between the tetramerized coiled-coil domain and dimethylarginine-binding Tudor domains, but is independent of the intrinsically disordered region. TDRD1 is recruited to mitochondria by MILI, then sequentially enhances mitochondrial clustering and triggers IMC assembly via phase separation to promote piRNA processing. Mice with TDRD1 phase separation deficiency show disrupted IMC assembly, impaired piRNA biogenesis, transposon de-repression, and spermatogenic arrest. This mechanism is conserved in vertebrates but not in invertebrates. | PMID:39029469 | Developmental cell |

## Citations

- PMID:17038506
- PMID:17141210
- PMID:19735482
- PMID:21743441
- PMID:22996915
- PMID:23319146
- PMID:23555854
- PMID:35790000
- PMID:37041411
- PMID:39029469
