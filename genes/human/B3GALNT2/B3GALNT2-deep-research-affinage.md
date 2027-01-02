---
provider: affinage
model: Affinage (Claude Sonnet reading pass + Opus synthesis pass)
source_url: https://affinage.wi.mit.edu/api/gene/B3GALNT2
affinage_run_date: 2026-06-09T22:02:44
uniprot_accession: Q8NCR0
self_evaluation_pairwise: win
faith_pct: 100.0
n_discoveries: 7
citation_count: 5
note: >-
  Verbatim machine-fetched record from the Affinage API (Cheeseman Lab),
  reproduced as-is as an external deep-research source (like a
  falcon/perplexity report). It is Affinage-authored, LLM-generated, and
  human-only. Curatorial assessment of this record — relevance, correctness,
  trust gates, whether to import its GO grounding — is the reviewer's and
  belongs in the gene review's references[].reference_review, not in this file.
---

# Affinage mechanistic annotation for B3GALNT2 (human)

## Current model (mechanistic narrative)

B3GALNT2 is a Golgi-resident β-1,3-N-acetylgalactosaminyltransferase that transfers GalNAc in β1,3 linkage onto N-acetylglucosamine to build type-I LacdiNAc (GalNAcβ1-3GlcNAc) structures, acting preferentially on N-glycans of intracellular glycoproteins such as LRP1 and nicastrin that localize to the ER, in contrast to the type-II LacdiNAc transferases B4GALNT3/4 [PMID:24285400, PMID:30898876]. The enzyme is itself N-glycosylated on Asn-116 and Asn-174, modifications required for its secretion when overexpressed [PMID:24285400]. A central physiological role is the glycosylation of α-dystroglycan: B3GALNT2 activity is required to build the α-DG glycan that mediates laminin and extracellular matrix binding [PMID:24084573, PMID:40665687]. Biallelic loss-of-function and activity-reducing missense mutations (Y436C, C462R) cause dystroglycanopathy, and because even partial residual activity (40–50% of wild-type) fails to maintain α-DG glycosylation and laminin binding, the enzyme operates above a functional threshold below which ECM engagement collapses [PMID:40665687]. In cancer contexts, B3GALNT2 modulates the tumor microenvironment, promoting macrophage recruitment in hepatocellular carcinoma by suppressing acetoacetate-related metabolic enzymes and thereby relieving inhibition of MIF tautomerase activity, while its knockdown attenuates breast cancer cell growth and induces apoptosis [PMID:24285400, PMID:29618368].

## Affinage mechanism profile (Affinage's own GO/Reactome grounding)

- **molecular_activity:** GO:0016740 transferase activity, GO:0140096 catalytic activity, acting on a protein
- **localization:** GO:0005794 Golgi apparatus, GO:0005783 endoplasmic reticulum
- **pathway (Reactome):** R-HSA-392499 Metabolism of proteins, R-HSA-1474244 Extracellular matrix organization
- **partners:** *(none)*
- **complexes:** *(none)*

## Dated findings (citation-anchored)

| Year | Confidence | Finding | PMIDs | Journal |
|------|-----------|---------|-------|---------|
| 2013 | Medium | B3GALNT2 encodes a β1,3-N-acetylgalactosaminyltransferase that transfers N-acetylgalactosamine (GalNAc) in a β1,3 linkage to N-acetylglucosamine, and its loss-of-function (siRNA knockdown) in breast cancer cells attenuates cell growth and induces apoptosis. | PMID:24285400 | International journal of oncology |
| 2013 | Medium | B3GALNT2 protein is N-glycosylated on Asn-116 and Asn-174, and this N-glycosylation is necessary for its secretion; overexpression in HEK293T cells results in secretion of the protein into the culture medium. | PMID:24285400 | International journal of oncology |
| 2019 | High | B3GALNT2 synthesizes type-I LacdiNAc (GalNAcβ1-3GlcNAc) structures on N-glycans of intracellular glycoproteins, including LRP1 and nicastrin, primarily targeting proteins that localize to intracellular organelles (especially the ER), in contrast to B4GALNT3/4 which target extracellular glycoproteins with type-II LDN. | PMID:30898876 | The Journal of biological chemistry |
| 2018 | Medium | B3GALNT2 promotes macrophage recruitment in HCC by downregulating expression of acetoacetate-related metabolic enzymes, reducing secreted acetoacetate, which in turn relieves inhibition of MIF tautomerase activity and enhances macrophage recruitment to promote tumor growth in vivo. | PMID:29618368 | Journal of hematology & oncology |
| 2013 | Medium | Loss-of-function mutations in B3GALNT2 cause reduced glycosylation of α-dystroglycan in skeletal muscle, establishing B3GALNT2 as a glycosyltransferase required for proper α-dystroglycan glycosylation in vivo. | PMID:24084573 | European journal of human genetics : EJHG |
| 2025 | High | Missense mutations in B3GALNT2 (Y436C and C462R) reduce enzymatic activity to 40–50% of wild-type levels as measured by in vitro assay of purified recombinant proteins, while splice variants cause frameshifts and likely complete loss of protein. Despite partial residual activity, all patients showed severely reduced α-DG glycosylation and loss of laminin binding, consistent with a functional threshold effect for B3GALNT2 activity. | PMID:40665687 | Journal of neuromuscular diseases |
| 2025 | Medium | Loss of B3GALNT2 enzymatic activity abolishes laminin-binding capacity of α-dystroglycan in patient-derived fibroblasts, demonstrating that B3GALNT2-mediated glycosylation is required for the extracellular matrix (laminin) binding function of α-DG. | PMID:40665687 | Journal of neuromuscular diseases |

## Citations

- PMID:24084573
- PMID:24285400
- PMID:29618368
- PMID:30898876
- PMID:40665687
